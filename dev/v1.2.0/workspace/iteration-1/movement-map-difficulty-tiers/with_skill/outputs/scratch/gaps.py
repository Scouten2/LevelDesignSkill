import sys,re,math
md=open(sys.argv[1]).read()
nodes={}
for line in md.splitlines():
    c=[x.strip() for x in line.strip('|').split('|')]
    if len(c)>=8 and re.match(r'^\d+x\d+$',c[2]):
        sx,sy=map(float,c[2].split('x')); nodes[c[0]]=(float(c[3]),float(c[4]),float(c[5]),sx,sy)
for p in sys.argv[2:]:
    a,b=p.split('->'); A,B=nodes[a],nodes[b]
    gx=max(0,abs(A[0]-B[0])-(A[3]+B[3])/2); gy=max(0,abs(A[1]-B[1])-(A[4]+B[4])/2)
    print(p,'gap %.0f rise %.0f'%(math.hypot(gx,gy),B[2]-A[2]))
