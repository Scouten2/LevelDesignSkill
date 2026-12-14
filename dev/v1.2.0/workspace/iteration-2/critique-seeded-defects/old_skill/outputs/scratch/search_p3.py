import itertools, json, subprocess
SK="/home/user/LevelDesignSkill/level-design-workspace/skill-snapshot/scripts/grid_puzzle_solve.py"
base=open("/home/user/LevelDesignSkill/level-design-workspace/iteration-1/critique-seeded-defects/old_skill/outputs/puzzle3.txt").read().split()
g=[list(r) for r in base]; W=len(g[0]); H=len(g)
INT="drdrrruLdllulullddrRRRRuLLdllluurrDullddrRR"
cells=[(c,r) for r in range(1,H-1) for c in range(1,W-1) if g[r][c] in "#-"]
out=[]
for k in (1,2):
  for flips in itertools.combinations(cells,k):
    h=[row[:] for row in g]
    for c,r in flips: h[r][c]= '-' if h[r][c]=='#' else '#'
    txt="\n".join("".join(x) for x in h)+"\n"
    p=subprocess.run(["python3","-I",SK,"-","--metrics","--json","--intended",INT],input=txt,capture_output=True,text=True)
    try: j=json.loads(p.stdout)
    except Exception: continue
    if j["result"]!="solvable": continue
    m=j["metrics"]
    out.append((j["pushes"],j["moves"],m["box_changes"],m["counter_intuitive_pushes"],m["first_move_traps"]["traps"],flips,json.dumps(j.get("intended"))[:160],txt))
out.sort(key=lambda x:(-x[0],-x[1]))
for o in out[:6]: print(o[:7]); print(o[7])
