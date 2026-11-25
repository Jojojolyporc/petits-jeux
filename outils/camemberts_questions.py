#!/usr/bin/env python3
"""Camemberts : vérifie les questions (camemberts/questions/*.jsonl) et les injecte dans camemberts/index.html.

Une ligne = une question : [niveau 1-3, origine f/c/m, question, réponse, réponse en chinois, pinyin, faux, faux, faux].
Usage : python3 outils/camemberts_questions.py   (depuis la racine du dépôt)
"""
import json, glob, re, sys, collections, os
racine = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
jeu = os.path.join(racine, 'camemberts')
themes, erreurs = [], []
for f in sorted(glob.glob(os.path.join(jeu, 'questions', '*.jsonl'))):
    lignes = [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()]
    for r in lignes:
        if len(r) != 9 or r[0] not in (1, 2, 3) or r[1] not in ('f', 'c', 'm'):
            erreurs.append(f'{f}: format {r[:3]}')
        elif len({r[3], r[6], r[7], r[8]}) != 4:
            erreurs.append(f'{f}: propositions en double : {r[2]}')
        elif not r[4] or not r[5] or re.search(r'[A-Za-z]', r[4]):
            erreurs.append(f'{f}: chinois manquant ou en lettres latines : {r[2]}')
    c = collections.Counter(r[1] for r in lignes)
    print(f"{os.path.basename(f)} : {len(lignes)} questions, France {c['f']}, Chine {c['c']}, monde {c['m']}, "
          f"niveaux {dict(sorted(collections.Counter(r[0] for r in lignes).items()))}")
    themes.append(lignes)
if len(themes) != 6:
    erreurs.append(f'{len(themes)} thèmes au lieu de 6')
if erreurs:
    print('\n'.join(erreurs)); sys.exit(1)
html_path = os.path.join(jeu, 'index.html')
html = open(html_path, encoding='utf-8').read()
debut, fin = '/*Q-DEBUT*/', '/*Q-FIN*/'
i, j = html.index(debut) + len(debut), html.index(fin)
data = 'const Q=[\n' + ',\n'.join('[' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in t) + ']' for t in themes) + '];'
open(html_path, 'w', encoding='utf-8').write(html[:i] + data + html[j:])
print('index.html mis à jour :', sum(map(len, themes)), 'questions')
