"""Assemble grand-fond/index.html à partir de page.src.html et moteur.js. Usage : python3 outils/grand_fond/assembler.py"""
from pathlib import Path
ici = Path(__file__).parent
page = (ici / 'page.src.html').read_text()
assert page.count('/*MOTEUR*/') == 1
(ici.parent.parent / 'grand-fond/index.html').write_text(page.replace('/*MOTEUR*/', (ici / 'moteur.js').read_text()))
