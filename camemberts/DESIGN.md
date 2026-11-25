# Camemberts — conception

## Intention
Quiz de culture générale à plusieurs sur un seul téléphone, façon jeu de société à camemberts. Équilibre entre culture française, culture chinoise et culture internationale, pour une partie franco-chinoise.

## Règles
- Plateau : anneau de 42 cases (6 quartiers généraux, 12 cases « Relancez », 24 cases de couleur), 6 rayons de 5 cases, un centre.
- 1 à 6 joueurs, tous au centre au départ. Dé à 6 faces, déplacement du nombre exact, direction libre, sans revenir sur ses pas.
- Bonne réponse : on rejoue. Mauvaise : la main passe.
- Quartier général : une bonne réponse donne le camembert de la couleur.
- « Relancez » : on rejoue sans question. Centre sans les six camemberts : catégorie au choix.
- Victoire : six camemberts, retour au centre au compte exact, bonne réponse à la question finale dont les adversaires choisissent la catégorie (au hasard en solo).

## Questions
- 6 thèmes : Géographie, Divertissement, Histoire, Arts & Littérature, Sciences & Nature, Sports & Loisirs.
- 200 questions par thème, soit 1 200 : 80 France, 80 Chine, 40 international (40/40/20).
- 3 niveaux (Facile, Moyen, Difficile), environ un tiers chacun dans chaque thème.
- Chaque question : énoncé en français, bonne réponse en français, en caractères chinois simplifiés et en pinyin, trois propositions fausses.
- Source : `questions/*.jsonl`, une question par ligne : `[niveau, origine f/c/m, question, réponse, chinois, pinyin, faux, faux, faux]`. `outils/camemberts_questions.py` vérifie et injecte dans `index.html`.

## Niveaux
- Au lancement : niveaux pour tous (raccourci), puis réglage par joueur (F/M/D, au moins un).
- Tirage sans remise par thème, filtré sur les niveaux du joueur qui répond ; quand un niveau est épuisé dans un thème, ses questions sont remises dans le paquet.

## Modes de réponse
- QCM : 4 propositions en français ; après la réponse, la bonne réponse s’affiche en français, chinois et pinyin.
- Cartes : question seule, réponse libre à voix haute ; on retourne la carte (français, chinois, pinyin) et on se juge.

## Interface
Portrait uniquement. Plateau en haut, panneau du tour (dé) et liste des joueurs dessous.
