import random, sys, collections
from recoil import step, explore
from search import stats
DIRS={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
def gen(W,H,rng):
    walls={(c,r) for c in range(W) for r in range(H) if c in(0,W-1) or r in(0,H-1)}
    for _ in range(rng.randint(3,9)):
        walls.add((rng.randint(1,W-2),rng.randint(1,H-2)))
    floor=[(c,r) for c in range(1,W-1) for r in range(1,H-1) if (c,r) not in walls]
    rng.shuffle(floor)
    X=floor.pop()
    nb=[(X[0]+dx,X[1]+dy) for dx,dy in DIRS.values()]
    if any(n in walls for n in nb): return None
    p=floor.pop()
    nw=rng.randint(1,3)
    ws=[f for f in floor if f not in nb][:nw]
    h=rng.randint(1,3)
    return walls,X,(p,h,frozenset(ws))
def render(W,H,walls,X,start):
    p,h,ws=start; out=['held %d'%h]
    for r in range(H):
        s=''
        for c in range(W):
            q=(c,r)
            s+='#' if q in walls else '@' if q==p else 'o' if q in ws else 'X' if q==X else '-'
        out.append(s)
    return '\n'.join(out)
def first_toward(start,X,d):
    p=start[0]; dx,dy=DIRS[d]
    if dx: return p[1]==X[1] and (X[0]-p[0])*dx>0
    return p[0]==X[0] and (X[1]-p[1])*dy>0
if __name__=='__main__':
    W,H,N,seed=map(int,sys.argv[1:5]); rng=random.Random(seed); found=[]
    for i in range(N):
        g=gen(W,H,rng)
        if not g: continue
        walls,X,start=g
        st=stats(walls,X,start)
        if not st or st['opt']<7: continue
        d0=st['sol'][0]
        ok=[d for d,v in st['fm'].items() if v]
        if not all(first_toward(start,X,d) for d in ok): continue
        found.append((st['opt'],-st['nsol'],render(W,H,walls,X,start),st))
    found.sort(key=lambda x:(x[0],x[1]),reverse=True)
    for f in found[:6]:
        print(f[0],f[3]['nsol'],f[3]['sol'],f[3]['fm'],'states',f[3]['states'],'dead',f[3]['dead']); print(f[2]); print()
    print(len(found))
