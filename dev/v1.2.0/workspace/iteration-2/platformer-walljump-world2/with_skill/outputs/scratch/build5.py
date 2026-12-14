import sys
W,H=100,20
g=[['-']*W for _ in range(H)]
def rect(c0,c1,r0,r1,ch='X'):
    for r in range(r0,r1+1):
        for c in range(c0,c1+1): g[r][c]=ch
def put(c,r,ch): g[r][c]=ch
rect(0,74,0,0); rect(0,0,0,19)            # cave ceiling (sky from col 75), left wall
# A  Start meadow
rect(1,18,19,19); put(3,18,'@')
for c,r in [(7,16),(8,15),(9,16)]: put(c,r,'o')
# B  Learn: the wall that says no (C1, 6 tall) + hanging wall H1 -> 3-wide chimney
rect(14,15,1,15); rect(19,34,13,19)
for c,r in [(17,15),(17,11)]: put(c,r,'o')
for c in (24,25,26): put(c,11,'o')
# C  Develop: broken left wall (C1 below, window, H2 above), C2 6 above C1
rect(33,34,1,8); rect(35,37,19,19); rect(38,52,7,19)
put(36,18,'o')
# D  Twist: the pit that isn't a trap; checkpoint at the bottom; H3 + C3
rect(53,60,19,19); put(54,18,'C')
for c,r in [(53,10),(54,13),(55,16)]: put(c,r,'o')
rect(56,57,1,15); rect(61,70,7,19)
# E  Mastery: step S, hanging wall H4, spike-floored chimney, pillar P, final jump over a pit-chimney
rect(71,74,13,19); put(72,12,'C'); rect(73,74,1,8)
for c in (75,76,77): put(c,19,'^')
rect(78,79,7,19)
rect(83,99,5,19)
for c,r in [(76,15),(76,11),(81,3)]: put(c,r,'o')
put(95,4,'F')
open(sys.argv[1],'w').write('\n'.join(''.join(r) for r in g)+'\n')
