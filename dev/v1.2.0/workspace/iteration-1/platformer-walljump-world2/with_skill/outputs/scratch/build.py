import sys
W,H=98,20
g=[['-']*W for _ in range(H)]
def fill(c0,c1,r0,r1,ch='X'):
    for c in range(c0,c1+1):
        for r in range(r0,r1+1): g[r][c]=ch
def put(c,r,ch): g[r][c]=ch
GROUND=17
# ground everywhere first (rows 17-19)
fill(0,W-1,GROUND,H-1)
# --- A. start cave: cols 0-12 rock above row 10; col 0 wall
fill(0,0,0,H-1)
fill(0,12,0,10)
fill(12,12,0,14)          # cave right wall = shaft left wall; doorway rows 15-16
fill(10,12,3,4,'-')       # optional alcove high in the shaft's left wall
put(10,4,'o'); put(11,4,'o')
put(2,16,'@')
put(6,16,'o'); put(8,16,'o')
# --- B. LEARN shaft cols 13-15, floor row 17; right wall = plateau 1
fill(16,16,0,5)           # lintel over the exit window (rows 6-7)
fill(16,27,8,H-1)         # plateau 1 surface row 8
for (c,r) in [(13,14),(15,12),(13,10),(15,8)]: put(c,r,'o')
put(21,7,'C')
# steps down
fill(28,30,11,H-1); fill(31,33,14,H-1)
# --- D. DEVELOP: doorway under slab col 39, bottomless pit cols 40-42, cliff col 43+
fill(39,39,2,14)
fill(40,42,GROUND,H-1,'-')
fill(43,50,8,H-1)         # plateau 2 surface row 8
for (c,r) in [(41,13),(41,10)]: put(c,r,'o')
put(46,7,'C')
# --- T. TWIST: well cols 53-55 (floored), spike-faced tower cols 56-61, hollow inside
fill(56,56,2,5,'^'); fill(56,56,6,14)
fill(57,57,2,14)
fill(61,61,2,H-1)
for (c,r) in [(53,10),(53,13),(57,16),(59,12),(59,8),(59,4)]: put(c,r,'o')
# --- drop down the far side
fill(62,64,8,H-1); fill(65,67,12,H-1)
put(70,16,'C')
put(72,16,'o')
# --- M. MASTERY: doorway under slab col 76, spike floor cols 77-79, thorns, summit
fill(76,76,3,14)
fill(77,79,17,18,'-'); fill(77,79,19,19,'^')   # spike-bottomed pit under the final shaft
fill(80,W-1,5,H-1)
fill(75,75,3,9,'^')   # outer (left) face of the final slab is spiked up top
put(79,11,'^'); put(77,7,'^')   # spike nubs jutting into the shaft, alternate sides
for (c,r) in [(78,13),(78,9),(78,5)]: put(c,r,'o')
put(90,4,'F'); put(84,4,'o'); put(86,4,'o')
fill(W-1,W-1,0,H-1)
print('\n'.join(''.join(x) for x in g))
