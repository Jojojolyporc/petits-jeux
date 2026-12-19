# Carte du niveau 12 « Le cœur de la Terre » (40 × 44) : caverne ronde ; le Diable, colossal, occupe le haut (bras a, tête h, cœur o) ;
# le cœur de la Terre derrière lui ; quatre piliers ; départ en bas.
import sys, math
W, H = 40, 44
g = [['#'] * W for _ in range(H)]
cx, cy = 19.5, 24
for y in range(5, H - 1):
    for x in range(1, W - 1):
        if ((x - cx) / 18.6) ** 2 + ((y - cy) / 19.5) ** 2 < 1 or y < 12: g[y][x] = '.'
for y in range(5, 12):
    for x in range(1, W - 1): g[y][x] = '.'
for (x, y) in [(9, 20), (30, 20), (9, 32), (30, 32)]:
    for dy in (0, 1):
        for dx in (0, 1): g[y + dy][x + dx] = '#'
for y in range(12, H - 2):                       # sillon de lave refroidie au centre
    for x in (19, 20):
        if g[y][x] == '.': g[y][x] = ','
g[6][19] = 'h'; g[8][7] = 'a'; g[8][32] = 'a'; g[11][19] = 'o'
g[H - 4][19] = 'S'
for (x, y) in [(3, 14), (36, 14)]: g[y][x] = 'c'
rows = [''.join(r) for r in g]
open('coeur_terre.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
