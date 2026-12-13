import itertools, json, subprocess, sys
skill, src, sol = sys.argv[1], sys.argv[2], sys.argv[3]
g = [list(r) for r in open(src).read().split('\n') if r]
D = {'u':(0,-1),'d':(0,1),'l':(-1,0),'r':(1,0)}
for y,r in enumerate(g):
    for x,c in enumerate(r):
        if c in '@+': p=(x,y)
boxes={(x,y) for y,r in enumerate(g) for x,c in enumerate(r) if c in '$*'}
touched={p}|set(boxes)
for m in sol:
    dx,dy=D[m.lower()]; n=(p[0]+dx,p[1]+dy)
    if n in boxes:
        b=(n[0]+dx,n[1]+dy); boxes.remove(n); boxes.add(b); touched.add(b)
    p=n; touched.add(p)
free=[(x,y) for y,r in enumerate(g) for x,c in enumerate(r) if c=='-' and (x,y) not in touched]
print('untouched floor', free)
res=[]
for k in (1,2,3):
    for combo in itertools.combinations(free,k):
        h=[r[:] for r in g]
        for x,y in combo: h[y][x]='#'
        txt='\n'.join(''.join(r) for r in h)+'\n'
        out=subprocess.run([sys.executable,'-I',skill+'/scripts/grid_puzzle_solve.py','-','--intended',sol,'--json','--metrics','--classes'],input=txt,capture_output=True,text=True).stdout
        j=json.loads(out)
        if j['result']=='solvable' and j['pushes']==10:
            res.append((k,combo,j['moves'],j['classes']['count'],j['metrics']['first_move_traps']['traps'],j['metrics']['box_changes'],j['metrics']['counter_intuitive_pushes']))
    if res: break
for r in res: print(r)
