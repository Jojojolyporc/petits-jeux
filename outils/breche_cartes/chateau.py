# Carte du niveau 14 « Le château » (46 × 84) : îlots de pierre dans les nuages (w = vide), reliés par des ponts étroits.
# On traverse du sud (S) au nord (Z : porte de la salle du trône). Deux objets (R : Plume d'ange, Miroir d'épines) sur des îlots
# à l'écart ; une salle secrète derrière un mur fissuré (X) mène à La Brèche céleste (F). Coffres ordinaires nombreux.
import sys, random, json
from collections import deque
W, H = 46, 84; random.seed(14)
g = [['w'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
isl = {
  'depart': (17, 70, 29, 81), 'o1': (3, 58, 14, 68), 'e1': (31, 56, 43, 66), 'c1': (16, 50, 29, 60),
  'o2': (2, 38, 13, 48), 'e2': (32, 36, 44, 46), 'c2': (15, 28, 30, 40), 'n1': (4, 16, 15, 25),
  'n2': (30, 15, 42, 25), 'trone': (14, 2, 31, 12), 'plume': (36, 72, 43, 79), 'miroir': (1, 4, 8, 11),
}
for (x0, y0, x1, y1) in isl.values(): rect(x0, y0, x1, y1, '.')
def bridge(a, b, w=2):
    (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = isl[a], isl[b]
    ax, ay = (ax0 + ax1) // 2, (ay0 + ay1) // 2; bx, by = (bx0 + bx1) // 2, (by0 + by1) // 2
    x, y = ax, ay
    while y != by:
        for k in range(w): 
            if g[y][x + k] == 'w': g[y][x + k] = ','
        y += 1 if by > y else -1
    while x != bx:
        for k in range(w):
            if g[y + k][x] == 'w': g[y + k][x] = ','
        x += 1 if bx > x else -1
for a, b in [('depart', 'c1'), ('depart', 'o1'), ('depart', 'e1'), ('c1', 'c2'), ('o1', 'o2'), ('e1', 'e2'), ('o2', 'c2'), ('e2', 'c2'),
             ('c2', 'n1'), ('c2', 'n2'), ('n1', 'trone'), ('n2', 'trone'), ('e1', 'plume'), ('n1', 'miroir')]: bridge(a, b)
# murets et piliers sur les îlots (pas sur les ponts)
for name, (x0, y0, x1, y1) in isl.items():
    for _ in range((x1 - x0) * (y1 - y0) // 30):
        x, y = random.randint(x0 + 1, x1 - 1), random.randint(y0 + 1, y1 - 1)
        if g[y][x] == '.': g[y][x] = '#'
# objets : îlots à l'écart, entrée fermée par des décombres
def gate(name):
    x0, y0, x1, y1 = isl[name]
    for y in range(y0 - 1, y1 + 2):
        for x in range(x0 - 1, x1 + 2):
            if 0 <= x < W and 0 <= y < H and g[y][x] == ',':
                inside = x0 <= x <= x1 and y0 <= y <= y1
                if not inside: g[y][x] = 'D'
gate('plume'); gate('miroir')
x0, y0, x1, y1 = isl['plume']; g[(y0 + y1) // 2][(x0 + x1) // 2] = 'R'
x0, y0, x1, y1 = isl['miroir']; g[(y0 + y1) // 2][(x0 + x1) // 2] = 'R'
# salle secrète : à l'ouest de l'îlot e2... non : petite salle à l'est de l'îlot c1, derrière un mur fissuré
rect(31, 49, 37, 54, '#'); rect(32, 50, 36, 53, '.'); g[51][31] = 'X'; g[52][31] = 'X'; g[51][34] = 'F'
for y in (51, 52):
    x = 30
    while g[y][x] in 'w#': g[y][x] = '.'; x -= 1
g[78][23] = 'S'; g[3][22] = 'Z'
for name in ['o2', 'e2', 'n1', 'n2']:                 # quatre sceaux célestes (P) scellent la porte du trône
    x0, y0, x1, y1 = isl[name]; g[(y0 + y1) // 2][(x0 + x1) // 2] = 'P'
for name in ['o1', 'e1', 'c1', 'o2', 'e2', 'c2', 'n1', 'n2']:
    x0, y0, x1, y1 = isl[name]
    for _ in range(2):
        x, y = random.randint(x0 + 1, x1 - 1), random.randint(y0 + 1, y1 - 1)
        if g[y][x] == '.': g[y][x] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#w')
S0 = (23, 78); vis = {S0}; q = deque([S0])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in vis and rows[n[1]][n[0]] not in blocked: vis.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'ZcRSFP' and (x, y) not in vis]
print('injoignables :', bad, file=sys.stderr)
open('chateau.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
