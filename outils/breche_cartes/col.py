# Carte du niveau 4 « Le col » (26 × 60) : couloir enneigé qui serpente vers le nord, goulets, rochers et sapins.
import sys, math, random
from collections import deque
W, H = 26, 60; random.seed(4)
g = [['#'] * W for _ in range(H)]
for y in range(1, H - 1):
    c = 13 + 6 * math.sin(y / 7.0)                  # le couloir serpente
    w = 7 + 3 * math.sin(y / 4.3 + 1)               # largeur 4 à 10 de part et d'autre
    if y in (14, 15, 30, 31, 44, 45): w = 2.6        # goulets
    x0, x1 = max(1, int(c - w)), min(W - 2, int(c + w))
    for x in range(x0, x1 + 1): g[y][x] = '.'
    for x in range(max(1, int(c - 1)), min(W - 2, int(c + 1)) + 1): g[y][x] = ','   # piste tassée au milieu
# rochers et sapins au bord du couloir
for y in range(2, H - 2):
    for x in range(1, W - 1):
        if g[y][x] == '.' and random.random() < 0.06 and abs(y - 54) > 4 and y > 6: g[y][x] = random.choice('T#')
# niche latérale fermée par des décombres (coffre à objet) vers le milieu
y0 = 37
row = [x for x in range(W) if g[y0][x] in '.,']
side = 'R' if row and row[-1] < W - 7 else 'L'
if side == 'R':
    xe = row[-1]
    for x in range(xe + 1, min(W - 1, xe + 6)): g[y0][x] = '.'; g[y0 - 1][x] = '.'
    g[y0][xe + 1] = 'D'; g[y0 - 1][xe + 1] = '#'; g[y0][min(W - 2, xe + 5)] = 'R'
else:
    xs = row[0]
    for x in range(max(1, xs - 5), xs): g[y0][x] = '.'; g[y0 - 1][x] = '.'
    g[y0][xs - 1] = 'D'; g[y0 - 1][xs - 1] = '#'; g[y0][max(1, xs - 5)] = 'R'
# marqueurs : départ en bas, mage en haut, coffres
def mid(y): r = [x for x in range(W) if g[y][x] in '.,']; return r[len(r) // 2]
g[53][mid(53)] = 'S'; g[3][mid(3)] = 'M'
for y in (46, 26, 18):
    r = [x for x in range(W) if g[y][x] == '.']
    if r: g[y][r[0]] = 'c'
rows = [''.join(r) for r in g]
blocked = set('#TW')
S = [(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'S'][0]
seen = {S}; q = deque([S])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and rows[n[1]][n[0]] not in blocked: seen.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'McRS' and (x, y) not in seen]
print('injoignables :', bad, file=sys.stderr)
open('col.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
