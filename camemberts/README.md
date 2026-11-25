# Camemberts

Quiz à six couleurs pour 1 à 6 joueurs sur un seul iPhone : plateau, dé, quartiers généraux et camemberts à gagner. 1 200 questions (200 par thème), à parts égales entre culture française et culture chinoise, plus un cinquième de questions internationales. Trois niveaux, choisis joueur par joueur. Chaque réponse s’affiche en français, en chinois et en pinyin.

Jouer : https://jojojolyporc.github.io/petits-jeux/camemberts/ (Safari → Partager → « Sur l’écran d’accueil »).

## Règles
Voir `DESIGN.md` ou le menu du jeu (« Règles en bref »).

## Modifier les questions
Éditer `questions/*.jsonl` (une question par ligne), puis depuis la racine du dépôt :
`python3 outils/camemberts_questions.py` — vérifie le format et réécrit le bloc de questions dans `index.html`. Incrémenter ensuite la version.

## Crédits et licences
- Polices Fredoka et Nunito : SIL Open Font License 1.1 (Fontsource), copiées dans `fonts/`.
- Plateau, pions, icône (dessinés en code), questions et code : ce jeu, usage personnel. Jeu inspiré des règles d’un jeu de société classique, sans aucun de ses contenus.

## Versions
- **1** (25/11/2026) — Première version installable. Portée depuis l’artefact claude.ai « Camemberts » ; questions réécrites (1 200, France/Chine/international, 3 niveaux), niveaux par joueur, réponse en chinois et pinyin, code de sauvegarde exportable.
