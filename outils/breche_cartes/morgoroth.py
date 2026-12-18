# Carte du niveau 5 « Champs du Morgoroth » (56 × 56) : champs en îlots séparés par des rivières, reliés par des gués.
import sys, random
from collections import deque
W = H = 56; random.seed(5)
g = [['.'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
# rivières : deux verticales et deux horizontales, un peu sinueuses
for y in range(H):
    for xc in (18, 37):
        o = int(2 * __import__('math').sin(y / 5 + xc))
        rect(xc + o, y, xc + o + 2, y, 'w')
for x in range(W):
    for yc in (18, 37):
        o = int(2 * __import__('math').sin(x / 6 + yc))
        rect(x, yc + o, x, yc + o + 2, 'w')
# gués (3 cases) : chaque îlot relié à ses voisins
def ford_v(x, y):   # traverse une rivière horizontale à la colonne x
    for yy in range(y - 4, y + 5):
        for xx in range(x, x + 3):
            if g[yy][xx] == 'w': g[yy][xx] = ','
def ford_h(x, y):
    for xx in range(x - 4, x + 5):
        for yy in range(y, y + 3):
            if g[yy][xx] == 'w': g[yy][xx] = ','
for cx in (8, 27, 46):
    ford_v(cx, 19); ford_v(cx, 38)
for cy in (8, 27, 46):
    ford_h(19, cy); ford_h(38, cy)
# bosquets, rochers, ruines
for k in range(60):
    x, y = random.randrange(2, W - 2), random.randrange(2, H - 2)
    if g[y][x] == '.' and not (20 < x < 36 and y > 40): g[y][x] = random.choice('TTT#')
for (x0, y0, x1, y1) in [(5, 5, 7, 6), (44, 28, 46, 29), (26, 3, 28, 4), (8, 30, 9, 32)]: rect(x0, y0, x1, y1, '#')
# bord de carte
for x in range(W): g[0][x] = g[H - 1][x] = '#'
for y in range(H): g[y][0] = g[y][W - 1] = '#'
# enclos complémentaire (coin nord-est) : haies d'arbres, entrée par des décombres
rect(47, 2, 54, 9, 'T'); rect(48, 3, 53, 8, '.'); g[9][50] = 'D'; g[5][51] = 'R'
# marqueurs : départ au sud (îlot central bas), portails sur six îlots, groupes de démons
g[50][27] = 'S'
for (x, y) in [(8, 9), (27, 8), (9, 28), (46, 27), (8, 47), (46, 47)]: g[y][x] = 'P'
for (x, y) in [(12, 12), (30, 12), (44, 12), (12, 27), (27, 27), (42, 24), (12, 44), (44, 44)]: g[y][x] = 'g'
for (x, y) in [(3, 15), (33, 31), (52, 50), (22, 3)]: g[y][x] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#TWw')
S = (27, 50); seen = {S}; q = deque([S])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and rows[n[1]][n[0]] not in blocked: seen.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'PgcRS' and (x, y) not in seen]
print('injoignables :', bad, file=sys.stderr)
open('morgoroth.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
