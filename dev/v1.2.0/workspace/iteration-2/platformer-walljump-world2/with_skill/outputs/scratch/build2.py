import sys
W,H=100,20
g=[['-']*W for _ in range(H)]
def rect(c0,c1,r0,r1,ch='X'):
    for r in range(r0,r1+1):
        for c in range(c0,c1+1): g[r][c]=ch
def put(c,r,ch): g[r][c]=ch
# cave ceiling (opens to sky at col 79+), left wall
rect(0,78,0,0); rect(0,0,0,19)
# A: start floor
rect(1,18,17,19)
put(3,16,'@')
for c,r in [(7,14),(8,13),(9,14)]: put(c,r,'o')
# B Learn: hanging wall H1 + cliff C1 (6 tall)
rect(14,15,1,13)
rect(19,34,11,19)
for c,r in [(17,13),(17,9)]: put(c,r,'o')
for c in (24,25,26): put(c,9,'o')
# C Develop: hanging wall H2 above C1's end, shaft cols 35-38, cliff C2 surface row 7
rect(33,34,1,6)
rect(35,38,17,19)
rect(39,52,7,19)
for c in (36,37): put(c,16,'o')
# D Twist: deep pit cols 53-60 with floor, checkpoint at bottom, hanging wall H3, cliff C3
rect(53,60,17,19)
put(54,16,'C')
for c,r in [(53,9),(54,12),(55,15)]: put(c,r,'o')
rect(56,57,1,13)
rect(61,70,6,19)
# E Mastery: step down, spike strip, final spiked shaft to sky
# (step removed)
rect(71,81,17,19)
# (floor spikes removed)
rect(77,78,1,13)
rect(82,99,5,19)
put(82,12,'^'); put(82,13,'^')
put(78,7,'^'); put(78,8,'^')
put(95,4,'F')
for c,r in [(80,10),(80,4)]: put(c,r,'o')
open(sys.argv[1],'w').write('\n'.join(''.join(r) for r in g)+'\n')
