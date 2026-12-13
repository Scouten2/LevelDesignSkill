# v3: linear west->east push, evac NE, overpass east, reinforcement door SE
W, H = 34, 20
g = [['-'] * W for _ in range(H)]
def put(c, r, ch): g[r][c] = ch
def rect(c0, r0, c1, r1, ch):
    for r in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            g[r][c] = ch
rect(0, 0, W-1, 0, '#'); rect(0, H-1, W-1, H-1, '#')
rect(0, 0, 0, H-1, '#'); rect(W-1, 0, W-1, H-1, '#')
# trench rows 7-13 = flooded track bed
rect(1, 7, 32, 13, '~')
rect(1, 7, 2, 13, '#')                  # collapsed west tunnel
rect(31, 7, 32, 13, '#')                # east tunnel bulkhead
rect(31, 4, 32, 6, '#'); rect(31, 15, 32, 18, '#')
# stalled train car cols 10-23 rows 7-10
rect(10, 7, 23, 10, 'T'); rect(11, 8, 22, 9, 'c')
for c in (13, 19):
    put(c, 7, 'd'); put(c, 10, 'd')
for c in (12, 16, 21):
    put(c, 9, 'h')                       # seat banks
put(16, 8, 'H')                          # hostage A
# overpass footbridge (F1) cols 29-30
rect(29, 7, 30, 13, '=')
rect(29, 5, 30, 6, '^'); rect(29, 14, 30, 15, '^')
# office NE (hostage B) cols 21-28 rows 1-3
rect(21, 1, 28, 3, '#'); rect(22, 1, 27, 2, '-')
put(24, 3, 'S'); put(26, 1, 'H'); put(23, 1, 'h')
# evac stairs NE cols 29-32 rows 1-3
rect(29, 1, 32, 3, 'x'); put(31, 2, 'X')
# north platform cover
for c in (8, 13, 18):
    put(c, 4, 'F')
for c in (4, 5, 10, 11, 15, 16):
    put(c, 2, 'h')
for c in (22, 23, 26):
    put(c, 5, 'h')                       # pod 3 sandbags
put(27, 6, 'F')                          # ticket machines
rect(20, 5, 21, 5, 'F')                  # staff locker bank (splits pod 2 / pod 3 sight)
# south platform
put(2, 16, '@'); put(3, 16, 'D'); put(2, 17, 'D'); put(3, 17, 'D')
for c in (8, 14, 20, 26):
    put(c, 16, 'F')
for c in (6, 10, 11, 17, 18, 23):
    put(c, 15, 'h')
rect(16, 17, 17, 17, 'F')                # kiosk
put(11, 18, '#'); put(12, 18, 'B'); put(13, 18, '#')   # breaker alcove
put(32, 14, 'R'); put(32, 13, '#')       # reinforcement door (tunnel service door)
rect(31, 14, 31, 14, '-')
# pods (leader tiles)
put(18, 18, 'E')   # pod 1 + engineer (south platform)
put(16, 5, 'E')    # pod 2 (north platform at car doors)
put(25, 4, 'E')    # pod 3 (office front)
txt = '\n'.join(''.join(r) for r in g) + '\n'
open('map.txt', 'w').write(txt); print(txt)
