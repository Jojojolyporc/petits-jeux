# Carte du niveau 8 « L'église noire » : église en labyrinthe. Nef centrale (allée de 3 cases du porche à l'autel),
# couloirs à cellules de part et d'autre, six chapelles (salles de 2 × 2 cellules) avec un prêtre démoniaque chacune (L),
# une sacristie fermée par des décombres (R : Chapelet noir), quelques coffres.
import sys, random
from collections import deque
CW, CH, P = 13, 17, 4
W, H = CW * P + 1, CH * P + 1          # 53 × 69 cases
random.seed(8)
g = [['#'] * W for _ in range(H)]
def carve_cell(cx, cy):
    for y in range(cy * P + 1, cy * P + P):
        for x in range(cx * P + 1, cx * P + P): g[y][x] = '.'
def carve_link(a, b, ch='.'):
    (ax, ay), (bx, by) = a, b
    if ax != bx:
        x = max(ax, bx) * P
        for y in range(ay * P + 1, ay * P + P): g[y][x] = ch
    else:
        y = max(ay, by) * P
        for x in range(ax * P + 1, ax * P + P): g[y][x] = ch
NAVE = CW // 2
# chapelles : 2 × 2 cellules, trois de chaque côté de la nef
chapels = [(1, 2), (1, 7), (1, 12), (CW - 3, 2), (CW - 3, 7), (CW - 3, 12)]
chap_cells = {(x + i, y + j): k for k, (x, y) in enumerate(chapels) for i in (0, 1) for j in (0, 1)}
sacristy = (NAVE - 2, 0)               # sacristie : une cellule au fond, à gauche de l'autel
start = (NAVE, CH - 1)
links = {(x, y): set() for x in range(CW) for y in range(CH)}
def link(a, b): links[a].add(b); links[b].add(a)
# nef : toutes les cellules de la colonne centrale reliées
for y in range(CH - 1): link((NAVE, y), (NAVE, y + 1))
# labyrinthe parfait sur le reste (les chapelles comptent comme une seule « cellule » reliée par une seule porte)
seen = {(NAVE, y) for y in range(CH)}
st = [(NAVE, y) for y in range(CH)]; random.shuffle(st)
while st:
    c = st[-1]; x, y = c
    nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < CW and 0 <= y + dy < CH and (x + dx, y + dy) not in seen
          and (x + dx, y + dy) not in chap_cells and (x + dx, y + dy) != sacristy]
    if not nb: st.pop(); continue
    n = random.choice(nb); link(c, n); seen.add(n); st.append(n)
# boucles
extra = 0
while extra < 26:
    x, y = random.randrange(CW), random.randrange(CH); dx, dy = random.choice(((1, 0), (0, 1))); n = (x + dx, y + dy)
    if n[0] >= CW or n[1] >= CH or n in links[(x, y)] or (x, y) in chap_cells or n in chap_cells or sacristy in ((x, y), n): continue
    link((x, y), n); extra += 1
for c in links:
    if c in chap_cells or c == sacristy: continue
    carve_cell(*c)
for c in links:
    for n in links[c]:
        if c < n and c not in chap_cells and n not in chap_cells: carve_link(c, n)
# chapelles : salle pleine de 7 × 7 cases, une porte (de 3 cases) côté nef, une seconde côté extérieur
for k, (x0, y0) in enumerate(chapels):
    for y in range(y0 * P + 1, (y0 + 2) * P):
        for x in range(x0 * P + 1, (x0 + 2) * P): g[y][x] = '.'
    toward = 1 if x0 < NAVE else -1
    door = (x0 + (2 if toward == 1 else -1), y0 + random.choice((0, 1)))
    inside = (x0 + (1 if toward == 1 else 0), door[1])
    carve_cell(*door) if door not in chap_cells else None
    carve_link(inside, door)
    if door not in seen: link(door, (door[0] + toward, door[1])); carve_link(door, (door[0] + toward, door[1]))
    back = (x0 + (-1 if toward == 1 else 2), y0 + 1 - (door[1] - y0))
    if 0 <= back[0] < CW: carve_link((x0 + (0 if toward == 1 else 1), back[1]), back)
    g[y0 * P + 4][x0 * P + 4] = 'L'
    for (bx, by) in ((x0 * P + 2, y0 * P + 2), (x0 * P + 6, y0 * P + 2), (x0 * P + 2, y0 * P + 6), (x0 * P + 6, y0 * P + 6)): g[by][bx] = '#'   # piliers
# sacristie : fermée par des décombres côté nef
carve_cell(*sacristy)
carve_link(sacristy, (sacristy[0] + 1, sacristy[1]), 'D')
if (sacristy[0] + 1, sacristy[1]) not in links[(NAVE, 0)]: link((sacristy[0] + 1, sacristy[1]), (NAVE, 0)); carve_link((sacristy[0] + 1, sacristy[1]), (NAVE, 0))
x, y = sacristy[0] * P + 2, sacristy[1] * P + 2; g[y][x] = 'R'
# autel au fond de la nef ; départ au porche
for x in range(NAVE * P + 1, NAVE * P + 4): g[1][x] = '#'   # autel
x, y = NAVE * P + 2, start[1] * P + 2; g[y][x] = 'S'
for y in range(start[1] * P - 20, H - 1):                       # tapis de la nef
    for x in range(NAVE * P + 1, NAVE * P + 4):
        if g[y][x] == '.': g[y][x] = ','
# coffres ordinaires dans des culs-de-sac
de = [c for c in links if len(links[c]) == 1 and c not in chap_cells and c != sacristy and c != start]
random.shuffle(de)
for c in de[:5]: g[c[1] * P + 2][c[0] * P + 2] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#TW')
S0 = [(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'S'][0]
vis = {S0}; q = deque([S0])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in vis and rows[n[1]][n[0]] not in blocked: vis.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'LRcS' and (x, y) not in vis]
print('injoignables :', bad, file=sys.stderr)
open('eglise_noire.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
