#!/usr/bin/env python3
"""puzzle_repair.py - find the smallest wall edits that fix a Sokoban-family puzzle.

Use it when grid_puzzle_solve.py says a level is unsolvable, or that --intended has a
shortcut, and you need a fix that keeps the level's idea. It tries every single wall edit
(add a wall on a floor cell, or open an interior wall) and, if none works, pairs of edits,
re-running the solver on each candidate. Objects (player, boxes, goals, ice, keys, doors,
pits, switches) and the outer border are never edited.

Usage:
  python3 -I scripts/puzzle_repair.py LEVEL [--intended MOVES] [--depth 1|2] [--top 5]
         [--max-nodes 200000] [--max-seconds 120] [--json]

Goal of the search:
  no --intended   make the level solvable; candidates with the fewest edits are ranked by
                  depth kept (counter-intuitive pushes, then entanglement excess), then pushes:
                  a fix that keeps the puzzle's insight beats one that only makes it solvable
  --intended M    make M a legal, solving and optimal solution (no shortcut). Cells M walks
                  through or pushes into are never walled. Ranked by fewest edits, then by
                  closeness of the new optimum to M
Each fix is reported with its edits as (col,row) and the fixed grid with a ruler; check
the chosen fix again with grid_puzzle_solve.py --metrics --classes before using it, and
make sure it still reads as the same puzzle (a fix that changes the key insight is a
redesign, not a repair).

Exit codes: 0 at least one fix found, 1 none found within the search, 2 bad input,
3 the original level's search hit its cap. Standard library only; Python 3.8+.
"""
import argparse
import itertools
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_lint  # noqa: E402
import grid_puzzle_solve as gps  # noqa: E402

EDITABLE_FLOOR = "-"
WALL = "#"


def path_cells(rows, moves):
    """Cells the player walks through and boxes are pushed into along the intended moves."""
    lv = gps.Level(rows)
    lv.finalise()
    cells = set()
    # find player
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in "@+":
                pc = (c, r)
    cells.add(pc)
    d = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}
    for ch in moves:
        dc, dr = d[ch.lower()]
        pc = (pc[0] + dc, pc[1] + dr)
        cells.add(pc)
        cells.add((pc[0] + dc, pc[1] + dr))  # a pushed box lands here
    return cells


def candidates(rows, protect):
    h, w = len(rows), len(rows[0])
    out = []
    for r in range(1, h - 1):
        for c in range(1, w - 1):
            ch = rows[r][c]
            if ch == EDITABLE_FLOOR and (c, r) not in protect:
                out.append((c, r, WALL))
            elif ch == WALL:
                out.append((c, r, EDITABLE_FLOOR))
    return out


def apply(rows, edits):
    g = [list(r) for r in rows]
    for c, r, ch in edits:
        g[r][c] = ch
    return ["".join(r) for r in g]


def evaluate(rows, intended, max_nodes, max_seconds):
    try:
        out = gps.analyse(rows, max_nodes=max_nodes, max_seconds=max_seconds, intended=intended)
    except gps.UsageError:
        return None
    return out


def good(out, intended):
    if out is None or out["result"] != "solvable":
        return False
    if intended is None:
        return True
    it = out.get("intended") or {}
    return bool(it.get("legal") and it.get("solves") and it.get("shortcut") is False)


def ruled(rows):
    w = len(rows[0])
    tens = "    " + "".join(str((i // 10) % 10) if i >= 10 else " " for i in range(w))
    ones = "    " + "".join(str(i % 10) for i in range(w))
    lines = ([tens] if w > 10 else []) + [ones]
    lines += ["%02d| %s" % (i, r) for i, r in enumerate(rows)]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="puzzle_repair.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--intended", default=None)
    ap.add_argument("--depth", type=int, choices=(1, 2), default=2)
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--max-nodes", type=int, default=200000)
    ap.add_argument("--max-seconds", type=float, default=120.0)
    ap.add_argument("--json", action="store_true")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    t0 = time.time()
    try:
        text = grid_lint.read_text(a.file)
        rows, _ = grid_lint.extract_grid(text, grid_lint.PUZZLE_GLYPHS)
        w = max(len(r) for r in rows)
        rows = [r.ljust(w, "#") for r in rows]
        intended = None
        if a.intended:
            intended = "".join(ch for ch in a.intended if not ch.isspace() and ch not in ",;")
            if any(ch.lower() not in "udlr" for ch in intended):
                raise gps.UsageError("--intended may contain only u d l r")
        base = gps.analyse(rows, max_nodes=a.max_nodes * 5, max_seconds=60.0, intended=intended)
    except (grid_lint.GridError, gps.UsageError) as e:
        print("puzzle_repair: %s" % e, file=sys.stderr)
        return 2
    report = {"file": a.file, "original": {"result": base["result"], "pushes": base["pushes"],
                                           "moves": base["moves"], "intended": base.get("intended")},
              "fixes": [], "tried": 0, "seconds": None}
    if base["result"] == "unknown":
        report["note"] = "the original level's search hit its cap; can't tell what needs fixing"
        print(json.dumps(report, indent=2) if a.json else report["note"])
        return 3
    if good(base, intended):
        report["note"] = "nothing to fix: the level is solvable%s" % (
            " and the intended solution is optimal" if intended else "")
        print(json.dumps(report, indent=2) if a.json else report["note"])
        return 0
    protect = set()
    if intended:
        try:
            protect = path_cells(rows, intended)
        except Exception:
            protect = set()
    cands = candidates(rows, protect)
    found = []
    tried = 0
    for depth in range(1, a.depth + 1):
        for combo in itertools.combinations(cands, depth):
            if time.time() - t0 > a.max_seconds:
                break
            if len({(c, r) for c, r, _ in combo}) < depth:
                continue
            new = apply(rows, combo)
            tried += 1
            out = evaluate(new, intended, a.max_nodes, 20.0)
            if good(out, intended):
                found.append({"edits": [{"col": c, "row": r, "to": ch} for c, r, ch in combo],
                              "pushes": out["pushes"], "moves": out["moves"], "solution": out["solution"],
                              "grid": new})
        if found:
            break
    # depth metrics for the leading candidates, so the fix that keeps the puzzle's idea ranks first
    pre = sorted(found, key=lambda f: (len(f["edits"]), -f["pushes"]))[:max(15, a.top * 3)]
    for f in pre:
        try:
            m = gps.analyse(f["grid"], max_nodes=a.max_nodes, max_seconds=20.0, metrics=True).get("metrics") or {}
        except gps.UsageError:
            m = {}
        f["counter_intuitive_pushes"] = m.get("counter_intuitive_pushes")
        fm = m.get("first_move_traps")
        f["first_move_traps"] = fm.get("traps") if isinstance(fm, dict) else fm
        f["entanglement_excess"] = m.get("entanglement_excess")
    found = pre

    def depth(f):
        return (f.get("counter_intuitive_pushes") or 0, f.get("entanglement_excess") or 0)
    if intended:
        found.sort(key=lambda f: (len(f["edits"]), abs(f["moves"] - len(intended)), tuple(-x for x in depth(f))))
    else:
        found.sort(key=lambda f: (len(f["edits"]), tuple(-x for x in depth(f)), -f["pushes"], -f["moves"]))
    report["fixes"] = found[:a.top]
    report["tried"] = tried
    report["seconds"] = round(time.time() - t0, 1)
    report["timed_out"] = time.time() - t0 > a.max_seconds
    if a.json:
        print(json.dumps(report, indent=2))
        return 0 if found else 1
    o = report["original"]
    print("puzzle_repair: %s" % a.file)
    desc = o["result"]
    if intended and o["intended"]:
        it = o["intended"]
        desc += "; intended %s" % ("illegal" if not it.get("legal") else "doesn't solve" if not it.get("solves")
                                   else "has a shortcut (optimum %s pushes / %s moves)" % (o["pushes"], o["moves"]))
    print("Original: %s" % desc)
    print("Goal: %s" % ("make the intended solution optimal" if intended else "make it solvable"))
    print("Tried %d edit sets in %.1f s%s" % (tried, report["seconds"], " (time cap hit)" if report["timed_out"] else ""))
    if not found:
        print("No fix with up to %d wall edit(s). Consider moving objects or a redesign." % a.depth)
        print("RESULT: NONE")
        return 1
    for k, f in enumerate(report["fixes"], 1):
        ed = ", ".join("%s at (%d,%d)" % ("wall" if e["to"] == WALL else "open", e["col"], e["row"]) for e in f["edits"])
        print("\nFix %d: %s -> %d pushes / %d moves: %s" % (k, ed, f["pushes"], f["moves"], f["solution"]))
        print("  depth: counter-intuitive pushes %s, entanglement excess %s, first-move traps %s" % (
            f.get("counter_intuitive_pushes"), f.get("entanglement_excess"), f.get("first_move_traps")))
        print(ruled(f["grid"]))
    print("\nFixes with equal edits are ranked by depth kept (counter-intuitive pushes, entanglement). Pick the one that "
          "keeps the designer's stated idea, not just the first; re-check it with grid_puzzle_solve.py --metrics --classes.")
    print("RESULT: FOUND %d fix(es)" % len(found))
    return 0


if __name__ == "__main__":
    sys.exit(main())
