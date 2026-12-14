import sys, importlib.util, collections
spec = importlib.util.spec_from_file_location("r", "lodestone_rules.py"); r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
lines = open(sys.argv[1]).read().splitlines()
s = r.parse(lines)
for m in sys.argv[2]:
    n = r.step(s, m)
    if n is not None: s = n
print(r.render(s))
# can it still win?
seen = {s}; q = collections.deque([s]); win = False
while q:
    x = q.popleft()
    if r.is_win(x): win = True; break
    for m in "UDLR":
        y = r.step(x, m)
        if y is not None and y not in seen: seen.add(y); q.append(y)
print("still winnable:", win)
