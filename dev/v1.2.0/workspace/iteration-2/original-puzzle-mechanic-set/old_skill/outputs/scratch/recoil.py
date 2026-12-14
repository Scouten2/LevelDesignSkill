"""Solver for 'Recoil' (zero-g throw-to-move) grid puzzles.
Glyphs: # wall, - floor, @ player, o resting weight, X hatch (exit), + player on X.
Header line in file: 'held N' (weights in hand at start). Optional.
Rules:
 THROW d: needs held>=1 and tile next to player in d is not wall/weight.
   weight flies d until next tile is wall or resting weight; rests there.
   player flies -d: stops when next tile is wall; entering a tile with a resting weight
   catches it (held+1) and stops there. held -= 1 for the thrown weight.
 Win: player at rest on X.
"""
import sys, collections, itertools
D = {'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
def load(path):
    held=0; rows=[]
    for line in open(path):
        line=line.rstrip('\n')
        if line.startswith('held'): held=int(line.split()[1]); continue
        if line.strip()=='' : continue
        rows.append(line)
    walls=set(); ws=set(); exit_=None; p=None
    for r,row in enumerate(rows):
        for c,ch in enumerate(row):
            if ch=='#': walls.add((c,r))
            elif ch=='o': ws.add((c,r))
            elif ch=='X': exit_=(c,r)
            elif ch=='@': p=(c,r)
            elif ch=='+': p=(c,r); exit_=(c,r)
            elif ch=='-': pass
            else: raise SystemExit('bad glyph %r at %s'%(ch,(c,r)))
    return rows,walls,exit_,(p,held,frozenset(ws))
def step(walls,state,d):
    p,h,ws=state
    if h<1: return None
    dx,dy=D[d]
    n=(p[0]+dx,p[1]+dy)
    if n in walls or n in ws: return None
    w=n
    while True:
        nn=(w[0]+dx,w[1]+dy)
        if nn in walls or nn in ws: break
        w=nn
    ws2=set(ws); ws2.add(w)
    q=p; h2=h-1
    while True:
        nq=(q[0]-dx,q[1]-dy)
        if nq in walls: break
        q=nq
        if q in ws2:
            ws2.discard(q); h2+=1; break
    return (q,h2,frozenset(ws2))
def solve(walls,exit_,start,maxn=2_000_000):
    prev={start:None}; dq=collections.deque([start]); goal=None
    while dq:
        s=dq.popleft()
        if s[0]==exit_: goal=s; break
        for d in 'UDLR':
            t=step(walls,s,d)
            if t and t not in prev:
                prev[t]=(s,d); dq.append(t)
                if len(prev)>maxn: return 'unknown',None,prev
    if not goal: return 'unsolvable',None,prev
    path=[]; s=goal
    while prev[s]: s,d=prev[s]; path.append(d)
    return 'solvable',''.join(reversed(path)),prev
def explore(walls,start):
    seen={start}; dq=collections.deque([start]); edges={}
    while dq:
        s=dq.popleft(); edges[s]=[]
        for d in 'UDLR':
            t=step(walls,s,d)
            if t: edges[s].append((d,t))
            if t and t not in seen: seen.add(t); dq.append(t)
    return edges
def analyse(path):
    rows,walls,exit_,start=load(path)
    res,sol,prev=solve(walls,exit_,start)
    print(path, res, sol, 'throws=%s'%(len(sol) if sol else '-'))
    edges=explore(walls,start)
    wins={s for s in edges if s[0]==exit_}
    # distance-to-win via reverse BFS
    rev=collections.defaultdict(list)
    for s,es in edges.items():
        for d,t in es: rev[t].append(s)
    dist={w:0 for w in wins}; dq=collections.deque(wins)
    while dq:
        t=dq.popleft()
        for s in rev[t]:
            if s not in dist: dist[s]=dist[t]+1; dq.append(s)
    dead=[s for s in edges if s not in dist]
    print('  states %d, dead-end states %d (ratio %.2f)'%(len(edges),len(dead),len(dead)/max(1,len(edges))))
    if start in dist:
        opt=dist[start]
        # count optimal solutions
        cnt={}
        def count(s):
            if s in cnt: return cnt[s]
            if dist.get(s)==0: cnt[s]=1; return 1
            c=sum(count(t) for d,t in edges[s] if dist.get(t)==dist[s]-1)
            cnt[s]=c; return c
        sols=[]
        def enum(s,acc):
            if len(sols)>20: return
            if dist.get(s)==0: sols.append(acc); return
            for d,t in edges[s]:
                if dist.get(t)==dist[s]-1: enum(t,acc+d)
        enum(start,'')
        print('  optimal solutions:',count(start),sols[:10])
        fm=[]
        for d,t in edges[start]:
            fm.append('%s:%s'%(d,'dead' if t not in dist else dist[t]+1))
        print('  first moves:',' '.join(fm))
        # solutions of length opt+1, opt+2 count
        def countlen(s,k):
            if s[0]==exit_: return 1
            if k==0: return 0
            return sum(countlen(t,k-1) for d,t in edges[s] if t in dist and dist[t]<=k-1)
        for extra in (1,2):
            print('  solutions with <=%d throws: %d'%(opt+extra,countlen(start,opt+extra)))
    return rows,walls,exit_,start,edges,dist
def trace(path,moves):
    rows,walls,exit_,s=load(path)
    for i,d in enumerate(moves,1):
        t=step(walls,s,d)
        if not t: print('illegal at',i,d); return
        s=t
        print('%2d %s player %s held %d weights %s'%(i,d,s[0],s[1],sorted(s[2])))
    print('WIN' if s[0]==exit_ else 'not at exit')
if __name__=='__main__':
    if len(sys.argv)>2: trace(sys.argv[1],sys.argv[2])
    else: analyse(sys.argv[1])
