import sys
from recoil import load
from search import stats
rows,walls,X,(p,h,ws)=load(sys.argv[1]); H=len(rows); W=len(rows[0])
base=stats(walls,X,(p,h,ws)); print('base',base['opt'],base['nsol'],base['sol'],base['fm'])
inner=[w for w in walls if 0<w[0]<W-1 and 0<w[1]<H-1]
for w in sorted(inner):
    st=stats(walls-{w},X,(p,h,ws))
    print('del pillar',w,'->',(st['opt'],st['nsol'],st['sol'],{k:v for k,v in st['fm'].items() if v}) if st else 'UNSOLVABLE')
for w in sorted(ws):
    st=stats(walls,X,(p,h,ws-{w}))
    print('del weight',w,'->',(st['opt'],st['nsol'],st['sol']) if st else 'UNSOLVABLE')
for h2 in range(h-1,h+2):
    if h2==h or h2<0: continue
    st=stats(walls,X,(p,h2,ws)); print('held',h2,'->',(st['opt'],st['nsol'],st['sol'],{k:v for k,v in st['fm'].items() if v}) if st else 'UNSOLVABLE')
