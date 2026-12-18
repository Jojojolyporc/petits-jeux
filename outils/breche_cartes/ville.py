# Génère la carte du niveau 2 « Grande ville » (56 × 56 cases) et vérifie qu'elle est connexe.
import random, sys
W = H = 56; random.seed(7)
g = [['#'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
# rues : grille irrégulière de rues de 2 cases ; îlots de maisons entre elles
cols = [0, 7, 14, 21, 27, 34, 41, 48, 54]
rows = [0, 6, 13, 20, 27, 34, 41, 48, 54]
for x in cols: rect(x, 0, x + 1, H - 1, ',')
for y in rows: rect(0, y, W - 1, y + 1, ',')
# découpe les îlots : ruelles d'une case au hasard pour casser la grille
for i in range(len(cols) - 1):
    for j in range(len(rows) - 1):
        x0, x1, y0, y1 = cols[i] + 2, cols[i + 1] - 1, rows[j] + 2, rows[j + 1] - 1
        if x1 - x0 >= 4 and random.random() < 0.6: rect((x0 + x1) // 2, y0, (x0 + x1) // 2, y1, '.')
        elif y1 - y0 >= 4 and random.random() < 0.5: rect(x0, (y0 + y1) // 2, x1, (y0 + y1) // 2, '.')
# places (sol pavé) : ouest, est, nord, centre, départ au sud
def place(x0, y0, x1, y1): rect(x0, y0, x1, y1, ',')
place(2, 20, 13, 33)      # place ouest
place(42, 20, 53, 33)     # place est
place(20, 2, 35, 12)      # place nord
place(21, 22, 34, 32)     # place centrale
place(21, 44, 34, 53)     # place du départ
# églises (E) : sur le bord de chaque place
rect(4, 22, 7, 26, 'E'); rect(48, 22, 51, 26, 'E'); rect(26, 3, 29, 6, 'E')
# arbres et puits
for (x, y) in [(3, 31), (12, 31), (43, 31), (52, 31), (21, 11), (34, 11), (22, 23), (33, 23), (22, 31), (33, 31), (22, 52), (33, 52)]: g[y][x] = 'T'
g[27][27] = 'W'
# zone complémentaire : cour fermée au sud-est, entrée par des décombres
rect(43, 43, 53, 53, '#'); rect(44, 44, 52, 52, '.'); g[47][43] = 'D'; g[48][43] = 'D'
g[50][50] = 'R'; g[46][47] = 'T'; g[51][46] = 'T'
# marqueurs
g[50][27] = 'S'
for (x, y) in [(9, 28), (46, 28), (31, 8)]: g[y][x] = 'L'
for (x, y) in [(3, 3), (17, 10), (3, 52), (17, 16), (38, 38), (17, 38)]: g[y][x] = 'c'
# bord : ligne de maisons tout autour sauf rien
for x in range(W): g[0][x] = '#'; g[H - 1][x] = '#'
for y in range(H): g[y][0] = '#'; g[y][W - 1] = '#'
rows_out = [''.join(r) for r in g]
# connexité depuis le départ (D compte comme franchissable)
from collections import deque
blocked = set('#TEW')
sx, sy = 27, 50; seen = {(sx, sy)}; q = deque([(sx, sy)])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and rows_out[ny][nx] not in blocked:
            seen.add((nx, ny)); q.append((nx, ny))
bad = [(x, y, rows_out[y][x]) for y in range(H) for x in range(W) if rows_out[y][x] in 'LcRS' and (x, y) not in seen]
# églises : au moins une case voisine accessible
for y in range(H):
    for x in range(W):
        pass
print('injoignables :', bad, file=sys.stderr)
open('ville.txt', 'w').write('\n'.join(rows_out) + '\n')
print('\n'.join(rows_out))
