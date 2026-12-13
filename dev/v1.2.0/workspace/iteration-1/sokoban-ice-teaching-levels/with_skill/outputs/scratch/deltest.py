import sys
from gen import solve
g=[l for l in open(sys.argv[1]).read().split("\n") if l]
base=solve(g,"--classes")
print("base",base["moves"],base["pushes"],base["classes"]["count"],base["solution"])
for r,row in enumerate(g):
    for c,ch in enumerate(row):
        if ch in "-~":
            h=[list(x) for x in g]; h[r][c]='#'
            j=solve(["".join(x) for x in h],"--classes")
            res=j["result"]
            print((c,r),ch,res, j.get("moves"), j.get("pushes"), j["classes"]["count"] if res=="solvable" else "", j.get("solution") if res=="solvable" and j["solution"]!=base["solution"] else "")
