import json, random, subprocess, sys
S="/home/user/LevelDesignSkill/level-design-workspace/skill-new/scripts/grid_puzzle_solve.py"
def solve(grid, *args):
    p = subprocess.run(["python3","-I",S,"-","--json",*args], input="\n".join(grid), capture_output=True, text=True)
    try: return json.loads(p.stdout)
    except Exception: return None
def run(frame, nboxes, trials, seed, minmoves, maxmoves, npillars):
    random.seed(seed)
    base=[list(r) for r in frame]
    H=len(base); W=len(base[0])
    ice=[(c,r) for r in range(H) for c in range(W) if base[r][c]=='~']
    flo=[(c,r) for r in range(H) for c in range(W) if base[r][c]=='-']
    seen=set(); out=[]
    for t in range(trials):
        g=[row[:] for row in base]
        for (c,r) in random.sample(ice, npillars): g[r][c]='#'
        cells=random.sample(flo, 1+2*nboxes)
        c,r=cells[0]; g[r][c]='@'
        for (c,r) in cells[1:1+nboxes]: g[r][c]='$'
        for (c,r) in cells[1+nboxes:]: g[r][c]='.'
        grid=["".join(x) for x in g]
        k="\n".join(grid)
        if k in seen: continue
        seen.add(k)
        j=solve(grid,"--max-seconds","5")
        if not j or j["result"]!="solvable": continue
        if not (minmoves<=j["moves"]<=maxmoves): continue
        if "ice" not in j["rules_used"]: continue
        j2=solve(grid,"--metrics","--classes","--max-seconds","10")
        if j2["classes"]["count"]!=1: continue
        m=j2["metrics"]
        if m["first_move_traps"]["traps"]<1: continue
        nf=solve(grid,"--forbid","ice")
        out.append((j["moves"],j["pushes"],m["counter_intuitive_pushes"],m.get("entanglement_excess"),m["dead_end_ratio"],j["solution"], nf["solution"] if nf else None, k))
    out.sort(key=lambda x:(-x[2],-x[0]))
    for o in out[:8]:
        print(o[:7]); print(o[7]); print()
    print(len(out),"hits")
if __name__=="__main__":
    frame=open(sys.argv[1]).read().split("\n"); frame=[f for f in frame if f]
    run(frame,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]))
