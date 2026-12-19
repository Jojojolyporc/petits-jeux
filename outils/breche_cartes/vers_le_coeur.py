# Carte du niveau 11 « Vers le cœur de la Terre » (30 × 300) : longue galerie qui descend (on la remonte vers le nord sur l'écran),
# rivières de lave à franchir par des ponts étroits, goulets, rochers ; deux niches fermées par des décombres (deux objets) ;
# le cœur (Z) tout en haut.
import sys, math, random
from collections import deque
W, H = 30, 300; random.seed(11)
g = [['#'] * W for _ in range(H)]
for y in range(1, H - 1):
    c = 15 + 7 * math.sin(y / 9.0) + 2 * math.sin(y / 3.1)
    w = 6 + 3 * math.sin(y / 5.3 + 2)
    if y % 22 in (10, 11): w = 2.2                        # goulets
    x0, x1 = max(1, int(c - w)), min(W - 2, int(c + w))
    for x in range(x0, x1 + 1): g[y][x] = '.'
# rivières de lave en travers, avec un pont de 2 cases
for yr in range(22, H - 20, 24):
    both = [x for x in range(W - 2) if all(g[y][x + k] == '.' for k in (0, 1, 2) for y in (yr - 1, yr, yr + 1, yr + 2))]   # pont raccordé en haut et en bas
    bx = both[len(both) // 3] if (yr // 24) % 2 else both[2 * len(both) // 3]
    for y in (yr, yr + 1):
        row = [x for x in range(W) if g[y][x] == '.']
        for x in row:
            g[y][x] = ',' if bx <= x <= bx + 2 else '~'
# éboulis et mares de lave éparses
for y in range(4, H - 6):
    for x in range(1, W - 1):
        if g[y][x] == '.' and random.random() < 0.045 and (y - 22) % 24 not in range(-3, 6) and (y - 22) % 24 < 21: g[y][x] = random.choice('#~#')   # rien près des ponts
# deux niches latérales fermées par des décombres
def niche(y0, item):
    row = [x for x in range(W) if g[y0][x] in '.,']
    if row[-1] < W - 8:
        xe = row[-1]
        for x in range(xe + 1, xe + 7):
            for y in (y0 - 1, y0, y0 + 1): g[y][x] = '.'
        for y in (y0 - 1, y0, y0 + 1): g[y][xe + 1] = 'D'
        g[y0][xe + 5] = item
    else:
        xs = row[0]
        for x in range(xs - 6, xs):
            for y in (y0 - 1, y0, y0 + 1): g[y][x] = '.'
        for y in (y0 - 1, y0, y0 + 1): g[y][xs - 1] = 'D'
        g[y0][xs - 5] = item
niche(95, "R"); niche(205, "R")
def mid(y): r = [x for x in range(W) if g[y][x] in '.,']; return r[len(r) // 2]
for y in range(10, H - 20, 22):                       # un groupe de démons posté dans chaque goulet
    if y + 1 < H - 12: g[y + 1][mid(y + 1)] = 'g'
g[H - 4][mid(H - 4)] = 'S'; g[3][mid(3)] = 'Z'
for y in range(H - 20, 10, -40):
    r = [x for x in range(W) if g[y][x] == '.']
    if r: g[y][r[0]] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#TW~')
S = [(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'S'][0]
seen = {S}; q = deque([S])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and rows[n[1]][n[0]] not in blocked: seen.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'ZcRS' and (x, y) not in seen]
print('injoignables (sans marcher sur la lave) :', bad, file=sys.stderr)
open('vers_le_coeur.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
