from gen import N,build
def R(n,**k): d={'fail':'respawn '+n}; d.update(k); return d
nodes=[
 N('S',at=(0,0,64),w=256,d=256,role='start, checkpoint',room=1,note='start pad'),
 N('H1','S','+x',200,w=96,d=96,room=1),
 N('H2','H1','+x',176,32,w=96,d=96,room=1),
 N('H3','H2','+x',64,60,w=96,d=96,room=1,note='pipe band'),
 N('H4','H3','+x',216,w=64,d=96,room=1),
 N('CP1','H4','+x',208,-48,w=192,d=192,role='checkpoint',room=(1,2),note='doorway pad, ladder base'),
 N('L2','CP1','+y',0,224,w=128,d=128,room=2,note='ladder top ledge'),
 N('K1','L2','+y',192,w=96,d=96,room=2,note='crumbles 0.8 s after touch'),
 N('K2','K1','+y',184,16,w=96,d=96,room=2,note='crumbles 0.8 s after touch'),
 N('K3','K2','+y',200,-32,w=96,d=96,room=2),
 N('K4','K3','+y',48,60,w=96,d=96,room=2,note='pipe band'),
 N('CP2','K4','+y',208,w=192,d=192,role='checkpoint',room=(2,3),note='doorway pad'),
 N('F1','CP2','+x',216,w=96,d=64,room=3,note='crumbles 0.8 s after touch'),
 N('F2','F1','+x',176,32,w=96,d=64,room=3,note='crumbles 0.8 s after touch'),
 N('F3','F2','+x',96,60,w=96,d=96,room=3,note='pipe band'),
 N('F4','F3','+x',200,w=64,d=64,room=3),
 N('END','F4','+x',168,-48,w=256,d=256,role='goal',room=3,note='end pad'),
]
links=[('S','H1','jump',R('S')),('H1','H2','jump',R('S')),('H2','H3','crouchjump',R('S')),('H3','H4','jump',R('S')),('H4','CP1','jump',R('S')),
 ('CP1','L2','ladder'),('L2','K1','jump',R('CP1')),('K1','K2','jump',R('CP1',win=0.8)),('K2','K3','jump',R('CP1',win=0.8)),('K3','K4','crouchjump',R('CP1')),('K4','CP2','jump',R('CP1')),
 ('CP2','F1','jump',R('CP2')),('F1','F2','jump',R('CP2',win=0.8)),('F2','F3','crouchjump',R('CP2',win=0.8)),('F3','F4','jump',R('CP2')),('F4','END','jump',R('CP2'))]
md,pos=build('T5','Course 3',nodes,links)
open('t5.md','w').write(md)
for k,v in pos.items(): print(k,v)
