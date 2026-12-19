# Remplace la carte d'un niveau de campagne dans index.html. Usage : appliquer_carte.py index.html <id du niveau, ex. c8> carte.txt
import sys
p, lid, txt = sys.argv[1:4]; s = open(p).read()
rows = [l.rstrip('\n') for l in open(txt) if l.strip()]
i0 = s.index("{ id: '%s'," % lid); a = s.index("map: [\n", i0) + len("map: [\n"); b = s.index("\n        ] },", a)
s = s[:a] + ',\n'.join("          '" + l + "'" for l in rows) + s[b:]
open(p, 'w').write(s); print('ok', len(rows), 'lignes')
