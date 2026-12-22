"""Rules template for scripts/rule_solve.py (copy it, rename it, edit the marked parts).

Write the rules of YOUR mechanic here once; rule_solve.py then finds every level's shortest
solution, checks intended solutions for shortcuts, measures dead states and traps, and (with
--without) proves the level needs the mechanic.

This example is plain Sokoban with one extra rule switch (ICE), so you can see the shape:
  # wall   - floor   @ player   $ box   . goal   * box on goal   + player on goal   ~ ice
Keep states small and hashable: positions as (col, row) tuples, sets as frozensets.
Run:  python3 -I scripts/rule_solve.py my_rules.py level1.txt level2.txt --intended RRUL -
"""

MOVES = "UDLR"                       # the player's inputs; any list of strings works
DIRS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
ICE = True                           # copy the file with ICE = False to use as --without

# Static map data is stored here by parse() (walls, goals and ice never change in this game).
# If something in your game can change (doors, water level, switches), keep it in the state.
STATIC = {}


def parse(lines):
    """Text rows -> start state. Return something hashable."""
    walls, goals, ice, boxes, player = set(), set(), set(), set(), None
    for r, row in enumerate(lines):
        for c, ch in enumerate(row):
            p = (c, r)
            if ch == "#":
                walls.add(p)
            if ch in ".*+":
                goals.add(p)
            if ch == "~":
                ice.add(p)
            if ch in "$*":
                boxes.add(p)
            if ch in "@+":
                player = p
    STATIC.update(walls=frozenset(walls), goals=frozenset(goals), ice=frozenset(ice))
    return (player, frozenset(boxes))


def _slide(pos, d, blocked):
    """With ICE on: keep moving while standing on ice and the next cell is free."""
    if not ICE:
        return pos
    while pos in STATIC["ice"]:
        nxt = (pos[0] + d[0], pos[1] + d[1])
        if nxt in blocked:
            break
        pos = nxt
    return pos


def step(state, move):
    """Return the new state, or None if the move is illegal."""
    player, boxes = state
    d = DIRS[move]
    nxt = (player[0] + d[0], player[1] + d[1])
    if nxt in STATIC["walls"]:
        return None
    if nxt in boxes:                                  # push
        beyond = (nxt[0] + d[0], nxt[1] + d[1])
        if beyond in STATIC["walls"] or beyond in boxes:
            return None
        others = boxes - {nxt}
        box = _slide(beyond, d, STATIC["walls"] | others)
        boxes = others | {box}
    player = _slide(nxt, d, STATIC["walls"] | boxes)
    return (player, frozenset(boxes))


def is_win(state):
    return bool(STATIC["goals"]) and STATIC["goals"] <= state[1]   # every goal covered


def is_dead(state):
    """Optional: a box in a non-goal corner can never move again. Only prune what is CERTAIN."""
    W = STATIC["walls"]
    for (c, r) in state[1]:
        if (c, r) in STATIC["goals"]:
            continue
        v = (c, r - 1) in W or (c, r + 1) in W
        h = (c - 1, r) in W or (c + 1, r) in W
        if v and h:
            return True
    return False


# Optional: if your state remembers the player's path (trail, cut ice, painted floor), also define
#     def place(state): return (player, board_without_the_trail)
# so the aimless explorer can tell "somewhere new" from "same spot, longer trail".


def event(before, move, after):
    """Optional. Name what this move did, or return None. With --key-event, rule_solve.py uses it
    to check that the big idea is needed, isn't stumbled into, and isn't given away by an earlier level."""
    if before[1] != after[1] and any(b in STATIC["ice"] for b in before[1] - after[1]):
        return "push-off-ice"
    return None


def render(state):
    player, boxes = state
    cells = STATIC["walls"] | STATIC["goals"] | STATIC["ice"] | boxes | {player}
    w = max(c for c, _ in cells) + 1
    h = max(r for _, r in cells) + 1
    rows = []
    for r in range(h):
        row = ""
        for c in range(w):
            p = (c, r)
            if p in STATIC["walls"]:
                ch = "#"
            elif p in boxes:
                ch = "*" if p in STATIC["goals"] else "$"
            elif p == player:
                ch = "+" if p in STATIC["goals"] else "@"
            elif p in STATIC["goals"]:
                ch = "."
            elif p in STATIC["ice"]:
                ch = "~"
            else:
                ch = "-"
            row += ch
        rows.append(row)
    return "\n".join(rows)
