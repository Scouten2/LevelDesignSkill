import sys
W,H=40,20
g=[['#']*W for _ in range(H)]
def fill(c0,c1,r0,r1,ch):
    for r in range(r0,r1+1):
        for c in range(c0,c1+1): g[r][c]=ch
def put(ch,*cells):
    for c,r in cells: g[r][c]=ch
# street stairs, ticket hall, landing
fill(1,3,7,12,'-'); fill(4,10,4,15,'-'); fill(12,14,4,15,'-')
fill(11,11,4,15,'o'); put('-',(11,6),(11,7),(11,12),(11,13))   # turnstiles, 2 gates
# track beds: shallow; ':' floods at T6, ';' floods at T4
for r in list(range(1,5))+list(range(15,19)):
    for c in range(15,39):
        g[r][c]='~' if c<=22 else (':' if c<=30 else ';')
fill(15,38,5,14,'-')                      # island platform
fill(37,38,6,13,'g'); put('^',(37,5),(37,14))   # maintenance gantry (+1) and stairs
put('H',(14,4),(14,15),(24,5),(21,14),(34,5))   # ladders out of the track bed
# collapsed ceiling slab splits mid / east platform
fill(29,30,8,11,'O')
# booth (H1)
fill(22,26,8,11,'#'); fill(23,25,9,10,'-'); put('/',(24,11)); put('h',(24,9))
# train car on south track (H2)
fill(28,36,15,17,'T'); fill(29,35,16,16,'-'); put('d',(30,15),(34,15),(28,16)); put('h',(33,16))
put('x',(25,18))                           # breaker box
# evac / deploy
put('E',(1,8),(1,9),(1,10),(1,11)); put('s',(2,8),(3,8),(2,11),(3,11)); put('@',(2,9))
put('E',(37,9),(37,10),(38,9),(38,10))
# cover: full 'O', half 'o'
put('O',(5,5),(6,5),(5,6),(6,6),(8,9),(8,10))        # ticket booth, ticket machines
put('o',(5,12),(6,12),(9,5),(9,14),(5,9))             # planters, bins
put('O',(15,9),(15,10))                                # landing pillar pair
put('o',(17,7),(17,8),(17,11),(17,12))                 # pod1 sandbags
put('O',(20,6),(20,13),(28,6),(28,13))                 # pillars
put('o',(25,7),(25,12),(23,13),(24,13),(23,6))           # pod2 sandbags, benches
put('O',(32,6),(31,12))                                # vending machine, kiosk
put('o',(32,11),(34,8),(35,8))                         # sandbags, crates
put('O',(19,2),(20,2)); put('o',(26,3),(32,2),(18,17),(23,16))   # track debris
# enemies
put('e',(18,7),(18,12),(26,7),(26,12),(27,9),(31,9),(34,13),(38,7))
open(sys.argv[1],'w').write('\n'.join(''.join(r) for r in g)+'\n')
