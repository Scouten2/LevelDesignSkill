import math, itertools
DIRS={'+x':(1,0),'-x':(-1,0),'+y':(0,1),'-y':(0,-1)}
KIT="""## Kit

| Kit | Value |
|---|---|
| units | u |
| player_width | 32 |
| player_height | 72 |
| damage_fall | 210 |
| lethal_fall | 650 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 240 | 56 | | | |
| crouchjump | 240 | 65 | | | yes |
"""
def N(n,frm=None,dir=None,gap=0,rise=0,w=128,d=128,role='',room=None,at=None,note='',off=0):
    return dict(n=n,frm=frm,dir=dir,gap=gap,rise=rise,w=w,d=d,role=role,room=room,at=at,note=note,off=off)
def build(title,header,nodes_spec,links,extra_blocked=()):
    pos={};rooms={}
    for s in nodes_spec:
        w,d=s['w'],s['d']
        if s['at']: x,y,z=s['at']
        else:
            p=pos[s['frm']]; dx,dy=DIRS[s['dir']]
            if dx: x=p[0]+dx*(p[3]/2+s['gap']+w/2); y=p[1]+s['off']
            else: y=p[1]+dy*(p[4]/2+s['gap']+d/2); x=p[0]+s['off']
            z=p[2]+s['rise']
        pos[s['n']]=(x,y,z,w,d)
        r=s['room']; rooms[s['n']]=set(r if isinstance(r,(list,tuple)) else [r])
    vis={}
    for l in links:
        if l[2] not in ('ladder','walk','blocked'): vis.setdefault(l[1],[]).append(l[0])
    out=["## Nodes\n","| Node | Role | Landing | X | Y | Z | Visible from | Note |","|---|---|---|---|---|---|---|---|"]
    for s in nodes_spec:
        x,y,z,w,d=pos[s['n']]
        out.append("| %s | %s | %dx%d | %g | %g | %g | %s | %s |"%(s['n'],s['role'],w,d,x,y,z,", ".join(vis.get(s['n'],[])),s['note']))
    out+=["\n## Links\n","| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |","|---|---|---|---|---|---|---|---|---|---|"]
    listed={(l[0],l[1]) for l in links}|{(l[1],l[0]) for l in links}
    for l in links:
        f,t,m=l[0],l[1],l[2]; o=l[3] if len(l)>3 else {}
        cam='' if m in('walk','ladder','blocked') else 'first-person'
        out.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |"%(f,t,m,o.get('gap',''),o.get('rise',''),cam,o.get('fail',''),o.get('dir',''),o.get('win',''),o.get('note','')))
    nb=0
    for a,b in itertools.combinations([s['n'] for s in nodes_spec],2):
        if (a,b) in listed: continue
        if rooms[a]&rooms[b]: continue
        pa,pb=pos[a],pos[b]
        if math.dist(pa[:2],pb[:2])<99999:
            out.append("| %s | %s | blocked | | | | | both | | room wall |"%(a,b)); nb+=1
    for a,b,why in extra_blocked:
        out.append("| %s | %s | blocked | | | | | both | | %s |"%(a,b,why))
    return "# %s\n\n%s\n\n"%(title,header)+KIT+"\n"+"\n".join(out)+"\n", pos
