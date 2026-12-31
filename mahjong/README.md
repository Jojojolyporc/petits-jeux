# Mah-jong du Sichuan
Version 2. Mah-jong sichuanais (血战到底 et 血流成河), en paysage, hors ligne : seul contre trois IA, à deux sur deux téléphones avec deux IA, ou en apprenant pas à pas.

Règles : dans le jeu (bouton Règles) et dans DESIGN.md.

## Fabrication
Sources dans `outils/mahjong/` : `moteur.js` (règles), `ia.js` (adversaires), `coach.js` (conseils), `lecons.js` (leçons), `duo.js` (partie à deux), `page.src.html` (écran), `tuiles.py` (dessin des tuiles et de l'icône).
- `python3 outils/mahjong/assembler.py` refait `index.html` et `sw.js` ; avec un dossier de paquets npm @fontsource, refait aussi polices et icônes.
- `node outils/mahjong/tests.js` : règles. `node outils/mahjong/simuler.js` : mesures. `python3 outils/mahjong/ecran.py` : parcours tactile. `python3 outils/mahjong/rythme.py` : rythme. `python3 outils/mahjong/duo_test.py` : partie à deux. `python3 outils/mahjong/tuto_test.py` : tutoriel.

## Crédits
- Tuiles, icône et sons : dessinés ou synthétisés en code. Caractères des tuiles tirés de Noto Serif SC.
- Noto Serif SC (Google, Adobe) et Alegreya Sans (Juan Pablo del Peral, Huerta Tipográfica) : licence SIL OFL 1.1.
- jsQR (Cosmo Wolfe), lecture des QR codes : licence Apache 2.0, minifié. qrcode-generator (Kazuhiko Arase), dessin des QR codes : licence MIT, minifié.

## Versions
- 2 (31/12/2026) : partie à deux sur deux téléphones, tutoriel (10 leçons, 4 manches guidées).
- 1 (31/12/2026) : première version.
