import random, sys
from gen import gen, render, first_toward
from search import stats
W,H,N,seed,minopt=map(int,sys.argv[1:6]); rng=random.Random(seed); found=[]; solv=0
for i in range(N):
    g=gen(W,H,rng)
    if not g: continue
    walls,X,start=g
    st=stats(walls,X,start)
    if not st: continue
    solv+=1
    if st['opt']<minopt: continue
    ft=first_toward(start,X,st['sol'][0])
    found.append((st['opt'],ft,-st['nsol'],render(W,H,walls,X,start),st))
found.sort(key=lambda x:(x[1],x[0],x[2]),reverse=True)
for f in found[:8]:
    print(f[0],'toward' if f[1] else '',f[4]['nsol'],f[4]['sol'],f[4]['fm'],'states',f[4]['states'],'dead',f[4]['dead']); print(f[3]); print()
print(solv,len(found))
