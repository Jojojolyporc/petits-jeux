# Brèche — conception

## Intention
Tenir seul, en exo-armure, face à une marée de démons qui déferle par une brèche, monter en puissance en quelques minutes, puis abattre le colosse qui garde le centre de la carte.

## Prise en main
- Portrait, une main (pouce).
- Joystick virtuel : il apparaît là où le pouce se pose, le personnage avance dans la direction donnée. Aucune autre commande en partie : les armes tirent seules.
- Durée cible d'une partie : environ 5 minutes (éveil du boss à 4:00, boss abattu vers 5:00).
- Pause : bouton en haut à droite. Pause automatique quand l'appli passe en arrière-plan.

## Boucle de jeu
- **Action (secondes)** : se déplacer pour garder les hordes à distance pendant que les armes frappent ; ramasser les gemmes d'expérience.
- **Partie (5 min)** : chaque niveau gagné propose 3 améliorations (nouvelle arme, niveau d'arme, bonus passif). La densité monte jusqu'à 4:00, où le colosse s'éveille au centre. Victoire : colosse abattu. Défaite : PV à zéro.
- **Progression entre parties** (v2) : chaque personnage gagne de l'expérience permanente à chaque partie, jusqu'au niveau 100. Chaque niveau donne 1 point à répartir dans 8 caractéristiques. Les points sont gardés d'une carte à l'autre.

## Règles
- Carte fermée 2400 × 2400, colosse endormi et invulnérable au centre jusqu'à 4:00. Le joueur part 500 unités au sud du centre.
- Contact d'un ennemi : dégâts, puis 0,7 s d'invulnérabilité.
- Gemmes : lâchées par chaque ennemi tué, aspirées dans le rayon d'aimant. Au-delà de 350 gemmes au sol, les plus anciennes fusionnent.
- Plafonds : 4 armes, 4 bonus passifs, niveau 5 pour chacun. Quand tout est au maximum, le choix devient « soin 30 PV ».
- Flèche au bord de l'écran vers le colosse quand il est hors champ.

## Contenu
### Ennemis (valeurs de base ; PV multipliés par 1 + t/240 avec t en secondes)
| Ennemi | Rôle | Rayon | PV | Vitesse | Dégâts contact | XP |
|---|---|---|---|---|---|---|
| Diablotin | la horde, partout | 9 | 6 | 72 → 95 | 2 | 1 |
| Brute | plus lourd, encaisse, ralentit le passage | 20 | 70 | 40 | 10 | 6 |
| Bourreau (élite) | gros morceau, ponctuel | 30 | 500 | 55 | 20 | 40 |
| Colosse (boss) | fin de partie, au centre | 70 | 10000 (7000 en v1) | 34 | 25 | — |

Attaques du colosse éveillé : coup au sol annoncé 1 s à l'avance (rayon 170, 30 dégâts, toutes les 6 s) ; salve de 16 orbes (12 dégâts, toutes les 4,5 s) ; appel de 24 diablotins en cercle (toutes les 9 s).

### Chronologie
| Temps | Événement |
|---|---|
| 0:00 | diablotins seuls, 3 par seconde |
| 1:00 | les brutes arrivent (8 % des apparitions, 15 % à 3:00) ; premier bourreau |
| 1:30 | encerclement : anneau de 80 diablotins autour du joueur |
| 2:30 | bourreau |
| 3:00 | encerclement de 140 diablotins |
| 3:30 | bourreau |
| 3:50 | alerte « Le colosse s'éveille » |
| 4:00 | colosse actif ; apparitions normales réduites de moitié |

Apparitions : 3/s à 0:00 → 16/s à 4:00 (linéaire). Plafond 500 ennemis vivants (élites exceptés).

### Armes (niveau 1 → 5)
| Arme | Effet | Dégâts | Recharge | Évolution par niveau |
|---|---|---|---|---|
| Grande lame (départ) | balayage en arc de 150° devant soi | 16 → 36 | 1,0 → 0,7 s | portée 75 → 110 ; niv. 4 : balaie aussi derrière |
| Fusil à rafale | tirs vers l'ennemi le plus proche | 9 → 17 | 1,0 s | 2 → 5 balles, perforation 1 → 3 |
| Grenades | explosion sur un ennemi au hasard à l'écran | 22 → 46 | 2,2 → 1,5 s | 1 → 3 grenades, rayon 50 → 80 |
| Brasier | aura autour de soi, toutes les 0,4 s | 4 → 10 | — | rayon 55 → 95 |
| Arc électrique | éclair qui rebondit d'ennemi en ennemi | 14 → 26 | 1,6 → 1,1 s | 3 → 7 cibles |

### Bonus passifs (par niveau)
Puissance +10 % dégâts · Cadence −8 % recharge · Servomoteurs +8 % vitesse · Blindage +20 PV max · Régénération +0,4 PV/s · Aimant +35 % rayon · Amplitude +10 % zone.

### Expérience
XP pour passer du niveau n au n+1 : 5 + 12 × (n − 1).

## Niveaux (v2)
Trois cartes au choix dès le départ, avec la difficulté affichée. Même déroulé (chronologie ci-dessus), environ 5 minutes, boss éveillé à 4:00.
| Niveau | Difficulté | PV ennemis | Dégâts ennemis | Apparitions | XP de perso gagnée | Boss | PV boss | Particularités du boss |
|---|---|---|---|---|---|---|---|---|
| La Brèche | Normal | ×1 | ×1 | ×1 | ×1 | Le Colosse | 10000 | celui de la v1 |
| La Fonderie | Difficile | ×1,6 | ×1,5 | ×1,2 | ×1,5 | Le Fondeur | ×1,8 | plus rapide (46), coup au sol toutes les 4,5 s, salves doublées (2 × 20 orbes), appelle 6 brutes toutes les 10 s |
| L'Abîme | Extrême | ×2,4 | ×2 | ×1,4 | ×2,2 | Le Dévoreur | ×2,8 | plus lent (30), salves de 28 orbes toutes les 3 s, appelle 40 diablotins toutes les 7 s |
Chaque carte a son décor (couleurs du sol, des fissures et de l'estrade) et son boss dessiné. Ennemis de base identiques sur les trois cartes.

## Personnages (v2)
Six personnages, chacun avec son arme de départ et un trait permanent. Le Veilleur est disponible d'office ; les autres se débloquent par objectif.
| Personnage | Arme de départ | Trait | Déblocage |
|---|---|---|---|
| Veilleur | Grande lame | +20 PV max | d'office |
| Tireuse | Fusil à rafale | +1 balle par rafale | tenir 3:00 dans une partie |
| Grenadier | Grenades | +15 % de zone | abattre 3 000 ennemis au total |
| Brûleur | Brasier | +0,5 PV/s | vaincre La Brèche |
| Foudroyeuse | Arc électrique | −10 % de recharge | obtenir une arme ultime |
| Danseur de lames | Lames orbitales | +12 % de vitesse | vaincre La Fonderie |

Nouvelle arme, nécessaire pour six armes de départ distinctes — **Lames orbitales** : des lames tournent autour du joueur et blessent au contact . Lames 2 → 5, rayon 55 → 75, dégâts 6 → 14, rotation 3 → 4 rad/s (même ennemi touché au plus toutes les 0,5 s).

## Arme ultime (v2)
Les armes plafonnent au niveau 5. Dès qu'une arme est au 5, son niveau 6 « ultime » entre dans le tirage des choix de niveau, comme une option ordinaire. La première arme qui le prend devient l'ultime de la partie : plus aucune autre ne pourra passer au 6.
| Arme | Ultime | Effet |
|---|---|---|
| Grande lame | Couperet | balayage à 360°, portée 150, 80 dégâts, recharge 0,6 s |
| Fusil à rafale | Tempête de plomb | 9 balles, perforation illimitée, 24 dégâts, recharge 0,55 s |
| Grenades | Tapis de bombes | 6 grenades, rayon 110, 70 dégâts, recharge 1,2 s |
| Brasier | Fournaise | rayon 150, 16 dégâts par 0,4 s, ennemis dans l'aura ralentis de 40 % |
| Arc électrique | Tempête | 12 cibles, saut 180, 40 dégâts, frappe deux fois, recharge 0,8 s |
| Lames orbitales | Tourbillon | 8 lames, rayon 110, 32 dégâts, rotation 5,5 |

## Progression permanente (v2)
- Expérience de perso gagnée en fin de partie : (ennemis abattus / 8 + secondes tenues / 2 + 200 si victoire) × multiplicateur du niveau.
- Expérience pour passer du niveau L au L+1 : 40 + 6 × L. Niveau 100 ≈ 33 700 XP (environ 50 victoires sur La Brèche, 25 sur L'Abîme).
- 1 point par niveau gagné, à répartir librement ; 15 rangs au plus par caractéristique (120 rangs pour 99 points : il faut choisir). Réinitialisation gratuite à tout moment.
| Caractéristique | Par rang | Au rang 15 |
|---|---|---|
| Vitalité | +4 PV max | +60 PV |
| Puissance | +2 % de dégâts | +30 % |
| Cadence | −1,5 % de recharge | −22,5 % |
| Mobilité | +1,5 % de vitesse | +22,5 % |
| Amplitude | +2 % de zone | +30 % |
| Magnétisme | +6 % de rayon de ramassage | +90 % |
| Régénération | +0,05 PV/s | +0,75 PV/s |
| Savoir | +3 % d'XP en partie | +45 % |

## Équilibrage
### v2 — mesures du 13/12/2026
30 parties simulées par configuration, robot simple (esquive de près, tourne autour de la horde ; choix : ultime > arme > bonus ; points répartis à parts égales). Marge ±18 points.
| Niveau | Points de perso | Victoires | Morts avant 4:00 | Durée d'une victoire | Combat de boss | Cible |
|---|---|---|---|---|---|---|
| La Brèche | 0 | 67 % | 7 % | 4:48 | 48 s | 30 à 70 % sans progression |
| La Brèche | 30 | 100 % | 0 % | 4:37 | 37 s | facile avec progression |
| La Fonderie | 0 | 10 % | 73 % | 5:59 | 119 s | quasi impossible sans progression |
| La Fonderie | 30 | 57 % | 13 % | 5:23 | 83 s | jouable à mi-progression |
| La Fonderie | 60 | 90 % | 0 % | 5:02 | 62 s | |
| L'Abîme | 30 | 20 % | 57 % | 6:02 | 122 s | |
| L'Abîme | 60 | 60 % | 13 % | 5:21 | 81 s | |
| L'Abîme | 99 | 77 % | 0 % | 5:08 | 67 s | atteignable sans être acquis au maximum |

Personnages sur La Brèche sans progression (30 parties chacun, après retrait des malus de la Tireuse et du Grenadier) : Veilleur 80 %, Brûleur 73 %, Danseur 70 %, Grenadier 57 %, Foudroyeuse 47 %, Tireuse 40 %. Le robot reste au contact, ce qui avantage les armes de mêlée et d'aura : écart à vérifier en jeu réel avant de toucher aux armes à distance.

Réglages de la v2 décidés sur mesure : lames orbitales 10 → 22 dégâts ramenées à 6 → 14 (seules, elles faisaient passer La Brèche de 43 % à 73 % de victoires) ; PV du Colosse 7000 → 10000 (combat tombé à 30 s avec les ultimes) ; ultime tirée au sort comme une option ordinaire, pas garantie ; malus de la Tireuse (−15 PV) et du Grenadier (−8 % de vitesse) retirés (27 % et 40 % de victoires avec).

### v1 — mesures du 16/11/2026
Mesures du 16/11/2026 : 50 parties simulées, robot simple (esquive de près, tourne autour de la horde, armes avant bonus). Marge ±14 points sur les pourcentages.
| Valeur | Cible | Mesure | Statut |
|---|---|---|---|
| Durée d'une partie gagnée | 4:45 à 5:45 | médiane 4:59 (4:42 à 5:21) | mesurée |
| Combat contre le colosse | 45 à 90 s | médiane 59 s (42 à 81 s) | mesurée |
| Victoire, robot | 30 à 70 % | 32 % (16/50) | mesurée, limite basse |
| Mort avant 4:00, robot | moins de 30 % | 18 % (9/50) | mesurée |
| Niveau du joueur à 4:00 | 18 à 26 | médiane 22 | mesurée |
| Pic d'ennemis vivants par partie | 150 à 400 | médiane 226 | mesurée |
| Images par seconde, ~500 ennemis (Chromium) | médiane ≥ 55 | médiane 60, pire seconde 57 | mesurée |

Le ressenti humain (difficulté, lisibilité de la horde) reste à valider sur le téléphone.

## Décisions
- 13/12/2026 — v2 : 3 niveaux au choix libre (même durée, difficulté affichée) ; 6 personnages, chacun avec une arme de départ et un trait, débloqués par objectifs ; une seule arme ultime (niveau 6) par partie, la première qui y arrive ; expérience permanente par personnage jusqu'au niveau 100, avec des choix sur l'usage des gains.
- 16/11/2026 — Survivors-like, univers original (pas de Warhammer 40K). Portrait, joystick, parties de 5 minutes pour commencer. Hordes très denses de petits démons, ennemis plus imposants, méga-boss au centre de la carte. Progression entre parties voulue, mais pas dans ce MVP.

## Questions ouvertes
- v2 — propositions de Claude, à valider : liste et traits des personnages, objectifs de déblocage, effets des ultimes, la sixième arme (Lames orbitales), les 8 caractéristiques permanentes, les boss des niveaux 2 et 3, réinitialisation gratuite des points.
- v2 — nouveaux ennemis propres à chaque carte : non inclus (même bestiaire partout).
- v2 — l'ultime est tirée au sort parmi les choix ; option : la proposer à coup sûr dès qu'une arme est au niveau 5.
- v2 — XP permanente aussi en cas d'abandon (comptée comme une défaite) : à confirmer.
- Moment du combat contre le boss : éveil à 4:00 (version actuelle), ou attaquable dès le début ?
- « Grosse épée » : prise comme arme de départ. À confirmer.
- Ce qui se passe si le boss n'est pas tué : rien pour l'instant (la partie continue). Option : enragement après 2 minutes.
- Évolutions d'armes, coffres, objets de soin au sol : non inclus, à proposer plus tard.
