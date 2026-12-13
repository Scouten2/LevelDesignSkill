import json, random, subprocess, sys
from gen import solve
W,H,NB,TRI,SEED,MINM,MAXM,PICE,PWALL=map(float,sys.argv[1:10])
W,H,NB,TRI,SEED,MINM,MAXM=map(int,(W,H,NB,TRI,SEED,MINM,MAXM))
random.seed(SEED); out=[]
for t in range(TRI):
    g=[['#']*W for _ in range(H)]
    for r in range(1,H-1):
        for c in range(1,W-1):
            x=random.random()
            g[r][c]='#' if x<PWALL else ('~' if x<PWALL+PICE else '-')
    flo=[(c,r) for r in range(H) for c in range(W) if g[r][c]=='-']
    if len(flo)<1+2*NB: continue
    cells=random.sample(flo,1+2*NB)
    c,r=cells[0]; g[r][c]='@'
    for (c,r) in cells[1:1+NB]: g[r][c]='$'
    for (c,r) in cells[1+NB:]: g[r][c]='.'
    grid=["".join(x) for x in g]
    j=solve(grid,"--max-seconds","3")
    if not j or j["result"]!="solvable" or not(MINM<=j["moves"]<=MAXM) or "ice" not in j["rules_used"]: continue
    nf=solve(grid,"--forbid","ice","--max-seconds","3")
    # replay no-ice plan on ice
    if nf and nf["result"]=="solvable":
        rp=solve(grid,"--intended",nf["solution"],"--max-seconds","3")
        if rp and rp.get("intended",{}).get("solves"): continue
    j2=solve(grid,"--metrics","--classes","--max-seconds","10")
    if j2["classes"]["count"]>2: continue
    m=j2["metrics"]
    out.append((m["counter_intuitive_pushes"],m.get("entanglement_excess"),j["moves"],j["pushes"],j2["classes"]["count"],m["first_move_traps"]["traps"],j["solution"],"\n".join(grid)))
out.sort(key=lambda o:(-(o[0] or 0)-(o[1] or 0),-o[2]))
for o in out[:10]:
    print(o[:7]); print(o[7]); print()
print(len(out),"hits")
