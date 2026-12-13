from gen import N,build
def R(n,**k): d={'fail':'respawn '+n}; d.update(k); return d
nodes=[
 N('S',at=(0,0,64),w=256,d=256,role='start, checkpoint',room=1,note='start pad'),
 N('B1','S','+x',48,40,room=1,note='step 1: plain jump works'),
 N('B2','B1','+x',32,62,room=1,note='step 2: 62u rise, yellow pipe band = crouch-jump'),
 N('CP1','B2','+x',64,60,w=192,d=192,role='checkpoint',room=(1,2),note='step 3 / doorway, ladder base'),
 N('L1','CP1','+y',0,192,role='rest',room=2,note='ladder top'),
 N('B4','L1','+y',160,room=2),
 N('B5','B4','+y',176,-32,room=2),
 N('B6','B5','+y',48,60,room=2,note='pipe band'),
 N('CP2','B6','+y',184,w=192,d=192,role='checkpoint',room=(2,3),note='doorway pad'),
 N('C1','CP2','+x',128,room=3,note='crumbles 2 s after touch'),
 N('C2','C1','+x',144,16,room=3,note='crumbles 2 s after touch'),
 N('B8','C2','+x',160,room=3,note='ladder base'),
 N('B9','B8','+x',0,256,role='rest',room=3,note='ladder top'),
 N('B10','B9','+x',192,room=3),
 N('END','B10','+x',40,62,w=256,d=256,role='goal',room=3,note='pipe band; end pad'),
]
links=[('S','B1','jump',R('S')),('B1','B2','crouchjump',R('S')),('B2','CP1','crouchjump',R('S')),
 ('CP1','L1','ladder'),('L1','B4','jump',R('CP1')),('B4','B5','jump',R('CP1')),('B5','B6','crouchjump',R('CP1')),('B6','CP2','jump',R('CP1')),
 ('CP2','C1','jump',R('CP2')),('C1','C2','jump',R('CP2',win=2)),('C2','B8','jump',R('CP2',win=2)),
 ('B8','B9','ladder'),('B9','B10','jump',R('CP2')),('B10','END','crouchjump',R('CP2'))]
md,pos=build('T3','Course 2',nodes,links)
open('t3.md','w').write(md)
for k,v in pos.items(): print(k,v)
