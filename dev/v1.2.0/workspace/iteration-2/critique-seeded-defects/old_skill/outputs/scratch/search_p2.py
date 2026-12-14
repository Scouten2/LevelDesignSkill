import itertools, json, subprocess, sys
SK="/home/user/LevelDesignSkill/level-design-workspace/skill-snapshot/scripts/grid_puzzle_solve.py"
base=["#######","#.--###","#-#-###","#-$$-@#","#-#-###","#.--###","#######"]
g=[list(r) for r in base]
interior_walls=[(c,r) for r in range(1,6) for c in range(1,6) if g[r][c]=='#']
res=[]
for k in (0,1,2):
  for flips in itertools.combinations(interior_walls,k):
    h=[row[:] for row in g]
    for c,r in flips: h[r][c]='-'
    txt="\n".join("".join(x) for x in h)+"\n"
    p=subprocess.run(["python3","-I",SK,"-","--metrics","--json"],input=txt,capture_output=True,text=True)
    try: j=json.loads(p.stdout)
    except Exception: continue
    if j["result"]!="solvable": continue
    m=j["metrics"]
    res.append((m["first_move_traps"]["traps"],j["pushes"],j["moves"],m["box_changes"],flips,txt))
res.sort(key=lambda x:(-x[0],-x[1]))
for r in res[:8]: print(r[:5]); print(r[5])
