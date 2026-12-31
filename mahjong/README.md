# Mah-jong du Sichuan
Version 1. Mah-jong sichuanais (血战到底 et 血流成河) contre trois adversaires, en paysage, hors ligne.

Règles : dans le jeu (bouton Règles) et dans DESIGN.md.

## Fabrication
Sources dans `outils/mahjong/` : `moteur.js` (règles), `ia.js` (adversaires), `page.src.html` (écran), `tuiles.py` (dessin des tuiles et de l'icône).
- `python3 outils/mahjong/assembler.py` refait `index.html` et `sw.js` ; avec un dossier de paquets npm @fontsource, refait aussi polices et icônes.
- `node outils/mahjong/tests.js` : règles. `node outils/mahjong/simuler.js` : mesures. `python3 outils/mahjong/ecran.py` : parcours tactile. `python3 outils/mahjong/rythme.py` : rythme.

## Crédits
- Tuiles, icône et sons : dessinés ou synthétisés en code. Caractères des tuiles tirés de Noto Serif SC.
- Noto Serif SC (Google, Adobe) et Alegreya Sans (Juan Pablo del Peral, Huerta Tipográfica) : licence SIL OFL 1.1.

## Versions
- 1 (31/12/2026) : première version.
