def plan(x0, x1, z0, z1, rects, marks, title):
    W = int((x1 - x0) / 0.5); H = int((z1 - z0) / 0.5)
    can = [['#'] * W for _ in range(H)]
    for (xa, xb, za, zb, ch) in rects:
        for i in range(H):
            for j in range(W):
                x = x0 + (j + 0.5) * 0.5; z = z1 - (i + 0.5) * 0.5
                if xa < x < xb and za < z < zb: can[i][j] = ch
    for (x, z, s) in marks:
        i = int((z1 - z) / 0.5); j = int((x - x0) / 0.5)
        for k, ch in enumerate(s): can[i][j + k] = ch
    print(title)
    for i, row in enumerate(can):
        ztop = z1 - i * 0.5
        lab = f"{ztop:>4.0f} -" if abs(ztop - round(ztop)) < 1e-9 else "      "
        print(lab + ''.join(row))
    print(f"{z0:>4.0f} -")
    axis = [' '] * (W + 1)
    for x in range(int(x0), int(x1) + 1, 2):
        j = int((x - x0) / 0.5)
        for k, ch in enumerate(str(x)):
            if j + k < len(axis): axis[j + k] = ch
    print('  X:  ' + ''.join(axis))

plan(-1.5, 8, -1, 9, [
    (0, 4, 0, 4, ' '), (0.3, 3.7, 0.3, 3.7, 'c'),          # car shaft, car
    (4, 4.5, 0, 4, 'H'),                                     # grille
    (4.5, 7, 1.5, 4, ' '), (4.75, 6.75, 1.75, 3.75, 'w'),   # well, weight
    (0, 7, 4.5, 8, ' '),                                     # gallery
    (0.5, 3.5, 4, 4.5, '_'), (5, 6.5, 4, 4.5, 'G'),          # opening sill, interlock gate
], [(1.0, 7.0, 'L'), (5.5, 7.0, 'B'), (1.5, 2.5, 'CAR'), (5.5, 3.0, 'CW')],
"Plan A, gallery level Y = 20 (north up, 1 char = 0.5 m)")
print()
plan(-1.5, 11.5, -7, 4.5, [
    (-1, 11, -6, 0, ' '), (1, 3, -6.5, -6, ' '),
    (0, 4, 0, 4, ' '), (0.3, 3.7, 0.3, 3.7, 'c'),
    (4, 4.5, 0, 4, 'H'), (4.5, 7, 1.5, 4, ' '),
    (6, 8, -3.5, -1.5, ':'),                                 # grate
    (9, 10, -5.5, -4.5, 'T'),                                # trapdoor
    (0.5, 3.5, -0.3, 0, '_'),                                # interlock gate at car entry
], [(7.5, -5.0, 'g'), (1.5, 2.5, 'CAR'), (1.5, -5.5, 'E')],
"Plan B, lower landing Y = 0 (cellar 10 m below, dashed in your head: X 4.5-10.5, Z -6..1)")
