import itertools, json, subprocess, sys
skill, src = sys.argv[1], sys.argv[2]
g=[list(r) for r in open(src).read().split('\n') if r]
H,Wd=len(g),len(g[0])
cells=[(x,y) for y in range(1,H-1) for x in range(1,Wd-1) if g[y][x] in '#-']
res=[]
for k in (1,2):
    for combo in itertools.combinations(cells,k):
        h=[r[:] for r in g]
        for x,y in combo: h[y][x]= '-' if h[y][x]=='#' else '#'
        txt='\n'.join(''.join(r) for r in h)+'\n'
        j=json.loads(subprocess.run([sys.executable,'-I',skill+'/scripts/grid_puzzle_solve.py','-','--json','--metrics','--classes'],input=txt,capture_output=True,text=True).stdout)
        if j['result']=='solvable':
            m=j['metrics']
            res.append((m['first_move_traps']['traps'],m['box_changes'],m['counter_intuitive_pushes'],-j['classes']['count'],j['pushes'],j['moves'],combo,j['solution']))
res.sort(reverse=True)
for r in res[:15]: print(r)
print(len(res))
