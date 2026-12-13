import subprocess, re, sys, os
SK = "/home/user/LevelDesignSkill/level-design-workspace/skill-new"
for m in ("kz_watertower", "kz_organ", "kz_twin_cranes"):
    md = open(m + ".md").read()
    nodes, notes = {}, {}
    for line in md.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 8 and re.match(r'^\d+x\d+$', c[2]):
            nodes[c[0]] = c
    lnotes = {}
    win = {}
    for line in md.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 10 and c[0] in nodes and c[1] in nodes:
            lnotes[(c[0], c[1])] = c[9]; win[(c[0], c[1])] = c[8]
    out = subprocess.run(["python3", "-I", "scripts/jump_links.py", "%s/%s.md" % (os.getcwd(), m)], cwd=SK, capture_output=True, text=True).stdout
    print("###", m)
    print("| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |")
    print("|---|---|---|---|---|---|---|---|")
    s = nodes["S"]
    print("| 0 | start S | | | | | %s; %s, %s, %s | %s |" % (s[2], s[3], s[4], s[5], s[7]))
    i = 0
    for line in out.splitlines():
        mm = re.match(r'^(\S+)->(\S+)\s+(\S+)\s+([\d.]+)\s+(-?[\d.]+)\s+(\d+)%', line)
        if not mm: continue
        a, b, mv, gap, rise, p = mm.groups()
        i += 1
        n = nodes[b]
        note = n[7]
        ln = lnotes.get((a, b), "")
        if ln: note = ln if not note or a+b=="" else (ln if (a,b) in (("L1","W2"),("CP1","B2")) else note)
        if win.get((a,b)): note += "; %s s window" % win[(a,b)]
        role = n[1]
        lab = b + (" (%s)" % role if role else "")
        pct = "-" if mv == "ladder" else p + "%"
        print("| %d | %s → %s | %s | %s | %s | %s | %s; %s, %s, %s | %s |" % (i, a, lab, mv, "%.0f" % float(gap), "%+.0f" % float(rise) if mv!="ladder" else "+%s" % rise, pct, n[2], n[3], n[4], n[5], note))
    print()
