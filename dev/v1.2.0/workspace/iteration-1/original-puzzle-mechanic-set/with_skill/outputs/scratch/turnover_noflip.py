"""TURNOVER rules for rule_solve.py.
Glyphs: # stone (never changes)  % hedge (blocks; flips to lawn)  - lawn (walkable; flips to hedge)
        o post   @ player standing on a post (start)   X exit
Rules:
 1. Move U/D/L/R onto lawn, a post or the exit. Stone and hedge block.
 2. A twine runs from the last post you touched along your path. You can't step on your twine,
    except stepping back onto the previous cell, which reels one cell in.
 3. Step back onto the post your twine is tied to (closing a loop): every cell the loop
    encloses turns over (hedge->lawn, lawn->hedge; stone, posts and exit unchanged). Twine resets.
 4. Step onto a different post: the twine is cut and now ties to that post.
 5. Step onto X to win.
"""
FLIP = False
MOVES = "UDLR"
DIRS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
STATIC = {}


def parse(lines):
    stone, hedge, posts, exitc, start, cells = set(), set(), set(), None, None, set()
    for r, row in enumerate(lines):
        for c, ch in enumerate(row):
            p = (c, r)
            cells.add(p)
            if ch == "#":
                stone.add(p)
            elif ch == "%":
                hedge.add(p)
            elif ch in "o@":
                posts.add(p)
                if ch == "@":
                    start = p
            elif ch == "X":
                exitc = p
    w = max(c for c, _ in cells) + 1
    h = max(r for _, r in cells) + 1
    STATIC.update(stone=frozenset(stone), posts=frozenset(posts), exit=exitc, w=w, h=h,
                  cells=frozenset(cells))
    return ((start,), frozenset(hedge))


def enclosed(rope):
    w, h = STATIC["w"], STATIC["h"]
    ropeset = set(rope)
    seen = {(-1, -1)}
    stack = [(-1, -1)]
    while stack:
        c, r = stack.pop()
        for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c + dc, r + dr)
            if n in seen or n in ropeset:
                continue
            if -1 <= n[0] <= w and -1 <= n[1] <= h:
                seen.add(n)
                stack.append(n)
    return {p for p in STATIC["cells"] if p not in seen and p not in ropeset}


def step(state, move):
    rope, hedge = state
    pos = rope[-1]
    d = DIRS[move]
    nxt = (pos[0] + d[0], pos[1] + d[1])
    if nxt not in STATIC["cells"] or nxt in STATIC["stone"] or nxt in hedge:
        return None
    if len(rope) >= 2 and nxt == rope[-2]:
        return (rope[:-1], hedge)
    if nxt == rope[0] and len(rope) >= 4:
        if FLIP:
            inside = enclosed(rope)
            flip = {p for p in inside
                    if p not in STATIC["stone"] and p not in STATIC["posts"] and p != STATIC["exit"]}
            hedge = frozenset(hedge ^ flip)
        return ((nxt,), hedge)
    if nxt in rope:
        return None
    if nxt in STATIC["posts"]:
        return ((nxt,), hedge)
    return (rope + (nxt,), hedge)


def is_win(state):
    return state[0][-1] == STATIC["exit"]


def render(state):
    rope, hedge = state
    out = []
    for r in range(STATIC["h"]):
        row = ""
        for c in range(STATIC["w"]):
            p = (c, r)
            if p == rope[-1]:
                ch = "@"
            elif p in STATIC["stone"]:
                ch = "#"
            elif p in hedge:
                ch = "%"
            elif p in STATIC["posts"]:
                ch = "o"
            elif p == STATIC["exit"]:
                ch = "X"
            elif p in rope:
                ch = "+"
            else:
                ch = "-"
            row += ch
        out.append(row)
    return "\n".join(out)
