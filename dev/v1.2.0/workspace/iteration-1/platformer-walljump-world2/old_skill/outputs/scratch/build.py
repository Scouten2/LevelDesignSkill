import sys
W, H = 100, 20
g = [['-'] * W for _ in range(H)]
def rect(c0, c1, r0, r1, ch='X'):
    for r in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            g[r][c] = ch
def put(c, r, ch):
    assert g[r][c] == '-', (c, r, g[r][c]); g[r][c] = ch
rect(0, W - 1, 0, 0)                 # cave ceiling
# A start
rect(0, 36, 17, 19)
put(2, 16, '@')
for c, r in [(7, 14), (8, 13), (9, 14)]: put(c, r, 'o')
# B learn: crevice chimney cols 17-19
rect(15, 16, 1, 12)                  # hanging rock H1
rect(20, 28, 10, 19)                 # cliff K1 (7 tall)
rect(23, 25, 10, 15, '-')            # optional well in K1 (6 deep, floor row 16)
for c, r in [(24, 15), (24, 13)]: put(c, r, 'o')
for c, r in [(18, 14), (18, 11), (18, 8)]: put(c, r, 'o')
# C rest
for c, r in [(30, 12), (31, 14)]: put(c, r, 'o')
put(33, 16, 'C')
# D develop: chimney cols 39-41
rect(37, 38, 1, 12)                  # H2
rect(37, 41, 17, 19)                 # floor under chimney
rect(42, 51, 7, 19)                  # K2 (10 tall)
for c, r in [(40, 14), (40, 11), (40, 8), (40, 5)]: put(c, r, 'o')
put(46, 6, 'C')
# E twist: ledge, lip, floorless shaft cols 58-60 over spikes
rect(52, 57, 12, 19)                 # ledge L
rect(56, 57, 1, 6)                   # lip H3
rect(58, 60, 19, 19, '^')            # spikes at bottom of shaft
rect(61, 68, 4, 19)                  # K3
put(64, 3, 'C')
for c, r in [(70, 6), (72, 12)]: put(c, r, 'o')
# F mastery
rect(69, 70, 9, 19)                  # step ledge S (drop 5 from K3)
rect(71, 76, 15, 19)                 # floor M (drop 5 from S)
rect(75, 76, 1, 9)                   # lip H4
rect(77, 79, 19, 19, '^')
rect(80, 85, 10, 19)                  # K4
rect(84, 85, 1, 4)                   # corridor lip H5
rect(86, 88, 19, 19, '^')
rect(89, 99, 4, 19)                  # K5
for c, r in [(59, 9), (59, 6), (78, 16), (78, 17), (78, 8), (87, 6)]: put(c, r, 'o')
put(96, 3, 'F')
put(81, 9, 'C')
out = '\n'.join(''.join(r) for r in g) + '\n'
open(sys.argv[1] if len(sys.argv) > 1 else 'level.txt', 'w').write(out)
print(out)
