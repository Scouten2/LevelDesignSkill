import sys, itertools
from recoil import load
from search import stats
from gen import render
rows,walls,X,(p,h,ws)=load(sys.argv[1])
H=len(rows); W=len(rows[0])
nadd=int(sys.argv[2]); hs=[int(x) for x in sys.argv[3].split(',')]
keep=set(ws)
drop = sys.argv[4] if len(sys.argv)>4 else ''
base=set(ws)
if drop=='dropC': base={w for w in ws if w==(X[0]+1,X[1])}
nb={(X[0]+a,X[1]+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0))}
floor=[(c,r) for r,row in enumerate(rows) for c,ch in enumerate(row) if ch=='-' and (c,r) not in nb]
res=[]
for h2 in hs:
  for k in range(nadd+1):
    for add in itertools.combinations(floor,k):
        st=stats(walls,X,(p,h2,frozenset(base|set(add))))
        if st and st['nsol']<=2:
            fmok=sum(1 for v in st['fm'].values() if v)
            res.append((st['opt'],-st['nsol'],-fmok,h2,add,st['sol'],st['fm'],st['dead'],st['states']))
res.sort(reverse=True)
for r in res[:15]: print(r)
