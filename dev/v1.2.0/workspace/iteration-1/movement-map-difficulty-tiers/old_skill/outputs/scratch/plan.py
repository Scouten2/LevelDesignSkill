import importlib,sys,io,contextlib
S=64
for t in ['t1','t3','t5']:
    with contextlib.redirect_stdout(io.StringIO()):
        m=importlib.import_module(t)
    from gen import build
    _,pos=build('x','x',m.nodes,m.links)
    xs=[p[0]-p[3]/2 for p in pos.values()]+[p[0]+p[3]/2 for p in pos.values()]
    ys=[p[1]-p[4]/2 for p in pos.values()]+[p[1]+p[4]/2 for p in pos.values()]
    x0,y0=min(xs),min(ys); W=int((max(xs)-x0)/S)+2; H=int((max(ys)-y0)/S)+2
    g=[[' ']*W for _ in range(H)]
    for n,(x,y,z,w,d) in pos.items():
        for i in range(int((x-w/2-x0)/S),int((x+w/2-x0)/S-1e-9)+1):
            for j in range(int((y-d/2-y0)/S),int((y+d/2-y0)/S-1e-9)+1):
                g[j][i]='#'
    for n,(x,y,z,w,d) in pos.items():
        i=int((x-w/2-x0)/S); j=int((y-y0)/S)
        for k,c in enumerate(n):
            if i+k<W: g[j][i+k]=c
    print('==',t)
    for row in reversed(g): print(''.join(row).rstrip())
