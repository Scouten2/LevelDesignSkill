import sys, heapq, itertools
g=[l.rstrip('\n') for l in open(sys.argv[1])]
H=len(g); W=len(g[0])
MOVE=7; SIGHT=12
def tier(c,r):
    ch=g[r][c]
    if ch in '~:;': return -1
    if 37<=c<=38 and 6<=r<=13: return 1
    return 0
def cost(ch,flood):
    if ch in '#OToxs'.replace('s',''): return None
    if ch=='~': return 2
    if ch==':': return 3 if flood>=6 else 2
    if ch==';': return 3 if flood>=4 else 2
    return 1
def nbrs(c,r):
    for dc,dr in ((1,0),(-1,0),(0,1),(0,-1)):
        x,y=c+dc,r+dr
        if 0<=x<W and 0<=y<H: yield x,y
def can_step(a,b):
    ta,tb=tier(*a),tier(*b)
    if ta==tb: return True
    if ta==0 and tb==-1: return True                 # drop into water anywhere
    if ta==-1 and tb==0: return g[b[1]][b[0]]=='H'   # climb only at ladders
    if {ta,tb}=={0,1}: return '^' in (g[a[1]][a[0]],g[b[1]][b[0]])
    return False
def dij(src,flood=0,deep_ok=True,avoid_water=False):
    D={src:0};pq=[(0,src)]
    while pq:
        d,u=heapq.heappop(pq)
        if d>D[u]: continue
        for v in nbrs(*u):
            ch=g[v[1]][v[0]]; c=cost(ch,flood)
            if c is None or not can_step(u,v): continue
            if c==3 and not deep_ok: continue
            if avoid_water and ch in '~:;': continue
            if d+c<D.get(v,1e9): D[v]=d+c; heapq.heappush(pq,(d+c,v))
    return D
def find(ch): return [(c,r) for r in range(H) for c in range(W) if g[r][c]==ch]
dep=(2,9); h1,h2=sorted(find('h'))
evA=[p for p in find('E') if p[0]<5]; evB=[p for p in find('E') if p[0]>30]
def adj_cost(D,t):   # reach a tile adjacent to the hostage (interaction)
    return min([D[n] for n in nbrs(*t) if n in D]+[D.get(t,1e9)])
def turns(x): return f"{x} tiles = {x/MOVE:.1f} move actions = {x/(2*MOVE):.1f} dash-turns"
for fl in (0,4,6):
    print(f"--- water state: {'start' if fl==0 else 'after T%d flood'%fl}")
    D=dij(dep,fl); Ddry=dij(dep,fl,avoid_water=True)
    print(" deploy->H1 (dry):",turns(adj_cost(Ddry,h1)),"| any route:",turns(adj_cost(D,h1)))
    print(" deploy->H2 (dry):",turns(adj_cost(Ddry,h2)),"| any route:",turns(adj_cost(D,h2)))
    for name,src in (('H1',h1),('H2',h2)):
        Dh=dij(src,fl,deep_ok=False)
        print(f" {name}->evacA (no swimming):",turns(min(Dh.get(p,1e9) for p in evA)),
              f"| {name}->evacB:",turns(min(Dh.get(p,1e9) for p in evB)))
    Dd=dij(h1,fl); print(" H1->H2:",turns(adj_cost(Dd,h2)))
# unreachable floor
D=dij(dep,0); floor=[(c,r) for r in range(H) for c in range(W) if cost(g[r][c],0)]
print("unreachable walkable tiles at start:",[p for p in floor if p not in D])
# LOS / pod sight
def blocks(ch): return ch in '#OT'
def los(a,b):
    (x0,y0),(x1,y1)=a,b; n=max(abs(x1-x0),abs(y1-y0))*4
    for i in range(1,n):
        x=x0+(x1-x0)*i/n; y=y0+(y1-y0)*i/n
        cx,cy=int(round(x)),int(round(y))
        if (cx,cy) in (a,b): continue
        if blocks(g[cy][cx]): return False
    return True
pods={'P1':[(18,7),(18,12)],'P2':[(26,7),(26,12),(27,9)],'P3':[(31,9),(34,13),(38,7)]}
seen={}
for p,mem in pods.items():
    s=set()
    for m in mem:
        for t in floor:
            d2=abs(t[0]-m[0])**2+abs(t[1]-m[1])**2
            trench = tier(*t)==-1 and any(tier(*n)==0 and g[n[1]][n[0]] not in '#OT' for n in nbrs(*t))
            if trench and tier(*m)==0 and d2>16: continue   # under the platform lip
            if d2<=SIGHT**2 and los(m,t): s.add(t)
    seen[p]=s
print("deploy tiles seen by any pod:",[t for t in find('s')+[dep] if any(t in s for s in seen.values())])
for a,b in itertools.combinations(pods,2):
    ov=seen[a]&seen[b]; cols=sorted({t[0] for t in ov})
    print(f"{a}&{b} overlap tiles: {len(ov)} cols {cols[:1]}..{cols[-1:]}")
# first column at which a soldier on the platform/hall is seen by each pod
for p in pods:
    print(p,"westmost seen col:",min(t[0] for t in seen[p]))
# pod-to-pod: does any member of one pod see a member of another (mutual activation)?
for a,b in itertools.combinations(pods,2):
    print(a,b,"members see each other:",any(los(x,y) and (x[0]-y[0])**2+(x[1]-y[1])**2<=SIGHT**2 for x in pods[a] for y in pods[b]))
# write sight map
out=[list(r) for r in g]
for t in floor:
    k=[p for p in pods if t in seen[p]]
    if g[t[1]][t[0]] in '-~:;' :
        out[t[1]][t[0]]={0:g[t[1]][t[0]],1:k[0][1] if k else '.'}.get(len(k),'*')
open('sight.txt','w').write('\n'.join(''.join(r) for r in out)+'\n')
print("--- flank via south track bed (before T6 flood)")
D=dij(dep,0); print(" deploy->train rear door (28,16):",turns(D[(28,16)]))
Dh=dij((28,16),0,deep_ok=False); print(" rear door->evacA carrying, no swim:",turns(min(Dh.get(p,1e9) for p in evA)))
Dh=dij((28,16),6,deep_ok=False); print(" rear door->evacA after T6 flood (no swim):",min(Dh.get(p,1e9) for p in evA))
print(" water-only cost deploy->(28,16) through north? n/a")
# north flank: from landing ladder (14,4) to ladder (34,5) vs platform
D=dij((14,5),0); print(" landing (14,5)->east ladder (34,5) any:",D[(34,5)])
Dw=dij((14,4),0); 
print(" landing (14,5)->(34,5) platform only:",dij((14,5),0,avoid_water=True)[(34,5)])
