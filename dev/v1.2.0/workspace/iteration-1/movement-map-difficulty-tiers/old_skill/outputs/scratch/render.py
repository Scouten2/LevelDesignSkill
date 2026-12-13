import importlib,io,contextlib,json,subprocess
from gen import build
for t in ['t1','t3','t5']:
    with contextlib.redirect_stdout(io.StringIO()):
        m=importlib.import_module(t)
    _,pos=build('x','x',m.nodes,m.links)
    r=json.loads(subprocess.run(['python3','-I','../../../../../skill-snapshot/scripts/jump_links.py',t+'.md','--json'],capture_output=True,text=True).stdout)
    print('=====',t,r['result'],r['summary']['tier'],[c for c in r['checks'] if (c.get('status') if isinstance(c,dict) else r['checks'][c]) not in ('PASS','pass')] if isinstance(r['checks'],list) else {k:v for k,v in r['checks'].items()})
    print('| Block | Top size | X | Y | Z | Role / note |\n|---|---|---|---|---|---|')
    for s in m.nodes:
        x,y,z,w,d=pos[s['n']]
        note=", ".join(v for v in [s['role'],s['note']] if v)
        print('| %s | %dx%d | %g | %g | %g | %s |'%(s['n'],w,d,x,y,z,note))
    print()
    print('| # | Jump | Move | Gap | Rise | Use | Miss → | Note |\n|---|---|---|---|---|---|---|---|')
    notes={(l[0],l[1]):l for l in m.links}
    i=0
    for L in r['links']:
        if L['move']=='blocked': continue
        i+=1
        a,b=L['link'].split('->'); o=notes[(a,b)][3] if len(notes[(a,b)])>3 else {}
        use='-' if L['move'] in('ladder','walk') else '%d%%'%round(L['pct']*100)
        nt=[]
        if L.get('window'): nt.append('leave within %gs (block crumbles)'%L['window'])
        print('| %d | %s → %s | %s | %g | %+g | %s | %s | %s |'%(i,a,b,L['move'],L['gap'],L['rise'],use,(L['fail'] or '-').replace('respawn ','tp '),'; '.join(nt)))
    print()
