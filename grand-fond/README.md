# Grand Fond

Jeu de plongée pour 2 à 6 joueurs, humains et/ou IA, sur un seul iPhone. Une seule réserve d’air pour tout l’équipage, trois plongées, et il faut remonter à temps.

Jouer : https://jojojolyporc.github.io/petits-jeux/grand-fond/ (Safari → Partager → « Sur l’écran d’accueil »).

## Règles
Voir `DESIGN.md` ou le bouton « Règles » du jeu.

## Modifier le jeu
`index.html` est assemblé : modifier `outils/grand_fond/moteur.js` ou `outils/grand_fond/page.src.html`, puis `python3 outils/grand_fond/assembler.py`. Tests : `node outils/grand_fond/simuler.js` et `python3 outils/grand_fond/ecran.py`.

## Crédits et licences
- Police Bricolage Grotesque : SIL Open Font License 1.1 (Fontsource), copiée dans `fonts/`.
- Dessins, icône, sons et code : ce jeu, usage personnel. Principe inspiré d’un jeu de société, sans aucun de ses contenus.

## Versions
- **1** (31/12/2026) — Première version jouable.
