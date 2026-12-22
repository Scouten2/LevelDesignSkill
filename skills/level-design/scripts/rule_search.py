#!/usr/bin/env python3
"""rule_search.py - find candidate levels for a puzzle with CUSTOM rules.

You sketch a template and say which cells may vary; this fills them many ways, solves each
with your rules file (the same one rule_solve.py uses) and keeps the most promising. It finds
raw material: pick the ones with an idea in them, then edit by hand and re-check with
rule_solve.py. A search can't tell you which level is delightful.

Usage:
  python3 -I scripts/rule_search.py RULES.py TEMPLATE.txt --fill "-=4,#=2,o=1"
         [--needs EVENT] [--avoids EVENT ...] [--without RULES2.py]
         [--min-moves 6] [--max-moves 40] [--seconds 45] [--top 5] [--seed 1] [--out DIR] [--json]

TEMPLATE: a level in which each '?' (change with --slot) is a cell to fill.
--fill      glyph=weight list for those cells.
--needs     an event() name that the shortest solution must contain (the insight).
--avoids    event names the shortest solution must not contain (keeps a teaching level from
            giving away the finale).
--without   rules with the mechanic off, or with the player's FALSE belief as the rule: only
            levels that can't be won under them are kept.
Your own conditions: define score(lines, states, info) in the rules file. lines = the filled level,
  states = the states along the shortest solution, info = the numbers printed below. Return None to
  reject the level or a number to add to its score ("the exit must start in a sealed box", "the
  second key must be the wrong one"). Use it before writing a search of your own.
Half the time is spent on random fills, the rest on changing 1-3 cells of the best so far.

Ranking (descending): share of solution steps that are real decisions (some legal move loses or
costs 4+ moves), minus the aimless explorer's solve rate, plus a little for a unique solution.
[convention] Levels whose state space is over --max-states are ranked on what was searched.

Exit codes: 0 found at least one, 1 none found in the time, 2 bad input. Standard library only.
"""
import argparse
import importlib.util
import json
import os
import random
import sys
import time


def solver():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rule_solve.py")
    spec = importlib.util.spec_from_file_location("rule_solve", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def parse_fill(text, err):
    glyphs, weights = [], []
    for part in text.split(","):
        g, _, w = part.strip().partition("=")
        try:
            weights.append(float(w or 1))
        except ValueError:
            raise err("--fill: '%s' is not glyph=weight" % part)
        if len(g) != 1 or weights[-1] < 0:
            raise err("--fill: '%s' is not glyph=weight" % part)
        glyphs.append(g)
    if sum(weights) <= 0:
        raise err("--fill needs a positive weight")
    return glyphs, weights


def judge(rs, rules, without, lines, a):
    """Score one level, or None if it breaks a filter."""
    try:
        s0 = rs.start_state(rules, lines)
    except rs.RulesError:
        return None                                    # e.g. no player in this fill
    if rs.call(rules, "is_win", s0):
        return None
    g = rs.explore(rules, s0, a.max_states, 2.0)
    if not g["wins"]:
        return None
    n = g["depth"][g["wins"][0]]
    if not a.min_moves <= n <= a.max_moves:
        return None
    dist = rs.dist_to_win(g)
    sol, _ = rs.shortest_path(g, dist)
    ev = rs.events_on(rules, s0, sol) if callable(getattr(rules, "event", None)) else []
    if a.needs and a.needs not in ev or set(a.avoids) & set(ev):
        return None
    if without is not None:
        g2 = rs.explore(without, rs.start_state(without, lines), a.max_states, 2.0, True)
        if g2["wins"] or g2["capped"]:
            return None
    decisions, i = 0, 0
    for m in sol:
        outs = g["succ"][i] or []
        if any(j == -1 or (dist[j] is None and not g["capped"]) or
               (dist[j] is not None and dist[j] - dist[i] + 1 >= rs.COSTLY) for _, j in outs):
            decisions += 1
        i = [j for mm, j in outs if mm == m][0]
    if g["capped"] or callable(getattr(rules, "place", None)):
        explore = rs.explorer_walks(rules, s0, sol, 60)[0]
    else:
        explore = rs.explorer_rate(g, sol, 60)
    unique = rs.count_optimal(g, dist) == 1
    hit = {"score": round(decisions / float(n) - explore + (0.1 if unique else 0), 3), "moves": n,
            "decisions": decisions, "explorer_solve_rate": explore, "unique": unique, "events": ev,
            "solution": rs.fmt_moves(sol), "states": len(g["states"]), "capped": g["capped"], "level": lines}
    if callable(getattr(rules, "score", None)):
        path, s = [s0], s0
        for m in sol:
            s = rs.call(rules, "step", s, m)
            path.append(s)
        extra = rs.call(rules, "score", lines, path, dict(hit))
        if extra is None:
            return None
        hit["score"] = round(hit["score"] + extra, 3)
    return hit


def main(argv=None):
    if argv is None and len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("rules")
    ap.add_argument("template")
    ap.add_argument("--fill", required=True)
    ap.add_argument("--slot", default="?")
    ap.add_argument("--needs")
    ap.add_argument("--avoids", nargs="*", default=[])
    ap.add_argument("--without")
    ap.add_argument("--min-moves", type=int, default=6)
    ap.add_argument("--max-moves", type=int, default=40)
    ap.add_argument("--max-states", type=int, default=20000)
    ap.add_argument("--seconds", type=float, default=45)
    ap.add_argument("--tries", type=int, default=10 ** 9)
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out")
    ap.add_argument("--json", action="store_true")
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--fill" in argv[:-1]:              # "-=4" starts with a dash: hand it over as one token
        i = argv.index("--fill")
        argv[i:i + 2] = ["--fill=" + argv[i + 1]]
    a = ap.parse_args(argv)
    rs = solver()
    try:
        rules = rs.load_rules(a.rules)
        without = rs.load_rules(a.without) if a.without else None
        if (a.needs or a.avoids) and not callable(getattr(rules, "event", None)):
            raise rs.RulesError("--needs/--avoids need an event(before, move, after) function in the rules file")
        base = [list(l) for l in rs.read_level(a.template)]
        slots = [(r, c) for r, row in enumerate(base) for c, ch in enumerate(row) if ch == a.slot]
        if not slots:
            raise rs.RulesError("the template has no '%s' cells" % a.slot)
        glyphs, weights = parse_fill(a.fill, rs.RulesError)
        rnd, t0, tried, seen, best = random.Random(a.seed), time.time(), 0, set(), []
        while tried < a.tries and time.time() - t0 < a.seconds:
            tried += 1
            late = (tried > a.tries / 2) if a.tries < 10 ** 9 else (time.time() - t0 > a.seconds / 2)
            if best and late:
                fill = list(rnd.choice(best[:12])["fill"])
                for k in rnd.sample(range(len(slots)), min(len(slots), rnd.randint(1, 3))):
                    fill[k] = rnd.choices(glyphs, weights)[0]
            else:
                fill = rnd.choices(glyphs, weights, k=len(slots))
            key = "".join(fill)
            if key in seen:
                continue
            seen.add(key)
            grid = [row[:] for row in base]
            for (r, c), g in zip(slots, fill):
                grid[r][c] = g
            hit = judge(rs, rules, without, ["".join(row) for row in grid], a)
            if hit:
                hit["fill"] = fill
                best.append(hit)
                best.sort(key=lambda h: -h["score"])
                del best[60:]
    except (rs.RulesError, OSError) as e:
        print("rule_search: %s" % e, file=sys.stderr)
        return 2
    picked = []                                        # don't list near-copies
    for h in best:
        if all(sum(x != y for x, y in zip(h["fill"], p["fill"])) > max(1, len(slots) // 6) for p in picked):
            picked.append(h)
        if len(picked) == a.top:
            break
    for h in picked:
        h.pop("fill")
    if a.out and picked:
        os.makedirs(a.out, exist_ok=True)
        for k, h in enumerate(picked, 1):
            with open(os.path.join(a.out, "cand%d.txt" % k), "w", encoding="utf-8") as f:
                f.write("\n".join(h["level"]) + "\n")
    if a.json:
        print(json.dumps({"tried": tried, "candidates": picked}, indent=2))
    else:
        print("rule_search: %d fills tried, %d candidate(s)" % (tried, len(picked)))
        for k, h in enumerate(picked, 1):
            print("\n#%d score %.2f | %d moves, %d decisions | explorer %.2f | %s%s\n%s\nsolution: %s%s" % (
                k, h["score"], h["moves"], h["decisions"], h["explorer_solve_rate"], "unique" if h["unique"] else "several solutions",
                " | search capped" if h["capped"] else "", "\n".join(h["level"]), h["solution"],
                "\nevents: " + ", ".join(h["events"]) if h["events"] else ""))
        if not picked:
            print("Nothing passed. Loosen --min-moves/--needs, change the weights, or give the template more '%s' cells." % a.slot)
        else:
            print("\nRaw material only: choose for the idea, tidy by hand, then check the set with rule_solve.py.")
    return 0 if picked else 1


if __name__ == "__main__":
    sys.exit(main())
