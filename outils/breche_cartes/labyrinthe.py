# Carte du niveau 7 « Labyrinthe démoniaque » : labyrinthe à cellules (couloirs de 3 cases, murs de 1),
# quelques boucles (plusieurs chemins), mares de lave aux carrefours.
# Trois culs-de-sac finissent sur un mur fissuré (X) : la sortie cachée (Z), la salle de l'objet (R), un coffre (c).
# Sortie : imprime la carte, et sur stderr les rectangles des salles cachées (bornes exclusives, format de inSecret).
import sys, random
from collections import deque
CW, CH, P = 13, 19, 4                 # cellules ; pas de 4 cases (3 de couloir + 1 de mur)
W, H = CW * P + 1, CH * P + 1         # 53 × 77 cases
random.seed(7)
g = [['#'] * W for _ in range(H)]
def carve_cell(cx, cy, ch='.'):
    for y in range(cy * P + 1, cy * P + P):
        for x in range(cx * P + 1, cx * P + P): g[y][x] = ch
def carve_link(a, b, ch='.'):
    (ax, ay), (bx, by) = a, b
    if ax != bx:  # ouverture verticale entre deux cellules côte à côte
        x = max(ax, bx) * P
        for y in range(ay * P + 1, ay * P + P): g[y][x] = ch
    else:
        y = max(ay, by) * P
        for x in range(ax * P + 1, ax * P + P): g[y][x] = ch
start = (CW // 2, CH - 1)
links = {(x, y): set() for x in range(CW) for y in range(CH)}
seen = {start}; st = [start]
while st:
    c = st[-1]; x, y = c
    nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < CW and 0 <= y + dy < CH and (x + dx, y + dy) not in seen]
    if not nb: st.pop(); continue
    n = random.choice(nb); links[c].add(n); links[n].add(c); seen.add(n); st.append(n)
# boucles : on ouvre quelques murs en plus (jamais autour des futures salles cachées)
extra = 0
while extra < 22:
    x, y = random.randrange(CW), random.randrange(CH); dx, dy = random.choice(((1, 0), (0, 1)))
    n = (x + dx, y + dy)
    if n[0] >= CW or n[1] >= CH or n in links[(x, y)]: continue
    links[(x, y)].add(n); links[n].add((x, y)); extra += 1
def dead_ends(): return [c for c in links if len(links[c]) == 1 and c != start]
# distances depuis le départ (en cellules)
def bfs(src):
    d = {src: 0}; q = deque([src])
    while q:
        c = q.popleft()
        for n in links[c]:
            if n not in d: d[n] = d[c] + 1; q.append(n)
    return d
D = bfs(start)
de = sorted(dead_ends(), key=lambda c: -D[c])
# sortie : le cul-de-sac le plus lointain dans le tiers haut ; objet et coffre : deux autres culs-de-sac éloignés l'un de l'autre
exitC = next(c for c in de if c[1] <= CH // 5)
far = lambda c, L: all(abs(c[0] - o[0]) + abs(c[1] - o[1]) > 5 for o in L)
hidden = [exitC]
for c in de:                                       # leurres : 4 autres culs-de-sac à mur fissuré, bien répartis
    if len(hidden) == 5: break
    if c not in hidden and far(c, hidden): hidden.append(c)
itemC, decoys = hidden[1], hidden[2:]
for c in links:
    carve_cell(*c)
for c in links:
    for n in links[c]:
        if c < n: carve_link(c, n)
# chaque salle cachée : son unique passage devient un mur fissuré
for c in hidden:
    n = next(iter(links[c])); carve_link(c, n, 'X')
def center(c): return (c[0] * P + 2, c[1] * P + 2)
x, y = center(exitC); g[y][x] = 'Z'
x, y = center(itemC); g[y][x] = 'R'
for c in decoys: x, y = center(c); g[y][x] = 'c'
x, y = center(start); g[y][x] = 'S'
# coffres ordinaires dans d'autres culs-de-sac ; lave aux carrefours (cellules à 3 ou 4 passages), loin du départ
for c in [c for c in de if c not in hidden][:6]:
    x, y = center(c); g[y][x] = 'c'
for c in [c for c in links if len(links[c]) >= 3 and D[c] > 3 and c not in hidden]:
    if random.random() < 0.45:
        x, y = center(c); g[y][x] = '~'
        if random.random() < 0.5: g[y][x + 1] = '~'
rows = [''.join(r) for r in g]
# vérifications : tout ce qui compte est joignable en cassant les murs fissurés
blocked = set('#')
S0 = [(x, y) for y in range(H) for x in range(W) if rows[y][x] == 'S'][0]
vis = {S0}; q = deque([S0])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in vis and rows[n[1]][n[0]] not in blocked: vis.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'ZRcS' and (x, y) not in vis]
print('injoignables :', bad, file=sys.stderr)
import json
def wall_and_front(c):
    n = next(iter(links[c])); x0, y0 = center(c); x1, y1 = center(n)
    return [(x0 + x1) // 2, (y0 + y1) // 2], [(x0 + x1) // 2 + (x1 - x0) // 4, (y0 + y1) // 2 + (y1 - y0) // 4], n
info = {'hidden': [[c[0] * P, c[1] * P, c[0] * P + P, c[1] * P + P] for c in hidden], 'triggers': []}
info['exitWall'], info['exitFront'], _ = wall_and_front(exitC)
for c, kind, n in zip(hidden, ['brute', 'chargeur', 'cuirasse', 'boutefeu', 'scindeur'], [4, 4, 2, 5, 5]):
    _, _, nb = wall_and_front(c); info['triggers'].append({'rect': [nb[0] * P + 1, nb[1] * P + 1, nb[0] * P + 3, nb[1] * P + 3], 'kind': kind, 'n': n})
for c in hidden: print('salle cachée', c, 'distance', D[c], file=sys.stderr)
json.dump(info, open('labyrinthe.json', 'w'))
print(json.dumps(info), file=sys.stderr)
print('chemin départ → sortie (cases, approx.) :', D[exitC] * P, file=sys.stderr)
open('labyrinthe.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
