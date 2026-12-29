#!/usr/bin/env python3
"""rule_solve.py - exhaustive solver and difficulty profiler for puzzles with CUSTOM rules.

Use it when a puzzle's mechanic is new (not covered by grid_puzzle_solve.py): you write
the rules once as a small Python file, and this script does the search, the checks and
the metrics for every level of the set.

Usage:
  python3 -I scripts/rule_solve.py RULES.py LEVEL [LEVEL ...]
         [--intended MOVES ...] [--without RULES2.py] [--max-states 300000]
         [--max-seconds 60] [--quick] [--pieces GLYPHS [--floor -]] [--json]

RULES.py (start from assets/rule-solve-template.py) defines:
  MOVES = "UDLR"                 optional; the player's inputs (strings; default U D L R)
  def parse(lines): -> state     optional; lines = the level's text rows; must return a
                                 HASHABLE state (tuples, frozensets, ints, strings).
                                 Default: the tuple of rows.
  def step(state, move): -> new state, or None if the move is illegal.   REQUIRED
                                 A move that returns the same state counts as illegal.
  def is_win(state): -> bool                                               REQUIRED
  def is_dead(state): -> bool    optional; prune states you KNOW are lost (speeds search;
                                 a wrong is_dead makes the result wrong)
  def render(state): -> str      optional; used to print the final state
  def event(before, move, after): -> name or None   optional; names a move that matters
                                 ("cut from outside", "stood on own flip"). See 'events'.

LEVEL is a text file; if it contains a ``` fenced block, the first block is used. Trailing
blank lines are dropped. Several LEVEL files are treated as an ordered set.

--intended MOVES: one per level, in order ('-' to skip one). Single-character moves can be
  written together ("RRUL" or "R R U L"); otherwise separate tokens by spaces or commas.
--quick: stop as soon as the shortest solutions are found. Use it when the state space is huge
  (rules that remember your path); whole-space metrics are then reported as unknown.
--without RULES2.py: the same levels under other rules (typically your rules with the new
  mechanic switched off). If a level is still solvable without the mechanic, it FAILS:
  the level doesn't need the mechanic it claims to teach. Not for a mechanic that only RESTRICTS
  the player (ice, one-way floors): without it the level is easier by design, so compare lengths.
--first-lesson: check the first level given as a rule's introduction (see first_lesson below).
--pieces GLYPHS: deletion test. Each cell holding one of these glyphs is replaced by --floor
  (default '-') in turn and the level solved again. WARN for a piece whose removal changes neither
  the shortest solution nor the wrong turns: it does nothing. Cut it or give it a job. A piece that
  only changes the wrong turns is a decoy: keep it if the mistake teaches something.

Reports per level (breadth-first search over the whole reachable state space):
  status            solvable / unsolvable / unknown (state or time cap hit)
  optimal           length of the shortest solution, and one shortest solution
  optimal_count     number of distinct shortest move sequences (capped at 10,000); 1 = unique
  states            reachable states; win_states
  dead_fraction     share of reachable states from which the goal can no longer be reached
                    (irreversible mistakes; 0 = the level can't be lost). States pruned by
                    is_dead are not stored, so with is_dead this is a lower bound; their
                    count is reported as pruned_by_is_dead
                    Not comparable with grid_puzzle_solve.py's dead_end_ratio, which counts pushes
                    and merges walking
  first_lesson      with --first-lesson: can a player ruin the level for good, and the quickest
                    ways to do it. For levels that introduce a rule. WARN when they can
  first_moves       each legal first move: 'dead' (unwinnable afterwards) or the remaining
                    optimal length; shows tempting wrong openings
  trap_exposure     steps along the shortest solution where at least one legal move leads to
                    an unwinnable state (how many times the player can blunder irreversibly)
  forced_steps      steps along the shortest solution with exactly one move that keeps the
                    level winnable (narrow-path moments)
  branching         mean number of legal moves per reachable state
  costly_choices    steps on the shortest solution where some legal move loses the level or
                    costs >= 4 extra moves: the decisions that matter. WARN when a 20+ move
                    solution has <= 10% of them [convention] (a long walk with few decisions)
  explorer_solve_rate  share of 400 seeded walks by an aimless explorer (random legal moves,
                    preferring unvisited states, up to 3x optimal moves) that win. WARN at
                    >= 10% [convention] on levels of 6+ moves: fine for teaching levels, but an
                    insight level players can stumble through has no impasse. Human-like
                    difficulty tracks failure of plausible play, not of optimal search (Xiao &
                    Yang 2024); this is the cheap floor of that test. If your states remember
                    the player's path, add place(state) to the rules (what counts as "the same
                    spot", e.g. the tile and the board without the trail) or the rate reads low
  events            with event(): the events on the shortest solution, and how often the aimless
                    explorer triggers each (a high rate on the key event = no discovery). In a
                    set, WARN when an event new to the last level already happens in an earlier
                    level's shortest solution (the finale's idea leaks), see --key-event
  intended          legal? wins? its length vs optimal. FAIL if a solution exists at <= 75%
                    of the intended length [convention] (a shortcut skips the idea); a WARN if
                    any shorter solution exists
  pieces            with --pieces: what happens to the level when each piece is taken out
Set summary (2+ levels): a table of the metrics above and a WARN when a level is easier than
  the one before it on optimal length, trap exposure AND dead fraction (an order inversion).
  Difficulty signals are for ranking levels against each other, not absolute ratings:
  solver metrics track human difficulty only roughly; playtest the order.

Exit codes: 0 pass, 1 a check failed (unsolvable, illegal or non-winning intended solution,
shortcut, solvable --without), 2 bad input or an exception in RULES.py, 3 search cap hit
(result unknown) with no failure. A cap hit AFTER a solution was found is only a note: the search is
breadth-first, so that solution is a shortest one. Standard library only; Python 3.8+.
"""
import argparse
import importlib.util
import json
import os
import random
import sys
import time
import traceback
from collections import deque

SHORTCUT_RATIO = 0.75
COUNT_CAP = 10000
NOT_MODELLED = ("Not modelled: anything outside RULES.py (animation, timing, real-time input, "
                "camera, readability, how players perceive the rules). The result is only as "
                "right as the rules file: check that it matches the game.")


class RulesError(Exception):
    pass


def load_rules(path):
    if not os.path.isfile(path):
        raise RulesError("rules file not found: %s" % path)
    name = "rules_%d" % abs(hash(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        raise RulesError("error loading %s:\n%s" % (path, traceback.format_exc(limit=3)))
    for fn in ("step", "is_win"):
        if not callable(getattr(mod, fn, None)):
            raise RulesError("%s must define %s(...)" % (path, fn))
    moves = getattr(mod, "MOVES", "UDLR")
    moves = [str(m) for m in moves]
    if not moves or len(set(moves)) != len(moves):
        raise RulesError("MOVES must be a non-empty list of distinct moves")
    mod._moves = moves
    return mod


def read_level(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    if any(l.strip().startswith("```") for l in lines):
        out, inside = [], False
        for l in lines:
            if l.strip().startswith("```"):
                if inside:
                    break
                inside = True
                continue
            if inside:
                out.append(l)
        lines = out
    while lines and not lines[-1].strip():
        lines.pop()
    while lines and not lines[0].strip():
        lines.pop(0)
    if not lines:
        raise RulesError("level %s is empty" % path)
    return [l.rstrip("\r") for l in lines]


def call(rules, fn, *args):
    try:
        return getattr(rules, fn)(*args)
    except Exception:
        raise RulesError("exception in %s():\n%s" % (fn, traceback.format_exc(limit=3)))


def start_state(rules, lines):
    if callable(getattr(rules, "parse", None)):
        s = call(rules, "parse", lines)
    else:
        s = tuple(lines)
    try:
        hash(s)
    except TypeError:
        raise RulesError("parse() must return a hashable state (use tuples / frozensets)")
    return s


def parse_moves(text, moves):
    text = text.strip()
    if text in ("", "-"):
        return None
    single = all(len(m) == 1 for m in moves)
    if single and " " not in text and "," not in text:
        toks = list(text)
    else:
        toks = [t for t in text.replace(",", " ").split() if t]
        if single:
            flat = []
            for t in toks:
                flat.extend(list(t))
            toks = flat
    bad = [t for t in toks if t not in moves]
    if bad:
        raise RulesError("intended solution uses unknown move(s) %s; MOVES = %s" % (sorted(set(bad)), moves))
    return toks


def explore(rules, s0, max_states, max_seconds, quick=False):
    """BFS over the reachable state space. Returns a dict with graph data."""
    t0 = time.time()
    moves = rules._moves
    has_dead = callable(getattr(rules, "is_dead", None))
    index = {s0: 0}
    states = [s0]
    depth = [0]
    parent = [(-1, None)]
    succ = []           # list of [(move, child_idx)]
    wins = []
    winset = set()
    pruned = 0
    q = deque([0])
    capped = False
    if call(rules, "is_win", s0):
        wins.append(0)
        winset.add(0)
    while q:
        if len(states) > max_states or (time.time() - t0) > max_seconds:
            capped = True
            break
        i = q.popleft()
        if quick and wins and depth[i] >= depth[wins[0]]:
            capped = True
            break
        s = states[i]
        while len(succ) <= i:
            succ.append([])
        if i in winset:
            succ[i] = []
            continue
        out = []
        for m in moves:
            n = call(rules, "step", s, m)
            if n is None or n == s:
                continue
            try:
                j = index.get(n)
            except TypeError:
                raise RulesError("step() returned an unhashable state")
            if j is None:
                if has_dead and call(rules, "is_dead", n) and not call(rules, "is_win", n):
                    pruned += 1
                    out.append((m, -1))
                    continue
                j = len(states)
                index[n] = j
                states.append(n)
                depth.append(depth[i] + 1)
                parent.append((i, m))
                if call(rules, "is_win", n):
                    wins.append(j)
                    winset.add(j)
                q.append(j)
            out.append((m, j))
        succ[i] = out
    while len(succ) < len(states):
        succ.append(None)  # unexpanded (cap)
    return {"states": states, "depth": depth, "parent": parent, "succ": succ, "wins": wins,
            "capped": capped, "pruned": pruned, "seconds": round(time.time() - t0, 2)}


def dist_to_win(g):
    """Reverse BFS from win states: distance to the nearest win for each state (None = dead)."""
    n = len(g["states"])
    pred = [[] for _ in range(n)]
    for i, out in enumerate(g["succ"]):
        if not out:
            continue
        for _, j in out:
            if j >= 0:
                pred[j].append(i)
    dist = [None] * n
    q = deque()
    for w in g["wins"]:
        dist[w] = 0
        q.append(w)
    while q:
        j = q.popleft()
        for i in pred[j]:
            if dist[i] is None:
                dist[i] = dist[j] + 1
                q.append(i)
    return dist


def count_optimal(g, dist):
    """Number of distinct shortest move sequences from the start (capped)."""
    if dist[0] is None:
        return 0
    memo = {}

    def ways(i):
        if dist[i] == 0:
            return 1
        if i in memo:
            return memo[i]
        total = 0
        for _, j in g["succ"][i] or []:
            if j >= 0 and dist[j] is not None and dist[j] == dist[i] - 1:
                total += ways(j)
                if total >= COUNT_CAP:
                    total = COUNT_CAP
                    break
        memo[i] = total
        return total

    sys.setrecursionlimit(max(10000, dist[0] * 4 + 1000))
    return ways(0)


def shortest_path(g, dist):
    path, i = [], 0
    while dist[i] != 0:
        for m, j in g["succ"][i]:
            if j >= 0 and dist[j] is not None and dist[j] == dist[i] - 1:
                path.append(m)
                i = j
                break
    return path, i


def analyse_level(rules, path, max_states, max_seconds, intended=None, without=None, quick=False, lines=None,
                  first_lesson=False):
    lines = lines or read_level(path)
    s0 = start_state(rules, lines)
    g = explore(rules, s0, max_states, max_seconds, quick)
    r = {"level": path, "states": len(g["states"]), "win_states": len(g["wins"]),
         "capped": g["capped"], "seconds": g["seconds"], "pruned_by_is_dead": g["pruned"],
         "fails": [], "warns": []}
    wset = set(g["wins"])
    expanded = [o for k, o in enumerate(g["succ"]) if o is not None and k not in wset]
    r["branching"] = round(sum(len(o) for o in expanded) / max(1, len(expanded)), 2)
    if g["wins"]:
        dist = dist_to_win(g)
        r["status"] = "solvable"
        sol, end = shortest_path(g, dist)
        r["optimal"] = len(sol)
        r["solution"] = sol
        r["optimal_count"] = count_optimal(g, dist)
        if callable(getattr(rules, "render", None)):
            r["final_render"] = call(rules, "render", g["states"][end])
        # metrics that need the whole space are only exact when not capped
        if not g["capped"]:
            dead = sum(1 for d in dist if d is None)
            r["dead_fraction"] = round(dead / len(dist), 3)
        else:
            r["dead_fraction"] = None
        # first moves
        fm = []
        for m, j in g["succ"][0] or []:
            if j == -1:
                fm.append({"move": m, "result": "dead"})
            elif dist[j] is None:
                fm.append({"move": m, "result": "dead" if not g["capped"] else "unknown"})
            else:
                fm.append({"move": m, "result": dist[j]})
        r["first_moves"] = fm
        # trap exposure and forced steps along the shortest solution
        trap, forced, i = 0, 0, 0
        for m in sol:
            outs = g["succ"][i] or []
            good = [j for _, j in outs if j >= 0 and dist[j] is not None]
            bad = [j for _, j in outs if j == -1 or (j >= 0 and dist[j] is None)]
            if bad and not g["capped"]:
                trap += 1
            if len(good) == 1:
                forced += 1
            i = [j for mm, j in outs if mm == m][0]
        r["trap_exposure"] = trap if not g["capped"] else None
        r["forced_steps"] = forced
        # steps on the shortest solution where some legal move costs >= COSTLY extra moves or loses
        costly, i = 0, 0
        for m in sol:
            outs = g["succ"][i] or []
            d_here = dist[i]
            if any(j == -1 or (j >= 0 and (dist[j] is None or dist[j] - (d_here - 1) >= COSTLY))
                   for _, j in outs):
                costly += 1
            i = [j for mm, j in outs if mm == m][0]
        r["costly_choices"] = costly
        has = [callable(getattr(rules, k, None)) for k in ("event", "place")]
        if any(has) or g["capped"]:
            rate, ev = explorer_walks(rules, s0, sol)
            if has[0]:
                r["events"], r["explorer_event_rates"] = events_on(rules, s0, sol), ev
        r["explorer_solve_rate"] = rate if has[1] or g["capped"] else explorer_rate(g, sol, RANDOM_TRIALS)
        if g["capped"]:
            r["notes"] = ["search stopped at %d states after the shortest solution was found: whole-space metrics "
                          "(dead_fraction, traps) are unknown and costly_choices is approximate"
                          % len(g["states"])]
        if r["explorer_solve_rate"] is not None and r["explorer_solve_rate"] >= RANDOM_WARN and len(sol) >= 6:
            r["warns"].append("an aimless explorer (random moves, preferring unvisited states) solves this level "
                              "in %d%% of tries within %d moves: fine for a teaching level, but an insight level "
                              "this easy to stumble through has no impasse" %
                              (round(100 * r["explorer_solve_rate"]), random_len(sol)))
        if len(sol) >= 20 and costly <= len(sol) // 10 and not g["capped"]:
            r["warns"].append("long solution (%d moves) with only %d costly choice(s): mostly walking; shorten it "
                              "or add decisions" % (len(sol), costly))
    elif g["capped"]:
        r["status"] = "unknown"
    else:
        r["status"] = "unsolvable"
        r["fails"].append("unsolvable: no sequence of moves reaches a win (%d states searched)" % len(g["states"]))

    if first_lesson and g["wins"]:
        if g["capped"]:
            r["first_lesson"] = {"can_be_ruined": None}
            r["warns"].append("--first-lesson needs the whole state space; the search was capped")
        else:
            r["first_lesson"] = lesson_check(g, dist)
            if r["first_lesson"]["can_be_ruined"]:
                r["warns"].append("a player can ruin this first lesson for good (quickest: %s); reshape it so they "
                                  "can't, or be sure undo and reset are taught before it" % "; ".join(
                                      fmt_moves(w) for w in r["first_lesson"]["quickest"][:3]))
    if intended is not None:
        r["intended"] = check_intended(rules, s0, intended, r)
    if without is not None:
        g2 = explore(without, start_state(without, lines), max_states, max_seconds, quick)
        if g2["wins"]:
            d2 = dist_to_win(g2)
            sol2, _ = shortest_path(g2, d2)
            r["without"] = {"status": "solvable", "optimal": len(sol2), "solution": sol2}
            r["fails"].append("solvable without the mechanic (--without rules): %d moves %s"
                              % (len(sol2), "".join(sol2) if all(len(m) == 1 for m in sol2) else " ".join(sol2)))
        elif g2["capped"]:
            r["without"] = {"status": "unknown"}
            r["warns"].append("--without search hit the cap: can't tell whether the mechanic is required")
        else:
            r["without"] = {"status": "unsolvable"}
    return r


def lesson_check(g, dist):
    """Moves from a winnable state into an unwinnable one, quickest first."""
    ways, order = [], sorted((i for i in range(len(g["states"])) if dist[i] is not None),
                             key=lambda i: g["depth"][i])
    spots = 0
    for i in order:
        bad = [m for m, j in g["succ"][i] or [] if j == -1 or dist[j] is None]
        spots += len(bad)
        if bad and len(ways) < 6:
            path, k = [], i
            while k != 0:
                k, m = g["parent"][k]
                path.append(m)
            ways += [path[::-1] + [m] for m in bad]
    return {"can_be_ruined": spots > 0, "fatal_moves": spots, "quickest": ways[:6]}


RANDOM_TRIALS = 400
RANDOM_WARN = 0.10
COSTLY = 4


def random_len(sol):
    return min(500, max(10, 3 * len(sol)))


def explorer_rate(g, sol, trials):
    """Share of seeded aimless-explorer walks that reach a win within 3x optimal moves.

    The explorer has no goal model: at each step it picks a random legal move, preferring
    moves into states it hasn't visited on this walk (players explore; they don't dither)."""
    if not sol:
        return None
    rnd = random.Random(12345)
    wins = set(g["wins"])
    n_ok, L = 0, random_len(sol)
    for _ in range(trials):
        i, seen = 0, {0}
        for _ in range(L):
            outs = g["succ"][i] if i < len(g["succ"]) else None
            outs = [(m, j) for m, j in (outs or []) if j >= 0]
            if not outs:
                break
            fresh = [o for o in outs if o[1] not in seen]
            _, i = rnd.choice(fresh or outs)
            seen.add(i)
            if i in wins:
                n_ok += 1
                break
    return round(n_ok / float(trials), 3)


def events_on(rules, s, moves):
    out = []
    for m in moves:
        n = call(rules, "step", s, m)
        e = call(rules, "event", s, m, n)
        if e:
            out.append(str(e))
        s = n
    return out


def explorer_walks(rules, s0, sol, trials=200):
    """Aimless walks that step the rules directly, so they work even when the search hit its cap.

    Same idea as explorer_rate. If the rules define place(state), "somewhere new" means a new place
    (say, the player's tile plus the board); without it, a state that remembers the player's path is
    always new and the walk dithers. Returns (solve rate, {event: share of walks that trigger it})."""
    rnd, hits, wins, L = random.Random(12345), {}, 0, random_len(sol)
    has_event = callable(getattr(rules, "event", None))

    def spot(s):
        return call(rules, "place", s) if callable(getattr(rules, "place", None)) else s
    for _ in range(trials):
        s, seen, got = s0, {spot(s0)}, set()
        for _ in range(L):
            outs = [(m, n) for m in rules._moves for n in [call(rules, "step", s, m)] if n is not None and n != s]
            if not outs:
                break
            m, n = rnd.choice([o for o in outs if spot(o[1]) not in seen] or outs)
            e = call(rules, "event", s, m, n) if has_event else None
            if e:
                got.add(str(e))
            s = n
            seen.add(spot(s))
            if call(rules, "is_win", s):
                wins += 1
                break
        for e in got:
            hits[e] = hits.get(e, 0) + 1
    return round(wins / float(trials), 3), {e: round(k / float(trials), 3) for e, k in sorted(hits.items())}


def piece_test(rules, path, glyphs, floor, base, max_states, max_seconds):
    """Take each piece out in turn: does the level still need it?"""
    lines, out = read_level(path), []
    same = ("optimal", "optimal_count", "dead_fraction", "costly_choices", "trap_exposure")
    for y, row in enumerate(lines):
        for x, ch in enumerate(row):
            if ch not in glyphs:
                continue
            cut = lines[:y] + [row[:x] + floor + row[x + 1:]] + lines[y + 1:]
            r = analyse_level(rules, path, max_states, max_seconds, lines=cut)
            if r["status"] != "solvable":
                res = r["status"]
            elif r["optimal"] != base["optimal"]:
                res = "%d moves" % r["optimal"]
            elif base["capped"] or r["capped"]:
                res = "same length (search capped: wrong turns not compared)"
            elif all(r[k] == base[k] for k in same):
                res = "nothing changes"
            else:
                res = "only the wrong turns change"
            out.append({"piece": ch, "at": [x, y], "without_it": res})
    return out


def leaks(results, key):
    """Warn when the last level's new event(s) already occur in an earlier level's shortest solution."""
    if len(results) < 2 or "events" not in results[-1]:
        return []
    keys = [key] if key else []
    if key and key not in results[-1]["events"]:
        return ["key event '%s' isn't in the last level's shortest solution: the level can be won without it" % key]
    out = []
    for k in keys:
        for r in results[:-1]:
            if k in r.get("events", []):
                out.append("leak: %s's shortest solution already uses '%s', the last level's key event"
                           % (os.path.basename(r["level"]), k))
            elif r.get("explorer_event_rates", {}).get(k, 0) >= RANDOM_WARN:
                out.append("spoiler: aimless play already triggers '%s' in %d%% of tries on %s"
                           % (k, round(100 * r["explorer_event_rates"][k]), os.path.basename(r["level"])))
        rate = results[-1]["explorer_event_rates"].get(k, 0)
        if rate >= RANDOM_WARN:
            out.append("aimless play triggers '%s' in %d%% of tries on the last level: little to discover" % (k, round(100 * rate)))
    if not key:
        seen = {e for r in results[:-1] for e in r.get("events", [])}
        if results[-1]["events"] and not set(results[-1]["events"]) - seen:
            out.append("the last level's shortest solution has no event the earlier levels didn't already use "
                       "(fine if the insight is a combination; name it as its own event to check)")
    return out


def check_intended(rules, s0, moves, r):
    s = s0
    for k, m in enumerate(moves):
        n = call(rules, "step", s, m)
        if n is None or n == s:
            r["fails"].append("intended solution: move %d (%s) is illegal" % (k + 1, m))
            return {"legal": False, "illegal_at": k + 1, "length": len(moves)}
        s = n
        if call(rules, "is_win", s) and k + 1 < len(moves):
            r["warns"].append("intended solution wins early, after %d of %d moves" % (k + 1, len(moves)))
            return {"legal": True, "wins": True, "length": k + 1}
    wins = bool(call(rules, "is_win", s))
    out = {"legal": True, "wins": wins, "length": len(moves)}
    if not wins:
        r["fails"].append("intended solution doesn't reach a win")
        return out
    opt = r.get("optimal")
    if opt is not None and opt < len(moves):
        if opt <= SHORTCUT_RATIO * len(moves):
            r["fails"].append("shortcut: a %d-move solution exists vs the intended %d (<= %d%%); it likely skips the idea"
                              % (opt, len(moves), int(SHORTCUT_RATIO * 100)))
        else:
            r["warns"].append("a shorter solution exists (%d vs intended %d); check it uses the same idea"
                              % (opt, len(moves)))
    return out


def set_summary(results):
    warns = []
    prev = None
    for r in results:
        if r.get("status") != "solvable":
            prev = None
            continue
        if prev is not None and None not in (r.get("trap_exposure"), prev.get("trap_exposure"),
                                             r.get("dead_fraction"), prev.get("dead_fraction")):
            if (r["optimal"] < prev["optimal"] and r["trap_exposure"] < prev["trap_exposure"]
                    and r["dead_fraction"] < prev["dead_fraction"]):
                warns.append("order: %s looks easier than %s on every signal (shorter, fewer traps, fewer dead states)"
                             % (os.path.basename(r["level"]), os.path.basename(prev["level"])))
        prev = r
    return warns


def fmt_moves(ms):
    if ms is None:
        return "-"
    return "".join(ms) if all(len(m) == 1 for m in ms) else " ".join(ms)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0],
                                 epilog="See the module docstring (--help) for the rules-file format.")
    ap.add_argument("rules")
    ap.add_argument("levels", nargs="+")
    ap.add_argument("--intended", nargs="+", default=None)
    ap.add_argument("--without", default=None)
    ap.add_argument("--max-states", type=int, default=300000)
    ap.add_argument("--max-seconds", type=float, default=60.0)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--first-lesson", action="store_true")
    ap.add_argument("--key-event", help="the last level's insight, as named by event(): checks it is needed, "
                                        "doesn't leak into earlier levels and isn't stumbled on")
    ap.add_argument("--pieces", help="deletion test: glyphs to take out one at a time")
    ap.add_argument("--floor", default="-", help="glyph that replaces a removed piece (default -)")
    ap.add_argument("--json", action="store_true")
    if argv is None and len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    a = ap.parse_args(argv)
    try:
        rules = load_rules(a.rules)
        without = load_rules(a.without) if a.without else None
        if a.intended is not None and len(a.intended) != len(a.levels):
            raise RulesError("--intended needs one entry per level (%d levels, %d given; use '-' to skip)"
                             % (len(a.levels), len(a.intended)))
        results = []
        for k, lv in enumerate(a.levels):
            intended = parse_moves(a.intended[k], rules._moves) if a.intended else None
            results.append(analyse_level(rules, lv, a.max_states, a.max_seconds, intended, without, a.quick,
                                         first_lesson=a.first_lesson and k == 0))
            r = results[-1]
            if a.pieces and r["status"] == "solvable":
                r["pieces"] = piece_test(rules, lv, a.pieces, a.floor, r, a.max_states, a.max_seconds)
                r["warns"] += ["piece '%s' at (%d,%d) does nothing: taking it out changes neither the solution nor "
                               "the wrong turns" % (p["piece"], p["at"][0], p["at"][1])
                               for p in r["pieces"] if p["without_it"] == "nothing changes"]
    except (RulesError, OSError) as e:
        print("rule_solve: %s" % e, file=sys.stderr)
        return 2
    set_warns = set_summary(results) if len(results) > 1 else []
    if a.key_event and not callable(getattr(rules, "event", None)):
        print("rule_solve: --key-event needs an event(before, move, after) function in the rules file", file=sys.stderr)
        return 2
    set_warns += leaks(results, a.key_event)
    fails = sum(len(r["fails"]) for r in results)
    unknown = any(r["status"] == "unknown" or r.get("without", {}).get("status") == "unknown" for r in results)
    verdict = "FAIL" if fails else ("UNKNOWN" if unknown else "PASS")
    code = 1 if fails else (3 if unknown else 0)

    if a.json:
        print(json.dumps({"levels": results, "set_warnings": set_warns, "result": verdict,
                          "not_modelled": NOT_MODELLED}, indent=2, default=str))
        return code

    print("rule_solve: rules %s" % a.rules)
    for r in results:
        print("\n== %s" % r["level"])
        line = "status: %s | states: %d%s | branching %.2f" % (
            r["status"], r["states"], " (CAP HIT)" if r["capped"] else "", r["branching"])
        print(line)
        if r["status"] == "solvable":
            print("optimal: %d moves, %s solution(s)%s: %s" % (
                r["optimal"], "%d+" % COUNT_CAP if r["optimal_count"] >= COUNT_CAP else r["optimal_count"],
                " (unique)" if r["optimal_count"] == 1 else "", fmt_moves(r["solution"])))
            print("dead_fraction: %s | trap_exposure: %s of %d steps | forced_steps: %d" % (
                "unknown" if r["dead_fraction"] is None else r["dead_fraction"],
                "unknown" if r["trap_exposure"] is None else r["trap_exposure"], r["optimal"], r["forced_steps"]))
            print("costly_choices: %s of %d steps | explorer_solve_rate: %s" % (
                r["costly_choices"], r["optimal"], r["explorer_solve_rate"]))
            print("first moves: " + ", ".join("%s->%s" % (f["move"], f["result"]) for f in r["first_moves"]))
            if "events" in r:
                print("events: %s | explorer triggers: %s" % (", ".join(r["events"]) or "none", ", ".join(
                    "%s %d%%" % (e, round(100 * v)) for e, v in r["explorer_event_rates"].items()) or "none"))
        if "intended" in r:
            it = r["intended"]
            print("intended: legal=%s wins=%s length=%s" % (it.get("legal"), it.get("wins"), it.get("length")))
        if "without" in r:
            w = r["without"]
            print("without mechanic: %s%s" % (w["status"], (" in %d moves" % w["optimal"]) if w.get("optimal") else ""))
        for p in r.get("pieces", []):
            print("without '%s' at (%d,%d): %s" % (p["piece"], p["at"][0], p["at"][1], p["without_it"]))
        if r.get("first_lesson", {}).get("can_be_ruined") is False:
            print("first lesson: safe, no move can make it unwinnable")
        if r.get("final_render"):
            print("final state:\n" + r["final_render"])
        for n in r.get("notes", []):
            print("NOTE: " + n)
        for w in r["warns"]:
            print("WARN: " + w)
        for f in r["fails"]:
            print("FAIL: " + f)
    if len(results) > 1:
        print("\nSet (in the given order):")
        print("%-28s %8s %8s %6s %6s %6s %7s" % ("level", "optimal", "states", "dead", "traps", "unique", "explore"))
        for r in results:
            print("%-28s %8s %8s %6s %6s %6s %7s" % (
                os.path.basename(r["level"])[:28], r.get("optimal", "-"), r["states"],
                r.get("dead_fraction", "-") if r.get("dead_fraction") is not None else "-",
                r.get("trap_exposure", "-") if r.get("trap_exposure") is not None else "-",
                ("yes" if r.get("optimal_count") == 1 else "no") if r["status"] == "solvable" else "-",
                r.get("explorer_solve_rate", "-") if r.get("explorer_solve_rate") is not None else "-"))
        for w in set_warns:
            print("WARN: " + w)
    print("\n" + NOT_MODELLED)
    print("RESULT: %s" % verdict)
    return code


if __name__ == "__main__":
    sys.exit(main())
