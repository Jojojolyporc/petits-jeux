# Mah-jong du Sichuan — conception
## Intention
Jouer au mah-jong sichuanais sur téléphone, seul contre trois adversaires, sans fin de partie imposée.
## Modes
| Mode | Contenu |
|---|---|
| Seul | contre trois IA, partie sans fin |
| À deux, deux téléphones | 2 humains face à face + 2 IA, mêmes règles et mêmes scores. Joueur 1 tient la partie et l'enregistre ; Joueur 2 ne reçoit jamais les mains cachées. Liaison directe (WebRTC, réseau local, aucun serveur) par deux scans de QR code, ou par texte sans caméra |
| Apprendre à jouer | 10 leçons (40 étapes) pour quelqu'un qui n'a jamais joué, puis 4 manches guidées en 血战到底 |

Manches guidées : 1. conseil expliqué à chaque coup, sans échange ; 2. conseil sur demande et remarque après une défausse qui éloigne d'une main prête, avec échange ; 3. seulement les tuiles attendues ; 4. aucune aide.
Le conseil vise la main prête la plus rapide, pas la main la plus chère : c'est un choix pour débuter, pas une stratégie gagnante (−0,52 pt par manche contre les trois IA si on le suit toujours).

## Prise en main
Paysage, à deux mains. Un tap lève la tuile, un second la jette. Pong, kong, hu et passer : boutons au-dessus de la main.
## Boucle de jeu
- Action : piocher, jeter, ou prendre la tuile d'un autre.
- Manche : échange éventuel, couleur abandonnée, puis jeu jusqu'au troisième gagnant (血战到底) ou jusqu'à la dernière tuile (血流成河).
- Partie : les scores se cumulent de manche en manche, sans limite.
## Règles
Base : règles de compétition publiées par la Mahjong International League (« Brief Introduction to Bloody Mahjong »).
- 108 tuiles, 13 en main, 14 pour le donneur. Pas de chow. Sept paires admises.
- Tuiles de la couleur abandonnée jetées en premier.
- Hu refusé : pas de hu de même valeur ou moins avant la prochaine pioche.
- Kong seulement après une pioche ou sur une défausse, et tant qu'il reste une tuile à piocher.
- Premier gagnant : donneur suivant. Plusieurs gagnants sur la même tuile : celui qui l'a jetée. Personne : le même.

Écarts et compléments par rapport à ce texte (à confirmer avec les habitudes de jeu) :
| Point | Choix | Origine |
|---|---|---|
| Échange 换三张 | sens tiré au hasard à chaque manche, une seule couleur | versions en ligne |
| Couleur abandonnée | choisie par tous en même temps, après l'échange | versions en ligne |
| 花猪 | 16 points à chacun des autres joueurs (le texte MIL retire 48 points sans les redistribuer) | Tencent |
| 血流成河 | après le premier hu, main figée, hu suivants automatiques, kong permis si les attentes ne changent pas | hypothèse, non sourcée |
| 呼叫转移 | absent : les points du kong sont rendus aux payeurs, pas au gagnant | MIL |
| 幺九, 将对, 门清, 中张, 天胡, 地胡 | absents | MIL |

## Équilibrage
| Valeur | Cible | Statut |
|---|---|---|
| Points = 2^fan, plafond 3 fan (8 points) ; +1 sur pioche | règle MIL | validée |
| Kong 2 (jetée), 1 par adversaire (ajoutée dès la pioche), 2 par adversaire (caché) | règle MIL | validée |
| Attente entre deux décisions du joueur | 3 s médiane au plus | mesurée : 2,5 s |
| Manche hors réflexion du joueur | 60 s au plus | mesurée : 27 à 40 s (血战), 45 à 59 s (血流) |
| IA contre une IA qui ne vise que la vitesse | gain net positif | mesurée : +0,50 ±0,16 pt par manche (血战), +1,63 ±0,38 (血流) |
| Manches 血战 à trois gagnants | pas de cible | mesurée : 73 % |
Les adversaires n'utilisent que ce qu'un joueur voit. Une seule force pour les trois.
## Décisions
31/12/2026 — les deux variantes au choix, échange réglable, 13 tuiles, paysage, partie sans fin, défausse en deux taps.
31/12/2026 — ajout du mode à deux (chacun son téléphone, 2 humains + 2 IA) et du tutoriel (leçons puis manches guidées, niveau « jamais joué »).
## Questions ouvertes
- Règles maison à ajouter ou corriger (tableau des écarts).
- Force des adversaires, à juger en jouant.
- Aide affichant les tuiles attendues en partie normale : proposée, pas faite (elle n'existe que dans les manches guidées).
