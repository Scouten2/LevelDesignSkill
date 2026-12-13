import importlib.util
spec=importlib.util.spec_from_file_location('gen','gen.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
SX, SY = 48, 96
for fn in (g.easy, g.medium, g.hard):
    c = fn(); ns = c.nodes
    x0 = min(n["x"] for n in ns); y1 = max(n["y"] for n in ns)
    W = int(max(n["x"] for n in ns) - x0) // SX + 6
    H = int(y1 - min(n["y"] for n in ns)) // SY + 2
    grid = [[" "] * W for _ in range(H)]
    for n in ns:
        r = int(round((y1 - n["y"]) / SY)); col = int(round((n["x"] - x0) / SX))
        for k, ch in enumerate(n["id"]):
            if grid[r][col + k] != " ":
                raise SystemExit("collision %s" % n["id"])
            grid[r][col + k] = ch
    print("%s plan: label = landing centre; 1 col = %du (x, east), 1 row = %du (y, north up)" % (c.name, SX, SY))
    print("\n".join("".join(r).rstrip() for r in grid)); print()
