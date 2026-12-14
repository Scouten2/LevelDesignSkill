"""probe2.py LEVEL MOVES [CAP]: apply moves, then BFS; reports depth fully explored if capped."""
import sys, importlib.util
spec = importlib.util.spec_from_file_location("R", "turnover_rules.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
lines = [l.rstrip("\n") for l in open(sys.argv[1]) if l.strip()]
s = R.parse(lines)
for i, m in enumerate(sys.argv[2] if len(sys.argv) > 2 else ""):
    n = R.step(s, m)
    if n is None: print("illegal move", i, m); sys.exit(1)
    s = n
    if R.is_win(s): print("WIN after", i + 1, "moves"); break
print(R.render(s))
cap = int(sys.argv[3]) if len(sys.argv) > 3 else 3000000
seen = {s}; frontier = [s]; depth = 0
while frontier:
    if any(R.is_win(t) for t in frontier): print("shortest win from here at depth", depth); sys.exit(0)
    nxt = []
    for t in frontier:
        for m in "UDLR":
            n = R.step(t, m)
            if n is not None and n not in seen:
                seen.add(n); nxt.append(n)
    depth += 1; frontier = nxt
    if len(seen) > cap: print("cap; no win at depth <", depth); sys.exit(3)
print("unwinnable from here (exhaustive)")
