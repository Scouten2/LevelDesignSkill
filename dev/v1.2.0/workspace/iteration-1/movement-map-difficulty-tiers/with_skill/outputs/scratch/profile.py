import sys, importlib.util
spec = importlib.util.spec_from_file_location("gen", "gen.py"); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
for fn in (g.easy, g.medium, g.hard):
    c = fn(); ns = c.nodes; step = int(sys.argv[1]) if len(sys.argv)>1 else 64
    top = max(n["z"] for n in ns)
    col = 5
    print(c.name, "section (route order left to right; 1 row = %du)" % step)
    rows = []
    for r in range(top // step, -1, -1):
        line = "%4d |" % (r*step)
        for n in ns:
            line += (n["id"].ljust(col) if n["z"]//step == r else " "*col)
        rows.append(line.rstrip())
    print("\n".join(rows)); print()
