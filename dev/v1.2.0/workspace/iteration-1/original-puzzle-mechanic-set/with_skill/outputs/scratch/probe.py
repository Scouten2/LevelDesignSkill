"""probe.py LEVEL MOVES : apply moves with turnover rules, render, report whether still winnable and shortest rest."""
import sys, collections, importlib.util
spec = importlib.util.spec_from_file_location("R", "turnover_rules.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
lines = [l.rstrip("\n") for l in open(sys.argv[1]) if l.strip()]
s = R.parse(lines)
for i, m in enumerate(sys.argv[2] if len(sys.argv) > 2 else ""):
    n = R.step(s, m)
    if n is None:
        print("illegal move", i, m); sys.exit(1)
    s = n
print(R.render(s))
print("win now:", R.is_win(s))
seen = {s: ""}; q = collections.deque([s]); found = None
while q:
    t = q.popleft()
    if R.is_win(t): found = seen[t]; break
    for m in "UDLR":
        n = R.step(t, m)
        if n is not None and n not in seen:
            seen[n] = seen[t] + m; q.append(n)
    if len(seen) > 3000000: print("cap"); break
print("winnable from here:", found is not None, "rest:", found)
