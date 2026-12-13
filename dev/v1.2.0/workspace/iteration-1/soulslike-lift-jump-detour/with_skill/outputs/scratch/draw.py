# Section at X=5.75 looking west: horizontal = Z (south left, north right), vertical = Y.
# 1 col = 0.5 m, 1 row = 1 m.
z0, z1, y0, y1 = -8.0, 10.5, -14, 32
W = int((z1 - z0) / 0.5) + 1
H = y1 - y0 + 1
can = [[' '] * W for _ in range(H)]
def c(z): return int(round((z - z0) / 0.5))
def r(y): return int(round(y1 - y))
def hline(za, zb, y, ch):
    for i in range(c(za), c(zb) + 1): can[r(y)][i] = ch
def vline(z, ya, yb, ch):
    for y in range(int(ya), int(yb) + 1): can[r(y)][c(z)] = ch
def put(z, y, s):
    for k, ch in enumerate(s): can[r(y)][c(z) + k] = ch
hline(-7, 0.0, 0, '=')            # lower landing floor
hline(-3.5, -1.5, 0, ':')             # grate
hline(-7, 1.5, -10, '=')          # cellar floor
vline(-7, -10, 0, '|')            # cellar south wall
for y in range(-10, 0): put(-6.5, y, 'S')   # spiral stair
put(-6.5, 0, 'T')                 # trapdoor
vline(1.5, -13, -11, '|'); vline(1.5, -7, 23, '|')   # well south wall, cellar gate opening -10..-8
vline(4.0, -13, 19, '|'); vline(4.0, 23, 30, '|'); vline(-7, 1, 30, ' ')   # well north wall, gallery gate 20..22
hline(1.5, 4.0, -13, '_')         # well pit
hline(2.0, 3.5, 20, '#'); hline(2.0, 3.5, 19, '#')  # weight at top (dashed meaning: when car is at bottom)
hline(2.0, 3.5, -10, '#'); hline(2.0, 3.5, -11, '#')
hline(1.5, 4.0, 24, '^')          # pulley housing roof over well
hline(4.0, 8.0, 20, '=')          # gallery floor
hline(4.0, 8.0, 24, '-')          # gallery ceiling
vline(8.0, 20, 24, '|')
hline(4.0, 10.0, 30, '=')
put(-6.5, 0, 'T')
hline(-7, 1.5, -1, '-'); hline(-7,-6.5,0,'=')           # cellar vault underside (ceiling)
put(-6.5, 0, 'T')
put(2.5, 20, 'W'); put(2.5, -10, 'W')
out = []
for i, row in enumerate(can):
    y = y1 - i
    lab = f"{y:>4} " if y % 2 == 0 else "     "
    out.append(lab + ''.join(row).rstrip())
print('\n'.join(out))
axis = [' '] * W
for z in range(-8, 11, 2):
    lab = str(z); k = c(z)
    for j, ch in enumerate(lab):
        if k + j < W: axis[k + j] = ch
print('  Z: ' + ''.join(axis))
