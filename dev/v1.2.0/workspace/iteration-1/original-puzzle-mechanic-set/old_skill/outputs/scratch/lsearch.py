import sys, itertools
from recoil import load, step
from search import stats
from gen import render
rows,walls,X,_=load(sys.argv[1]); H=len(rows); W=len(rows[0])
floor=[(c,r) for r,row in enumerate(rows) for c,ch in enumerate(row) if ch=='-']
def stacks(start,sol):
    s=start; n=0
    D={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
    for d in sol:
        t=step(walls,s,d); new=t[2]-s[2]
        for w in new:
            nx=(w[0]+D[d][0],w[1]+D[d][1])
            if nx in t[2]: n+=1
        s=t
    return n
def leap(start,sol):
    s=start;R=set();n=0
    for d in sol:
        t=step(walls,s,d)
        if t[0] in R and t[1]>s[1]-1: n+=1
        R|= (t[2]-s[2]); s=t
    return n
res=[]
for p in floor:
  for h in (1,2,3):
    for k in range(int(sys.argv[2])+1):
      for add in itertools.combinations([f for f in floor if f!=p],k):
        st=(p,h,frozenset(add)); r=stats(walls,X,st)
        if r and r['nsol']==1 and stacks(st,r['sol'])==0 and leap(st,r['sol'])>0 and 3<=r['opt']<=5:
            res.append((r['opt'],-h-k,render(W,H,walls,X,st),r['sol'],r['fm']))
res.sort(key=lambda x:(x[0],x[1]),reverse=True)
for x in res[:4]: print(x[0],x[3],x[4]); print(x[2]); print()
print(len(res))
