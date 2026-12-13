# Plan view generator: 1 char = 10 m. X 0..450 m (cols 0..44), Y -100..+100 m (rows 0..19, port at top).
W, H = 46, 20
g = [['.' for _ in range(W)] for _ in range(H)]
def col(x): return int(x // 10)
def row(y): return int((y + 100) // 10)
def box(x0, x1, y0, y1, ch):
    for c in range(col(x0), col(x1 - 0.01) + 1):
        for r in range(row(y0), row(y1 - 0.01) + 1):
            if 0 <= c < W and 0 <= r < H:
                g[r][c] = ch
box(220, 460, -30, 30, '#')          # ship hull
box(380, 440, -25, 25, '^')          # dorsal deck (overlay)
box(20, 220, -7, 7, '=')             # firing lane (AIM-C)
box(220, 400, -5, 5, ':')            # bore
box(0, 10, -100, 100, '|')           # mouth curtain
box(0, 20, -15, 15, 'B')             # baffle stack
box(10, 20, 80, 90, 'a')             # arrival dock
box(25, 35, 55, 65, 'o')             # observation deck
box(20, 40, 10, 50, 'g')             # baffle gallery
box(40, 50, -10, 10, 'c')            # calibration walk (F2 crossing)
box(50, 60, -10, 10, 'u')            # under-lane low route (F0)
box(50, 90, -21, -18, 'h')           # high gantry H1
box(72, 113, -36, -24, 'T')          # port tower
box(115, 150, -40, -10, 'P'); box(115, 150, 10, 40, 'P')  # plate yard (lane passes between)
box(150, 160, -50, -40, 'k')         # crane cab
box(160, 175, -37, -27, 'p')         # P tower
box(160, 175, 27, 37, 's')           # S tower
box(170, 180, -6, 6, 'd')            # donut
box(200, 215, -45, -35, 'w')         # port bow scaffold
box(200, 220, 35, 46, 'W')           # starboard bow scaffold
box(210, 220, 40, 46, 'm')           # muzzle arm end
box(200, 210, -50, -45, 'L')         # lighter pad
box(280, 290, -10, -5, 'n'); box(340, 350, 5, 10, 'n')  # niches N1, N2
box(395, 405, -5, 5, 'x')            # breech
box(405, 415, -5, 5, 'D')            # director cab
box(330, 340, 10, 15, '+')           # cradle pivot (shown off-axis for legibility)
ruler1 = ''.join(str((c // 10) % 10) if c % 10 == 0 else ' ' for c in range(W))
ruler2 = ''.join(str(c % 10) for c in range(W))
print('      ' + ruler1)
print('      ' + ruler2)
for r in range(H):
    y0 = -100 + r * 10
    print(f'{y0:+5d} ' + ''.join(g[r]))
