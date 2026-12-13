# Brèche

Survivors-like pour iPhone, en portrait : tu te déplaces, tes armes frappent seules, la horde grossit. À 4:00, le colosse se réveille au centre de la carte. Abats-le pour gagner. Partie d'environ 5 minutes.

**Jouer :** https://jojojolyporc.github.io/petits-jeux/breche/
Pour l'installer, ouvrir l'adresse dans Safari, puis Partager → « Sur l'écran d'accueil ».

## Règles
- Pose le pouce n'importe où : un joystick apparaît sous ton doigt.
- Trois niveaux au choix, chacun avec son boss et ses ennemis propres : La Brèche (normal), La Fonderie (difficile), L'Abîme (extrême). Un quatrième terrain est caché.
- Personnages : chacun a son arme de départ et un trait. Le Veilleur est disponible d'office ; les autres se débloquent par objectif ou par quête.
- Les ennemis lâchent des gemmes. Chaque niveau propose 3 choix : nouvelle arme, niveau d'arme ou bonus passif (4 armes et 4 bonus au plus, niveau 5 au maximum).
- Une seule arme par partie peut passer au niveau 6, ultime : la première que tu y montes. Certaines armes ont une ultime alternative à débloquer.
- Chaque partie donne de l'expérience permanente au perso joué, jusqu'au niveau 100 ; chaque niveau donne un point à répartir entre 8 caractéristiques, plafonnées à 5 rangs au départ (réinitialisation gratuite).
- Quêtes : 3 au tableau, tirées au sort. Active-en une avant de jouer ; seule la quête active avance. Réussie, elle donne une récompense permanente : petits bonus, plafond relevé, arme, ultime alternative, personnage ou terrain caché. Le journal suit les 97 quêtes.
- Détail des règles et des valeurs : [DESIGN.md](DESIGN.md). Rapports de test : [QA.md](QA.md).

## Sauvegarde
La partie en cours s'enregistre quand tu mets en pause, quand l'appli passe en arrière-plan et toutes les 15 secondes. Personnages, niveaux, points et records aussi. Une sauvegarde de la version 1 est reprise telle quelle (records, partie en cours). Menu → Sauvegarde → « Obtenir le code de sauvegarde » donne un texte à garder dans Notes.

## Crédits et licences
Univers, personnages, dessins (tracés en code), sons (synthétisés) et code : originaux, GPL v3 ou ultérieure. Aucune ressource externe.

## Versions
- **4** (13/12/2026) : 8 nouveaux ennemis répartis par carte ; 97 quêtes (tableau de 3, journal) ; plafonds de caractéristiques à relever par quête ; armes Mines et Drones ; 3 ultimes alternatives ; persos Sapeuse et Opérateur ; terrain caché. Les rangs déjà répartis au-delà de 5 sont rendus en points libres.
- **3** (13/12/2026) : correctif — après la mort du boss, l'écran de fin ne s'affichait jamais (il fallait abandonner pour sortir). Bug présent depuis la v1.
- **2** (13/12/2026) : trois niveaux, six personnages à débloquer, sixième arme (Lames orbitales), armes ultimes, progression permanente jusqu'au niveau 100. Colosse renforcé (10000 PV).
- **1** (16/11/2026) : première version jouable — une carte, 5 armes, 7 bonus, 3 types d'ennemis, le colosse, records et code de sauvegarde.
