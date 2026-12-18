# Carte du niveau 6 « La cathédrale » (30 × 58) : nef en couloir, piliers, bancs (cassables), démon colossal en haut.
import sys
from collections import deque
W, H = 30, 58
g = [['.'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: g[y][x] = ch
for x in range(W): g[H - 1][x] = '#'
for y in range(H): g[y][0] = g[y][W - 1] = '#'
rect(0, 0, W - 1, 4, '#')                     # le corps du démon colossal bouche le haut de la nef
rect(14, 5, 15, H - 2, ',')                   # allée centrale (tapis)
for y in range(14, 52, 7):                     # piliers
    rect(5, y, 6, y + 1, '#'); rect(23, y, 24, y + 1, '#')
for y in range(24, 50, 3):                     # bancs, de part et d'autre de l'allée (cassables)
    if y % 7 in (0, 1): continue
    rect(8, y, 12, y, 'D'); rect(17, y, 21, y, 'D')
# chapelles latérales (coffres ordinaires)
rect(1, 30, 2, 36, '#'); rect(27, 30, 28, 36, '#'); g[33][1] = 'c'; g[33][28] = 'c'; rect(1, 32, 2, 34, '.'); rect(27, 32, 28, 34, '.')
g[33][1] = 'c'; g[33][28] = 'c'
# marqueurs : départ, portails entre les bancs, membres du colosse
g[54][14] = 'S'
for (x, y) in [(10, 38), (19, 28)]: g[y][x] = 'P'
g[8][7] = 'a'; g[8][22] = 'a'; g[6][15] = 'h'; g[11][15] = 'o'
rows = [''.join(r) for r in g]
blocked = set('#TW')
S = (14, 54); seen = {S}; q = deque([S])
while q:
    x, y = q.popleft()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + dx, y + dy)
        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and rows[n[1]][n[0]] not in blocked: seen.add(n); q.append(n)
bad = [(x, y, rows[y][x]) for y in range(H) for x in range(W) if rows[y][x] in 'PcSaho' and (x, y) not in seen]
print('injoignables :', bad, file=sys.stderr)
open('cathedrale.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
