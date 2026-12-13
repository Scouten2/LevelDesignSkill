from gen import N,build
R=lambda n:{'fail':'respawn '+n}
nodes=[
 N('S',at=(0,0,64),w=256,d=256,role='start, checkpoint',room=1,note='start pad'),
 N('A1','S','+x',64,room=1),
 N('A2','A1','+x',96,16,room=1),
 N('CP1','A2','+x',80,24,w=192,d=192,role='checkpoint',room=(1,2),note='doorway pad'),
 N('A4','CP1','+y',112,room=2),
 N('A5','A4','+y',96,24,room=2),
 N('A6','A5','+y',64,-32,room=2),
 N('CP2','A6','+y',100,w=192,d=192,role='checkpoint',room=(2,3),note='doorway pad'),
 N('BAL','CP2','-x',0,96,w=192,d=128,role='rest',room=3,note='ladder top'),
 N('A8','BAL','-x',120,room=3),
 N('END','A8','-x',80,16,w=256,d=256,role='goal',room=3,note='end pad + timer'),
]
links=[('S','A1','jump',R('S')),('A1','A2','jump',R('S')),('A2','CP1','jump',R('S')),
 ('CP1','A4','jump',R('CP1')),('A4','A5','jump',R('CP1')),('A5','A6','jump',R('CP1')),('A6','CP2','jump',R('CP1')),
 ('CP2','BAL','ladder',{'note':'ladder on the face of BAL'}),('BAL','A8','jump',R('CP2')),('A8','END','jump',R('CP2'))]
md,pos=build('T1','Course 1',nodes,links)
open('t1.md','w').write(md)
for k,v in pos.items(): print(k,v)
