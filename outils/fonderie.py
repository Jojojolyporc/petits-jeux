# Carte du niveau 3 « La Fonderie » (48 × 60) : îlots en enfilade sur une mer de métal en fusion, reliés par des passerelles.
import sys
from collections import deque
W, H = 48, 60
g = [['~'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
def island(x0, y0, x1, y1):
    rect(x0, y0, x1, y1, '.'); rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, ',')
island(3, 50, 15, 58)     # 1 départ
island(22, 48, 44, 58)    # 2 halle sud
island(28, 31, 45, 40)    # 3 îlot est
island(3, 30, 17, 40)     # 4 îlot ouest (chambre secrète)
island(3, 13, 20, 21)     # 5 îlot nord-ouest
island(26, 2, 45, 21)     # 6 îlot du maître des forges
island(21, 39, 26, 45)    # îlot complémentaire (coffre à objet)
# passerelles
rect(16, 53, 21, 54, ',')   # 1 → 2
rect(38, 41, 39, 47, ',')   # 2 → 3
rect(18, 35, 27, 36, ',')   # 3 → 4
rect(8, 22, 9, 29, ',')     # 4 → 5
rect(21, 16, 25, 17, ',')   # 5 → 6
rect(24, 46, 24, 47, ',')   # 2 → complémentaire (étroite)
# fourneaux et machines
for r in [(26, 51, 28, 53), (34, 54, 36, 56), (40, 50, 41, 52), (32, 34, 34, 36), (41, 33, 42, 35), (12, 32, 14, 34), (6, 37, 8, 38),
          (6, 15, 8, 17), (15, 18, 16, 19), (30, 6, 32, 8), (40, 6, 42, 8), (30, 15, 32, 17), (40, 15, 42, 17), (6, 53, 7, 55)]:
    rect(*r, '#')
# flaques de métal sur les îlots
for r in [(30, 56, 31, 57), (36, 38, 37, 39), (14, 38, 15, 39), (12, 14, 13, 15), (35, 11, 36, 12)]:
    rect(*r, '~')
# chambre secrète (îlot ouest) : mur fissuré au sud, la faille au fond
rect(3, 30, 7, 34, '#'); rect(4, 31, 6, 33, '.'); g[31][5] = 'F'; g[34][5] = 'X'
# îlot complémentaire : murs, entrée par des décombres
rect(21, 39, 26, 39, '#'); rect(21, 39, 21, 45, '#'); rect(26, 39, 26, 45, '#'); rect(21, 45, 26, 45, '#'); g[45][24] = 'D'; g[41][23] = 'R'
# marqueurs
g[54][8] = 'S'; g[8][36] = 'B'
for (x, y) in [(43, 57), (44, 39), (4, 39), (4, 20), (19, 14)]: g[y][x] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#')
sx, sy = 8, 54; seen = {(sx, sy)}; q = deque([(sx, sy)]); dist = {(sx, sy): 0}
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and rows[ny][nx] not in blocked and rows[ny][nx] != '~':
            seen.add((nx, ny)); dist[(nx, ny)] = dist[(x, y)] + 1; q.append((nx, ny))
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'BcRSF' and (x, y) not in seen]
print('injoignables :', bad, '— chemin départ → boss :', dist.get((36, 8)), 'cases', file=sys.stderr)
open('/tmp/lvl/fonderie.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
