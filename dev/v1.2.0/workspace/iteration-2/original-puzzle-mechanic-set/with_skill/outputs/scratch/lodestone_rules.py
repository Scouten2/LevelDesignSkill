"""Lodestone rules for rule_solve.py.
# wall  . floor  ~ pit  H bars (magnetism passes, bodies don't)  o stone  I idol (fixed, heavy)
@ player  E exit
After every step the board settles: look along each of the 4 lines from the player to the
nearest stone/idol (walls stop the look; floor, pits, bars, exit don't). Its chain = it plus the
stones touching it directly behind it on that line. Weight: stone 1 each, idol = heavy.
Player weighs 2. Chain of 1 -> slides to the player (stops at anything solid, or drops into the
first pit and fills it). Chain of 2 -> tie, nothing. Chain >=3 or with an idol -> the player
flies toward it over pits and stops next to it (if more than one line is heavy, the player is
held still). Repeat until nothing moves. Landing on a pit = death (illegal move)."""
MOVES = "UDLR"
DIRS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
HEAVY_AT = 3          # set to 99 in the 'without' variant: stones never pull you
STATIC = {}

def parse(lines):
    walls, pits, bars, idols, stones = set(), set(), set(), set(), set()
    player = exitc = None
    for r, row in enumerate(lines):
        for c, ch in enumerate(row):
            p = (c, r)
            if ch == "#": walls.add(p)
            elif ch == "~": pits.add(p)
            elif ch == "H": bars.add(p)
            elif ch == "I": idols.add(p)
            elif ch == "o": stones.add(p)
            elif ch == "@": player = p
            elif ch == "E": exitc = p
    STATIC.update(walls=frozenset(walls), bars=frozenset(bars), idols=frozenset(idols), exit=exitc,
                  w=max(len(x) for x in lines), h=len(lines))
    st = settle(player, frozenset(stones), frozenset(pits))
    return st

def _add(p, d): return (p[0] + d[0], p[1] + d[1])

def settle(player, stones, pits):
    W, B, I = STATIC["walls"], STATIC["bars"], STATIC["idols"]
    for _ in range(100):
        changed = False
        heavy_dirs = []
        stones = set(stones); pits = set(pits)
        for k, d in DIRS.items():
            q = _add(player, d)
            while q not in W and q not in stones and q not in I and 0 <= q[0] < STATIC["w"] and 0 <= q[1] < STATIC["h"]:
                q = _add(q, d)
            if q in W or not (0 <= q[0] < STATIC["w"] and 0 <= q[1] < STATIC["h"]):
                continue
            # chain
            n, heavy, t = 0, False, q
            while t in stones or t in I:
                if t in I: heavy = True
                n += 1; t = _add(t, d)
            if heavy or n >= HEAVY_AT:
                heavy_dirs.append(d)
            elif n == 1:
                # slide stone at q toward player
                back = (-d[0], -d[1]); s = q
                stones.discard(s)
                while True:
                    nx = _add(s, back)
                    if nx == player or nx in W or nx in B or nx in stones or nx in I:
                        stones.add(s); break
                    s = nx
                    if s in pits:
                        pits.discard(s); break  # fills pit
                if s != q or q not in stones:
                    changed = True
        if len(heavy_dirs) == 1:
            d = heavy_dirs[0]; p = player
            while True:
                nx = _add(p, d)
                if nx in W or nx in B or nx in stones or nx in I: break
                p = nx
            if p != player:
                player = p; changed = True
        stones = frozenset(stones); pits = frozenset(pits)
        if not changed:
            break
    if player in pits:
        return None
    return (player, stones, pits)

def step(state, move):
    player, stones, pits = state
    nx = _add(player, DIRS[move])
    if nx in STATIC["walls"] or nx in STATIC["bars"] or nx in STATIC["idols"] or nx in stones or nx in pits:
        return None
    if not (0 <= nx[0] < STATIC["w"] and 0 <= nx[1] < STATIC["h"]):
        return None
    return settle(nx, stones, pits)

def is_win(state):
    return state[0] == STATIC["exit"]

def render(state):
    player, stones, pits = state
    rows = []
    for r in range(STATIC["h"]):
        row = ""
        for c in range(STATIC["w"]):
            p = (c, r)
            ch = "."
            if p in STATIC["walls"]: ch = "#"
            elif p in STATIC["bars"]: ch = "H"
            elif p in STATIC["idols"]: ch = "I"
            elif p == player: ch = "@"
            elif p in stones: ch = "o"
            elif p in pits: ch = "~"
            elif p == STATIC["exit"]: ch = "E"
            row += ch
        rows.append(row)
    return "\n".join(rows)
