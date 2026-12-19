# Carte du niveau 13 « Prison angélique » : labyrinthe de 13 × 17 cellules (53 × 69 cases).
# Cellule du héros (S) en bas, fermée, avec un mur fissuré (X) ; armurerie (A : l'arme angélique) au milieu ;
# huit cages de prisonniers (K) dans des culs-de-sac ; Poings de pierre (R) derrière des décombres.
import sys, random, json
from collections import deque
CW, CH, P = 13, 17, 4
W, H = CW * P + 1, CH * P + 1
random.seed(13)
g = [['#'] * W for _ in range(H)]
def carve_cell(cx, cy, ch='.'):
    for y in range(cy * P + 1, cy * P + P):
        for x in range(cx * P + 1, cx * P + P): g[y][x] = ch
def carve_link(a, b, ch='.'):
    (ax, ay), (bx, by) = a, b
    if ax != bx:
        x = max(ax, bx) * P
        for y in range(ay * P + 1, ay * P + P): g[y][x] = ch
    else:
        y = max(ay, by) * P
        for x in range(ax * P + 1, ax * P + P): g[y][x] = ch
cell = (CW // 2, CH - 1)                         # la cellule du héros
links = {(x, y): set() for x in range(CW) for y in range(CH)}
start = (CW // 2, CH - 2)
seen = {start, cell}; st = [start]
while st:
    c = st[-1]; x, y = c
    nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < CW and 0 <= y + dy < CH and (x + dx, y + dy) not in seen]
    if not nb: st.pop(); continue
    n = random.choice(nb); links[c].add(n); links[n].add(c); seen.add(n); st.append(n)
extra = 0
while extra < 24:
    x, y = random.randrange(CW), random.randrange(CH); dx, dy = random.choice(((1, 0), (0, 1))); n = (x + dx, y + dy)
    if n[0] >= CW or n[1] >= CH or n in links[(x, y)] or cell in ((x, y), n): continue
    links[(x, y)].add(n); links[n].add((x, y)); extra += 1
def bfs(src):
    d = {src: 0}; q = deque([src])
    while q:
        c = q.popleft()
        for n in links[c]:
            if n not in d: d[n] = d[c] + 1; q.append(n)
    return d
D = bfs(start)
for c in links:
    if c != cell: carve_cell(*c)
for c in links:
    for n in links[c]:
        if c < n: carve_link(c, n)
carve_cell(*cell); carve_link(cell, start, 'X')
def center(c): return (c[0] * P + 2, c[1] * P + 2)
x, y = center(cell); g[y][x] = 'S'
de = sorted([c for c in links if len(links[c]) == 1 and c not in (cell, start)], key=lambda c: -D[c])
far = lambda c, L: all(abs(c[0] - o[0]) + abs(c[1] - o[1]) > 3 for o in L)
cages = []
for c in de:
    if len(cages) == 8: break
    if far(c, cages): cages.append(c)
for c in cages: x, y = center(c); g[y][x] = 'K'
# armurerie : la cellule à mi-distance la plus centrale
mid = max(D.values()) // 2
arm = min((c for c in links if c not in cages and c not in (cell, start) and abs(D[c] - mid) <= 2), key=lambda c: abs(c[0] - CW // 2) + abs(c[1] - CH // 2))
x, y = center(arm); g[y][x] = 'A'
# zone complémentaire : un cul-de-sac restant fermé par des décombres
rest = [c for c in de if c not in cages]
rc = rest[0]; n = next(iter(links[rc])); carve_link(rc, n, 'D'); x, y = center(rc); g[y][x] = 'R'
for c in rest[1:5]: x, y = center(c); g[y][x] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#')
S0 = [(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'S'][0]
vis = {S0}; q = deque([S0])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nn = (x + dx, y + dy)
        if 0 <= nn[0] < W and 0 <= nn[1] < H and nn not in vis and rows[nn[1]][nn[0]] not in blocked: vis.add(nn); q.append(nn)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'KARcS' and (x, y) not in vis]
print('injoignables :', bad, file=sys.stderr)
wall = [[cell[0] * P + 1 + k, cell[1] * P] for k in range(3)]
info = {'cellWall': wall, 'cellFront': [cell[0] * P + 2, cell[1] * P + 1], 'cell': [cell[0] * P + 1, cell[1] * P + 1, cell[0] * P + 3, cell[1] * P + 3]}
print(json.dumps(info), file=sys.stderr)
open('prison.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
