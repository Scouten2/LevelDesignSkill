#!/usr/bin/env python3
"""grid_paths.py - route costs, turns and lines of sight between marked points on a tile map.

For top-down grids where distance and sight matter: tactics and strategy maps, stealth
layouts (guard sightlines), multiplayer spawn-to-objective timings, tower-defense paths,
open-world or dungeon blockouts drawn as grids.

Usage:
  python3 -I scripts/grid_paths.py MAP --points GLYPHS [--cost SPEC] [--los-block GLYPHS]
         [--diagonal COST] [--move N] [--reach POINT:BUDGET] [--sight N] [--json]

MAP: a character grid ('-' = stdin); a ``` fenced block, column rulers and "07|" row
  prefixes are accepted (same reader as grid_lint.py). (col,row) origin is top-left.
--points GLYPHS   glyphs whose cells are named points, numbered in reading order per glyph:
                  "@HEX" -> @1, H1, H2, E1, ... (a glyph that appears once is still named @1)
--cost SPEC       per-glyph move cost, comma-separated: "#=x,~=2,^=3" (x = impassable).
                  Unlisted glyphs cost 1. Point glyphs cost 1 unless listed. Cost is paid
                  on ENTERING a cell. Default: "#=x".
--los-block G     glyphs that block line of sight (default: every impassable glyph). Use it
                  to make e.g. full cover block sight while half cover doesn't.
--diagonal COST   allow 8-way movement; a diagonal step costs COST x the cell cost (e.g.
                  1.5); no corner cutting past impassable cells. Default: 4-way only.
--move N          movement budget per turn: reports turns = ceil(cost / N) for every pair
--reach P:B       print the map with every cell reachable from point P within budget B
                  marked '*' (e.g. "@1:14" for two moves of 7)
--sight N         sight radius in cells for the visible-cell count per point (default: unlimited)

Reports: the point list with coordinates; a cost matrix between all points (and turns with
--move); unreachable pairs; line of sight between every pair (Bresenham-style supercover:
blocked if any cell the line passes through blocks sight; the two endpoints don't block);
per point, how many floor cells it can see. Exit 1 if any pair of points is unreachable
(use it to prove every objective is reachable), 0 otherwise, 2 bad input.
Not modelled: elevation, cover direction and hit chances, doors and other state changes,
AI behaviour, sound, partial visibility. Standard library only; Python 3.8+.
"""
import argparse
import heapq
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_lint  # noqa: E402

NOT_MODELLED = ("Not modelled: elevation, cover direction and hit chances, doors and other state "
                "changes, AI behaviour, sound, partial visibility; costs and sight follow the "
                "glyph rules given on the command line.")


class InputError(Exception):
    pass


def parse_cost(spec):
    costs = {}
    if not spec:
        return costs
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "=" not in part or len(part.split("=", 1)[0]) != 1:
            raise InputError("bad --cost entry %r (use glyph=cost, e.g. '#=x' or '~=2')" % part)
        g, v = part.split("=", 1)
        v = v.strip().lower()
        if v in ("x", "inf", "block", "wall"):
            costs[g] = None
        else:
            try:
                costs[g] = float(v)
            except ValueError:
                raise InputError("bad cost %r for glyph %r" % (v, g))
            if costs[g] <= 0:
                raise InputError("cost for %r must be > 0" % g)
    return costs


def load_map(path, glyphs):
    try:
        text = grid_lint.read_text(path)
        rows, meta = grid_lint.extract_grid(text, glyphs)
    except grid_lint.GridError as e:
        raise InputError(str(e))
    w = max(len(r) for r in rows)
    ragged = len({len(r) for r in rows}) > 1
    return [r.ljust(w) for r in rows], ragged


def name_points(rows, glyphs):
    pts = []
    count = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in glyphs:
                count[ch] = count.get(ch, 0) + 1
                pts.append(("%s%d" % (ch, count[ch]), (c, r)))
    return pts


def dijkstra(rows, costs, src, diag):
    h, w = len(rows), len(rows[0])
    dist = {src: 0.0}
    pq = [(0.0, src)]
    steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if diag:
        steps += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    while pq:
        d, (c, r) = heapq.heappop(pq)
        if d > dist.get((c, r), math.inf):
            continue
        for dc, dr in steps:
            nc, nr = c + dc, r + dr
            if not (0 <= nc < w and 0 <= nr < h):
                continue
            cell = costs.get(rows[nr][nc], 1.0)
            if cell is None:
                continue
            mult = 1.0
            if dc and dr:
                if costs.get(rows[r][nc], 1.0) is None or costs.get(rows[nr][c], 1.0) is None:
                    continue  # no corner cutting
                mult = diag
            nd = d + cell * mult
            if nd < dist.get((nc, nr), math.inf) - 1e-9:
                dist[(nc, nr)] = nd
                heapq.heappush(pq, (nd, (nc, nr)))
    return dist


def line_cells(a, b):
    """Cells a straight line between two cell centres passes through (supercover)."""
    (x0, y0), (x1, y1) = a, b
    cells = set()
    n = max(abs(x1 - x0), abs(y1 - y0)) * 4 + 1
    for i in range(n + 1):
        t = i / float(n)
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t
        # include both cells when the line passes exactly through a corner
        xs = {math.floor(x + 0.5)} if abs((x + 0.5) % 1) > 1e-9 else {int(x - 0.5), int(x + 0.5)}
        ys = {math.floor(y + 0.5)} if abs((y + 0.5) % 1) > 1e-9 else {int(y - 0.5), int(y + 0.5)}
        for cx in xs:
            for cy in ys:
                cells.add((cx, cy))
    cells.discard(a)
    cells.discard(b)
    return cells


def has_los(rows, block, a, b):
    for (c, r) in line_cells(a, b):
        if rows[r][c] in block:
            return False
    return True


def visible_count(rows, block, costs, p, radius):
    h, w = len(rows), len(rows[0])
    n = 0
    for r in range(h):
        for c in range(w):
            if (c, r) == p or rows[r][c] in block or costs.get(rows[r][c], 1.0) is None:
                continue
            if radius is not None and math.hypot(c - p[0], r - p[1]) > radius:
                continue
            if has_los(rows, block, p, (c, r)):
                n += 1
    return n


def fmt(v):
    if v is None:
        return "-"
    return ("%d" % v) if abs(v - round(v)) < 1e-9 else ("%.1f" % v)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="grid_paths.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("map")
    ap.add_argument("--points", required=True)
    ap.add_argument("--cost", default="#=x")
    ap.add_argument("--los-block", default=None)
    ap.add_argument("--diagonal", type=float, default=None)
    ap.add_argument("--move", type=float, default=None)
    ap.add_argument("--reach", default=None)
    ap.add_argument("--sight", type=float, default=None)
    ap.add_argument("--json", action="store_true")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    try:
        costs = parse_cost(a.cost)
        for g in a.points:
            costs.setdefault(g, 1.0)
        block = set(a.los_block) if a.los_block is not None else {g for g, v in costs.items() if v is None}
        glyphs = set(costs) | set(a.points) | block | set("-._ ")
        rows, ragged = load_map(a.map, glyphs)
        pts = name_points(rows, set(a.points))
        if not pts:
            raise InputError("no point glyphs %r found on the map" % a.points)
        if a.move is not None and a.move <= 0:
            raise InputError("--move must be > 0")
    except InputError as e:
        print("grid_paths: %s" % e, file=sys.stderr)
        return 2
    names = [n for n, _ in pts]
    pos = dict(pts)
    dists = {n: dijkstra(rows, costs, p, a.diagonal) for n, p in pts}
    matrix, unreachable, los = {}, [], {}
    for i, (n1, p1) in enumerate(pts):
        matrix[n1] = {}
        for n2, p2 in pts:
            d = dists[n1].get(p2)
            matrix[n1][n2] = d
            if d is None and n1 < n2:
                unreachable.append([n1, n2])
        for n2, p2 in pts[i + 1:]:
            los["%s-%s" % (n1, n2)] = has_los(rows, block, p1, p2)
    vis = {n: visible_count(rows, block, costs, p, a.sight) for n, p in pts}
    reach_map = None
    if a.reach:
        try:
            pn, budget = a.reach.split(":")
            budget = float(budget)
            src = pos[pn]
        except (ValueError, KeyError):
            print("grid_paths: bad --reach %r (use POINT:BUDGET with a point name like @1:14)" % a.reach,
                  file=sys.stderr)
            return 2
        reach = {c for c, d in dists[pn].items() if d <= budget + 1e-9}
        reach_map = ["".join("*" if (c, r) in reach and (c, r) != src and rows[r][c] not in a.points
                             else ch for c, ch in enumerate(row)) for r, row in enumerate(rows)]
    res = {"size": [len(rows[0]), len(rows)], "ragged": ragged,
           "points": [{"name": n, "col": p[0], "row": p[1]} for n, p in pts],
           "cost_matrix": matrix, "unreachable_pairs": unreachable, "line_of_sight": los,
           "visible_cells": vis, "not_modelled": NOT_MODELLED,
           "result": "FAIL" if unreachable else "PASS"}
    if a.move:
        res["turns"] = {n1: {n2: (None if d is None else int(math.ceil(d / a.move - 1e-9)))
                             for n2, d in row.items()} for n1, row in matrix.items()}
    if reach_map:
        res["reach_map"] = reach_map
    if a.json:
        print(json.dumps(res, indent=2))
        return 1 if unreachable else 0
    print("grid_paths: %s (%dx%d)%s" % (a.map, len(rows[0]), len(rows), " RAGGED rows padded" if ragged else ""))
    print("Points: " + ", ".join("%s(%d,%d)" % (n, p[0], p[1]) for n, p in pts))
    width = max(5, max(len(n) for n in names) + 1)
    print("\nMove cost%s (row -> column):" % (" / turns at %s per turn" % fmt(a.move) if a.move else ""))
    print(" " * width + "".join(n.rjust(width + (5 if a.move else 0)) for n in names))
    for n1 in names:
        cells = []
        for n2 in names:
            d = matrix[n1][n2]
            s = fmt(d)
            if a.move and d is not None:
                s += " /%d" % res["turns"][n1][n2]
            cells.append(s.rjust(width + (5 if a.move else 0)))
        print(n1.ljust(width) + "".join(cells))
    print("\nLine of sight: " + (", ".join(k for k, v in los.items() if v) or "none"))
    print("Blocked sight: " + (", ".join(k for k, v in los.items() if not v) or "none"))
    print("Visible floor cells%s: " % (" (radius %s)" % fmt(a.sight) if a.sight else "") +
          ", ".join("%s %d" % (n, vis[n]) for n in names))
    if reach_map:
        print("\nReach from %s (*):" % a.reach)
        print("\n".join(reach_map))
    for u in unreachable:
        print("FAIL: %s and %s are not connected" % tuple(u))
    print("\n" + NOT_MODELLED)
    print("RESULT: %s" % res["result"])
    return 1 if unreachable else 0


if __name__ == "__main__":
    sys.exit(main())
