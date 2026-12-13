import sys, itertools, collections
sys.path.insert(0,'.')
from recoil import load, step, solve, explore
def stats(walls,exit_,start):
    edges=explore(walls,start)
    wins={s for s in edges if s[0]==exit_}
    if not wins: return None
    rev=collections.defaultdict(list)
    for s,es in edges.items():
        for d,t in es: rev[t].append(s)
    dist={w:0 for w in wins}; dq=collections.deque(wins)
    while dq:
        t=dq.popleft()
        for s in rev[t]:
            if s not in dist: dist[s]=dist[t]+1; dq.append(s)
    if start not in dist: return None
    cnt={}
    def count(s):
        if s in cnt: return cnt[s]
        if dist[s]==0: cnt[s]=1; return 1
        c=sum(count(t) for d,t in edges[s] if dist.get(t)==dist[s]-1); cnt[s]=c; return c
    sol=[];s=start
    while dist[s]>0:
        for d,t in edges[s]:
            if dist.get(t)==dist[s]-1: sol.append(d); s=t; break
    fm={d:(dist[t]+1 if t in dist else None) for d,t in edges[start]}
    # does final arrival catch a weight on exit in every optimal? check: win states where exit had weight
    return dict(opt=dist[start],nsol=count(start),sol=''.join(sol),fm=fm,states=len(edges),dead=sum(1 for s in edges if s not in dist))
if __name__=='__main__':
    rows,walls,exit_,(p,h,ws)=load(sys.argv[1])
    floor=[(c,r) for r,row in enumerate(rows) for c,ch in enumerate(row) if ch=='-']
    nadd=int(sys.argv[2]); hs=[int(x) for x in sys.argv[3].split(',')]
    res=[]
    for h2 in hs:
      for add in itertools.combinations(floor,nadd):
        st=stats(walls,exit_,(p,h2,frozenset(set(ws)|set(add))))
        if st: res.append((st['opt'],h2,add,st))
    res.sort(key=lambda x:(-x[0]))
    for r in res[:int(sys.argv[4]) if len(sys.argv)>4 else 25]: print(r)
    print(len(res),'solvable configs')
