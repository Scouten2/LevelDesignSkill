import sys
g=[l.rstrip("\n") for l in open(sys.argv[1]) if l.strip()]
V={(c,r) for r,row in enumerate(g) for c,ch in enumerate(row) if ch in "-o@X"}
E=sum(1 for (c,r) in V for d in ((1,0),(0,1)) if (c+d[0],r+d[1]) in V)
# components
seen=set();comp=0
for v in V:
    if v in seen: continue
    comp+=1;st=[v];seen.add(v)
    while st:
        c,r=st.pop()
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(c+d[0],r+d[1])
            if n in V and n not in seen: seen.add(n);st.append(n)
print(sys.argv[1],"walkable",len(V),"independent cycles",E-len(V)+comp,"components",comp)
