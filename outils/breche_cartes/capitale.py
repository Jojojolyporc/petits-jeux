# Carte du niveau 10 « La capitale » (52 × 60 cases) : quartiers en ruine, grandes places, palais au nord.
# Dix élites (e) postées sur les places et dans les rues ; cour fermée par des décombres (R : Carquois sans fond).
import random, sys
from collections import deque
W, H = 52, 60; random.seed(10)
g = [['#'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
cols = [0, 7, 13, 19, 25, 31, 37, 43, 50]
rows = [0, 7, 14, 21, 28, 35, 42, 49, 58]
for x in cols: rect(x, 0, x + 1, H - 1, ',')
for y in rows: rect(0, y, W - 1, y + 1, ',')
for i in range(len(cols) - 1):
    for j in range(len(rows) - 1):
        x0, x1, y0, y1 = cols[i] + 2, cols[i + 1] - 1, rows[j] + 2, rows[j + 1] - 1
        r = random.random()
        if r < 0.35: rect((x0 + x1) // 2, y0, (x0 + x1) // 2 + 1, y1, '.')      # ruelles de 2 cases : une élite y passe
        elif r < 0.6: rect(x0, (y0 + y1) // 2, x1, (y0 + y1) // 2 + 1, '.')
        elif r < 0.75: rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, '.'); g[(y0 + y1) // 2][(x0 + x1) // 2] = 'D'   # maison effondrée
places = [(2, 16, 12, 26), (39, 16, 49, 26), (14, 30, 36, 40), (2, 44, 12, 54), (39, 44, 49, 54), (19, 51, 31, 57), (14, 2, 36, 12)]
for (x0, y0, x1, y1) in places: rect(x0, y0, x1, y1, ',')
rect(20, 2, 30, 6, '#')                       # palais au fond de la place nord
for (x, y) in [(16, 32), (34, 32), (16, 38), (34, 38), (25, 35)]: g[y][x] = 'T' if (x, y) != (25, 35) else 'W'
# cour fermée (zone complémentaire) : nord-est, entrée par des décombres
rect(41, 2, 50, 12, '#'); rect(42, 3, 49, 11, '.'); g[7][41] = 'D'; g[8][41] = 'D'; g[7][46] = 'R'
g[55][25] = 'S'
for (x, y) in [(7, 21), (44, 21), (20, 35), (30, 35), (25, 9), (22, 24), (32, 45)]: g[y][x] = 'e'   # sept élites : niveau court
for (x, y) in [(3, 3), (47, 30), (3, 37), (47, 56)]: g[y][x] = 'c'
for x in range(W): g[0][x] = '#'; g[H - 1][x] = '#'
for y in range(H): g[y][0] = '#'; g[y][W - 1] = '#'
rows_out = [''.join(r) for r in g]
blocked = set('#TEW')
sx, sy = 25, 55; seen = {(sx, sy)}; q = deque([(sx, sy)])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and rows_out[ny][nx] not in blocked: seen.add((nx, ny)); q.append((nx, ny))
bad = [(x, y, rows_out[y][x]) for y in range(H) for x in range(W) if rows_out[y][x] in 'ecRS' and (x, y) not in seen]
print('injoignables :', bad, file=sys.stderr)
open('capitale.txt', 'w').write('\n'.join(rows_out) + '\n')
print('\n'.join(rows_out))
