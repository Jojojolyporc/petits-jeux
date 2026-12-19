# Carte du niveau 15 « Salle du trône » (40 × 44) : grande salle rectangulaire à colonnes ; l'Ange Suprême, colossal, occupe le haut
# (ailes a, tête h, cœur o) ; tapis central ; départ en bas.
W, H = 40, 44
g = [['#'] * W for _ in range(H)]
for y in range(5, H - 1):
    for x in range(1, W - 1): g[y][x] = '.'
for y in range(16, H - 4, 7):                    # deux rangées de colonnes
    for x in (6, 32):
        for dy in (0, 1):
            for dx in (0, 1): g[y + dy][x + dx] = '#'
for y in range(12, H - 1):
    for x in (18, 19, 20, 21):
        if g[y][x] == '.': g[y][x] = ','
g[6][19] = 'h'; g[8][7] = 'a'; g[8][32] = 'a'; g[11][19] = 'o'
g[H - 4][19] = 'S'
for (x, y) in [(3, 40), (36, 40)]: g[y][x] = 'c'
rows = [''.join(r) for r in g]
open('trone.txt', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
