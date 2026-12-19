# Remplace la carte, les salles cachées et les embuscades du niveau 7 par celles de outils/breche_cartes/labyrinthe.py (lancé depuis un dossier de travail ; usage : appliquer_labyrinthe.py index.html labyrinthe.txt labyrinthe.json)
import sys, json, re
p, txt, js = sys.argv[1:4]; s = open(p).read()
info = json.load(open(js)); maze = [l.rstrip('\n') for l in open(txt) if l.strip()]
i0 = s.index("{ id: 'c7',"); i1 = s.index("name: 'Labyrinthe démoniaque'", i0)
blk = s[i0:i1]
blk, n0 = re.subn(r"hidden: \[.*?\]\], exitWall: \[\d+,\s*\d+\], exitFront: \[\d+,\s*\d+\],",
    "hidden: " + json.dumps(info['hidden']) + f", exitWall: {json.dumps(info['exitWall'])}, exitFront: {json.dumps(info['exitFront'])},", blk, count=1, flags=re.S); assert n0 == 1
trig = ', '.join("{ rect: %s, kind: '%s', n: %d }" % (json.dumps(t['rect']), t['kind'], t['n']) for t in info['triggers'])
blk, n = re.subn(r"triggers: \[.*?\],(\s*)items:", "triggers: [" + trig + r"],\1items:", blk, count=1, flags=re.S); assert n == 1
a = blk.index("map: [\n") + len("map: [\n"); b = blk.index("\n        ] },", a)
blk = blk[:a] + ',\n'.join("          '" + l + "'" for l in maze) + blk[b:]
s = s[:i0] + blk + s[i1:]
open(p, 'w').write(s); print('ok', len(maze), 'lignes')
