# Carte du niveau 9 « L'église noire, assiégée » : la nef de l'église noire, vue en grand (arène).
# 40 × 50 cases : deux rangées de piliers, des bancs cassables (D), l'autel au fond, départ au centre.
import sys
W, H = 40, 50
g = [['#'] * W for _ in range(H)]
for y in range(1, H - 1):
    for x in range(1, W - 1): g[y][x] = '.'
for y in range(5, H - 4, 6):                       # piliers 2 × 2
    for x in (9, 29):
        for dy in (0, 1):
            for dx in (0, 1): g[y + dy][x + dx] = '#'
for y in range(10, H - 6, 4):                      # bancs, coupés par l'allée centrale
    if 22 <= y <= 27: continue
    for x in list(range(12, 18)) + list(range(22, 28)): g[y][x] = 'D'
for x in range(16, 24):                            # autel
    g[2][x] = '#'; g[3][x] = '#' if x in (16, 23) else g[3][x]
for y in range(4, H - 1):                          # tapis de l'allée centrale
    for x in (19, 20):
        if g[y][x] == '.': g[y][x] = ','
g[25][19] = 'S'
for (x, y) in ((3, 3), (36, 3), (3, 46), (36, 46)): g[y][x] = 'c'
rows = [''.join(r) for r in g]
open('eglise_assiegee.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
