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

## Ennemis par carte (v4)
Huit nouveaux ennemis, chacun avec un comportement propre. Ils s'ajoutent aux diablotins, brutes et bourreaux. Leur part monte de 0 % à 30 s jusqu'à 25 % des apparitions à 4:00, tirés parmi le bestiaire de la carte. PV × (1 + t/240) × multiplicateur de la carte, comme les autres.
| Ennemi | Comportement | Rayon | PV | Vitesse | Dégâts | XP | Cartes |
|---|---|---|---|---|---|---|---|
| Feu-follet | très rapide, fragile, zigzague | 7 | 4 | 140 | 2 | 1 | Brèche, Faille |
| Scindeur | se divise en 3 diablotins à sa mort | 14 | 30 | 55 | 6 | 3 | Brèche, Abîme, Faille |
| Chargeur | s'arrête 0,8 s (trait rouge) puis fonce en ligne droite à 300 pendant 0,5 s, toutes les 4 s à moins de 260 | 16 | 45 | 50 | 8 | 5 | Brèche, Abîme, Faille |
| Boutefeu | arrivé près de toi, s'arrête et allume sa mèche (cercle clignotant) : explose 0,7 s plus tard, 10 dégâts dans un rayon de 50. Tué avant, il n'explose pas | 11 | 14 | 85 | 10 (explosion) | 2 | Fonderie, Faille |
| Cuirassé | lent, blindage : chaque coup reçu perd 6 dégâts (1 au minimum) | 22 | 160 | 30 | 10 | 10 | Fonderie, Faille |
| Cracheur | reste à 200–260 de distance, crache un projectile (8 dégâts, vitesse 170) toutes les 2,5 s | 12 | 22 | 60 | 4 | 4 | Fonderie, Abîme, Faille |
| Invocateur | reste à 280 de distance, appelle 5 diablotins toutes les 5 s | 16 | 60 | 40 | 4 | 8 | Abîme, Faille |
| Porte-bouclier | les alliés à moins de 90 ne prennent que 50 % des dégâts | 18 | 80 | 45 | 8 | 8 | Abîme, Faille |

## Terrain caché (v4)
**La Faille** — Légendaire. PV ennemis ×3,2, dégâts ×2,4, apparitions ×1,5, XP de perso ×3. Bestiaire complet. Boss **Le Gardien** (PV ×3,2) : toutes les attaques — coup au sol toutes les 5 s, salves doubles de 24 orbes toutes les 3,5 s, appels alternés (30 diablotins puis 6 brutes) toutes les 8 s. Débloquée par une quête légendaire ; invisible avant (« ??? » sur l'écran des niveaux).

## Nouvelles armes et ultimes alternatives (v4)
Débloquées par quête ; elles entrent alors dans le tirage des choix de niveau.
| Arme | Effet (niveau 1 → 5) | Ultime |
|---|---|---|
| Mines | pose 1 → 3 mines (rayon 45 → 70, dégâts 24 → 50) toutes les 1,4 → 1,0 s ; 25 au plus, 12 s de durée | Champ de mines : 6 mines par pose, rayon 90, 80 dégâts, toutes les 0,8 s |
| Drones | 1 → 3 drones autour de toi, tirent sur l'ennemi le plus proche (portée 260, dégâts 8 → 16, toutes les 0,8 → 0,6 s) | Essaim : 6 drones, 22 dégâts, toutes les 0,35 s, balles qui traversent 2 ennemis |

Ultimes alternatives : une fois débloquée, elle peut sortir au tirage à la place de l'ultime habituelle (toujours une seule ultime par partie).
| Arme | Ultime alternative |
|---|---|
| Grande lame | Onde tranchante : chaque coup lance une onde qui traverse tout (portée 400, 60 dégâts) |
| Fusil à rafale | Canon de siège : un obus toutes les 1,2 s, 200 dégâts, traverse tout et explose en fin de course (rayon 70, 100 dégâts) |
| Brasier | Nova : garde l'aura du niveau 5 et déclenche toutes les 2,5 s une explosion de rayon 220 (120 dégâts) |

## Nouveaux personnages (v4)
| Personnage | Arme de départ | Trait | Déblocage |
|---|---|---|---|
| Sapeuse | Mines | +10 % de dégâts | quête légendaire |
| Opérateur | Drones | +20 % de rayon de ramassage, +10 % de vitesse | quête légendaire |

## Quêtes (v4)
- **Tableau** : 3 quêtes tirées au sort parmi celles disponibles. Avant une partie, tu en actives une (ou aucune). Seule la quête active avance. Réussie : récompense permanente, et une nouvelle quête est tirée à sa place. Au plus une quête grande ou légendaire à la fois sur le tableau.
- **Progression** : les quêtes à cumuler (ex. abattre 300 brutes) gardent leur avancement d'une partie à l'autre, mais n'avancent que pendant les parties où elles sont actives.
- **Journal** : la liste de toutes les quêtes, avec leur état (accomplie, au tableau, verrouillée, à venir), leur avancement et leur récompense.
- **Récompenses** : la plupart petites ; quelques quêtes très difficiles donnent les gros déblocages. Toutes valent pour tous les personnages, sauf les paquets d'XP (perso joué).
| Rang | Nombre | Exemples de quête | Récompense |
|---|---|---|---|
| Petite | 38 | abattre 300 brutes ; tenir 3:00 sur La Fonderie ; monter les Grenades au niveau 5 ; vaincre La Brèche avec la Tireuse | +1 % de dégâts, +3 PV, +1 % de vitesse, +2 % d'XP de perso, paquet d'XP… |
| Moyenne | 33 | vaincre La Brèche sans bonus passif ; vaincre La Fonderie avec Vitalité au rang 10 ; vaincre La Fonderie avec le Brûleur | plafond relevé à 10 ou 15, bonus ×2, gros paquet d'XP |
| Grande | 23 | vaincre La Fonderie avec 4 armes au niveau 5 ; vaincre L'Abîme avec Puissance au rang 15 | nouvelle arme, ultime alternative, plafond 20 ou 25, bonus ×3 |
| Légendaire | 3 | vaincre La Fonderie en perdant moins de 30 PV ; vaincre L'Abîme 3 fois ; vaincre L'Abîme en moins de 5:00 | Sapeuse, Opérateur, La Faille |
Total : 97 quêtes. Les gros déblocages tiennent en 8 quêtes : 2 armes, 3 ultimes alternatives, 2 persos, 1 terrain. Les grandes quêtes de plafond (20 et 25) sont difficiles mais ne rapportent qu'un plafond.
Tirage du tableau : poids 6 (petite), 3 (moyenne), 1,5 (grande), 1 (légendaire). Une quête n'est tirée que si ses prérequis sont remplis : perso, arme ou terrain débloqué, palier de plafond précédent.

### Plafonds des caractéristiques
Chaque caractéristique permanente démarre plafonnée à 5 rangs (et non plus 15). Chaque plafond se relève par quête : 5 → 10 → 15 → 20 → 25. La quête de chaque palier demande de vaincre une carte avec cette caractéristique déjà au plafond actuel : 10 = La Brèche avec le rang 5, 15 = La Fonderie avec le rang 10, 20 = L'Abîme avec le rang 15, 25 = La Faille avec le rang 20. Cela fait 32 quêtes. Plafond total 8 × 25 = 200 rangs, pour 99 points.
Migration : les rangs déjà répartis au-delà de 5 sont rendus en points libres.

## v5 — cahier de conception (en cours ; codé : lot 1 en version 5 — moteur de niveaux et niveau 1 ; lot 2 en version 6 — niveau 2 et écran des objets ; lot 3 en version 7 — niveau 3, métal en fusion, porte secrète et La Faille en niveau caché ; niveau 4 en version 8 ; niveau 5 et alliés en version 9 ; niveau 6 et premier boss colossal en version 10 ; états, Rayon et élites à traits en version 11 ; niveau 7 et salles cachées en version 12 ; niveau 8 et prêtres démoniaques en version 13 ; niveau 9 en version 14, fin du chapitre des Enfers ; niveau 10 et élites postées en version 15 ; niveau 11 en version 16 (avec deux correctifs du moteur : grille spatiale et séparation des ennemis) ; niveau 12, le Diable et la seconde phase des colosses en version 17 ; niveau 13, anges, poings, arme angélique et prisonniers en version 18 ; niveau 14, humains au service des anges, sceaux célestes et La Brèche céleste en version 19 ; niveau 15, l'Ange Suprême à trois phases, fins et Couronne déchue en version 20 : les 15 niveaux de la campagne sont codés)
Arrêté le 18/12/2026 après itération. La campagne (15 niveaux, récit, répartition des objets, refonte des quêtes) fera l'objet d'une conversation dédiée ; le tableau de campagne ci-dessous n'est qu'une base de travail.

### Niveaux
- 5 types de carte, 3 niveaux par type, 15 niveaux en campagne, rejouables.
| Type | Forme | Ce qu'il fait jouer |
|---|---|---|
| Arène | ouverte, quelques piliers | le jeu actuel, propre |
| Couloir | très haut, étroit, à remonter | avancer sous pression, goulets |
| Labyrinthe | murs, impasses, plusieurs chemins | orientation, se faire coincer |
| Quartier | bâtiments pleins, ruelles, places | contourner, utiliser les coins |
| Îlots | zones reliées par des passages étroits | choisir ses combats |
- Obstacles : murs et bâtiments infranchissables (joueur et ennemis), décombres destructibles, zones de lave ou de vide qui blessent sans bloquer.
- Un seul objectif par niveau, parmi : tuer le boss, boss chronométré, atteindre la sortie, détruire tous les portails, tenir un temps donné, trouver la porte secrète. Pas de zone à tenir, pas d'escorte.
- Portails : font apparaître des ennemis tant qu'ils existent ; ils ont des PV et se détruisent avec les armes.
- Zones complémentaires : en dehors du chemin de l'objectif, elles mènent aux coffres à objets.
- Porte secrète : mur fissuré à détruire, signalé discrètement. Niveaux cachés : voir la campagne.
- Prérequis technique : collisions avec les obstacles, calcul de chemin des ennemis (carte des distances recalculée quelques fois par seconde), niveaux décrits en données (carte, apparitions, objectif, coffres, portails, déclencheurs).

### Campagne (arrêtée le 18/12/2026)
- Jouée avec un seul personnage, choisi au départ. Chaque niveau repart de zéro dans la partie (armes et bonus) ; le personnage garde son XP, ses points et ses objets permanents, communs à la campagne et au mode libre.
- Échec d'un niveau : on le recommence. Mode hardcore, ouvert après une première campagne réussie : mort définitive, la campagne entière est à recommencer ; le personnage garde quand même son avancée.
- Mode libre : chaque niveau devient jouable librement une fois réussi en campagne.
- Cinématiques : succession d'images fixes simples (dessinées en code), quelques lignes de texte, passables d'un toucher.
- Ton des textes : pince-sans-rire, voire franchement débile (validé sur échantillon : « La chèvre a l'air soulagée. » ; « Il demande aussi un avocat. » ; « Le triangle non plus, visiblement. »).
- Fins : retourner chez les hommes, comme démon ou comme ange. Chaque personnage qui finit la campagne choisit la sienne, une seule fois ; elle lui donne un bonus et un skin.
  Bonus et skin proposés (à valider) :
  | Fin | Bonus permanent du personnage | Skin |
  |---|---|---|
  | Chez les hommes | +20 PV max et +2 d'armure | armure d'origine, cape de chasseur |
  | Comme démon | +15 % de dégâts | cornes, teinte rouge sombre |
  | Comme ange | +0,8 PV par seconde et +10 % de vitesse | ailes, teinte blanche et bleue |

| # | Lieu | Type | Objectif (défaite particulière) | Boss | Cinématique de fin |
|---|---|---|---|---|---|
| 1 | Village attaqué | Quartier | détruire les portails et les hordes ; un dernier grand portail apparaît avec son boss | démon du grand portail | le portail est détruit ; d'autres villes sont attaquées |
| 2 | Grande ville (plusieurs quartiers, des églises) | Quartier | tuer tous les lieutenants ; défaite si toutes les églises sont détruites | lieutenants (mini-boss) | un rejeton capturé révèle qu'une grande armée attaquera la capitale dans moins d'un mois |
| 3 | La Fonderie | Îlots | tuer le boss ; porte secrète vers La Faille | 1er mage noir | les légions sont dirigées par des mages noirs |
| 4 | Le col | Couloir | tenir un temps donné face à l'armée ; le mage ne peut pas être tué : s'approcher trop près de lui fait arriver énormément de démons qui empêchent d'avancer | mage noir très puissant (intouchable) | — |
| 5 | Champs du Morgoroth | Îlots | tuer tous les démons et fermer les portails, avec des alliés | — | la capitale a été attaquée : des mages noirs ont ouvert des portails dans la cathédrale |
| 6 | La cathédrale | Couloir | tuer le boss qui garde le portail | démon monstrueux (colossal à membres) | on entre dans le portail |
| 7 | Labyrinthe démoniaque | Labyrinthe | trouver la sortie (cachée) | — | — |
| 8 | L'église noire | Labyrinthe | tuer tous les prêtres démoniaques | — | c'est le diable, chef suprême des enfers, qui a décidé de détruire la terre |
| 9 | L'église noire, assiégée | Arène | survivre à une horde sans fin jusqu'à l'arrivée des secours angéliques | — | retour sur terre |
| 10 | La capitale | Quartier | niveau court : peu de démons, tous très puissants (élites) ; finir le travail | — | les anges : c'est bientôt la fin des temps, il faut protéger le cœur de la terre |
| 11 | Vers le cœur de la terre | Couloir | atteindre le cœur au bout d'un long chemin périlleux | — | trop tard : le diable est sur place et attend |
| 12 | Le cœur de la terre | Arène | tuer le diable ; des hordes arrivent par moments | le diable (colossal à membres) | le diable : « vous êtes fous », il protégeait le cœur contre les anges qui veulent s'emparer de l'univers ; le héros est emprisonné par les anges |
| 13 | Prison angélique | Labyrinthe | courte phase sans arme (poings, anges à éviter) ; trouver une brèche puis l'arme angélique ; libérer démons majeurs et humains (cage cassée = libéré) ; tuer des anges | — | une salle monumentale |
| 14 | Le château | Îlots | traverser jusqu'à la salle du trône ; beaucoup d'espace, d'ennemis (anges et humains) et d'objets ; salle secrète = dernier niveau caché | — | face à l'Ange Suprême |
| 15 | Salle du trône | Arène | tuer l'Ange Suprême, combat très difficile | Ange Suprême (colossal à membres, phases) | l'ange tient encore ; le diable paraît derrière lui (« tu pensais vraiment avoir détruit Lucifer ? ») ; Dieu, sous la forme d'un triangle, détruit l'ange ; choix de fin |

Niveaux cachés : **La Faille** (porte secrète du niveau 3) ; **La Brèche céleste**, derrière la salle secrète du niveau 14 : un niveau à part entière, La Brèche en version « anges », avec l'objet légendaire puissant.

Mécaniques ajoutées par la campagne :
- Structures à défendre (églises du niveau 2) : PV, visées par les démons, défaite quand toutes sont détruites.
- Alliés (niveaux 5 et 13) : ils attaquent tout ce qui bouge jusqu'à l'objectif, tant qu'ils vivent ; pas de tir ami. Les prisonniers du niveau 13 sont libérés dès que leur cage est cassée, puis se battent.
- Arme angélique (trouvée au niveau 13, gardée pour les niveaux 14 et 15) : l'arme habituelle du perso, dégâts augmentés, halo léger, couleur blanche ou bleue selon la famille. Phase sans arme d'environ 30 s, sans combat : le héros est enfermé dans sa cellule et les anges ne l'y attaquent pas ; il cherche la brèche.
- Objectifs en étapes (niveaux 1 et 13).
- Ennemis nouveaux : mages noirs, lieutenants, prêtres démoniaques, anges, humains au service des anges.
- Boss colossaux à membres : démon monstrueux (6), diable (12), Ange Suprême (15).

### Vagues et ennemis
- Vagues écrites par niveau, plus un léger flux aléatoire continu, plus des déclencheurs sur la carte (franchir une ligne, ouvrir un coffre, casser un portail).
- Comportements : poursuivant ; patrouilleur (trajet fixe, prend en chasse dans un rayon, abandonne au-delà d'une limite) ; embuscade (surgit au passage, poursuite limitée) ; sentinelle (fixe, frappe ou tire à portée) ; formation (ligne, colonne, tenaille, coin, charge groupée). Les ennemis peuvent garder leurs distances. Pas de fuite, pas de moral.
- Élites à traits : 1 trait sur les premiers niveaux, 2 à 3 ensuite ; couronne colorée et nom du trait affichés. Traits : rapide, blindé, bouclier, explosif à la mort, régénérant, invocateur, enragé sous 50 % de PV, aura de gel, vampirique.

### Boss
- Phases de plus en plus nombreuses au fil de la campagne (1 → 4). Changement de phase : 2 s d'invulnérabilité, onde qui repousse, nouvelle attaque, l'arène change (piliers qui tombent, lave, portails).
- Boss colossaux (démon monstrueux, diable, Ange Suprême ; en haut de la carte, sur toute la largeur, ils bloquent le passage) : plusieurs membres à détruire séparément, chacun avec ses attaques (ex. bras : coups au sol en ligne, balayages ; tête : salves, rayon ; cœur : invocations). Détruire un membre supprime ses attaques. Le cœur est protégé tant que les bras vivent. Le couloir continue de déverser des ennemis pendant le combat.

### Armes : 4 familles, 12 armes
- Directionnelle : frappe devant ou autour de soi ; plus elle couvre large, moins elle frappe fort ; puissante mais oblige à aller au contact.
- Visée au plus proche : sûre, peu puissante, demande de la mobilité.
- Zone : vise les paquets d'ennemis ; contrôle de masse, puissante mais imprécise.
- Sniper : vise l'ennemi qui a le plus de PV ; efficace contre les gros, faible contre la foule.
| Famille | Arme | Comportement | État | Passif associé | Variante (si elle sort) |
|---|---|---|---|---|---|
| Directionnelle | Grande lame | arc large devant | — | Puissance | Lame lourde : arc de 90°, dégâts ×1,6, gros recul |
| | Lance | coup étroit et long, perce | étourdit | Blindage | — |
| | Brasier | aura autour de soi | brûle | Régénération | Brasier condensé : rayon −30 %, dégâts ×2 |
| | Lames orbitales | lames qui tournent autour | — | Servomoteurs | Lames lourdes : 2 lames, dégâts ×3 |
| Visée proche | Boule de givre | tir sur le plus proche, petite zone | gèle | Cadence | Éclats : se divise en 3 à l'impact |
| | Drones | tirs automatiques | — | Aimant | — |
| | Arc électrique | rebondit de cible en cible | étourdit | Amplitude | — |
| Zone | Grenades | en cloche, vers le plus gros paquet | — | Amplitude | Fragmentation : éclats en étoile |
| | Mines | posées sous tes pas | — | Cadence | — |
| | Boule de feu | tir direct vers le paquet le plus proche | brûle | Puissance | — |
| Sniper | Fusil | vise le plus de PV, perce | — | Puissance | Balles marquantes : applique la marque |
| | Rayon | faisceau continu sur le plus de PV | marque | Amplitude | — |
- États : brûlure (dégâts dans le temps), gel (ralentit, immobilise s'il s'accumule), étourdissement (bref arrêt), marque (dégâts reçus augmentés de toutes les sources).
- Variantes : seulement certaines armes ; au niveau 3 ou 4, la variante entre dans le tirage comme une option de plus, sans garantie ; la prendre est facultatif.
- Ultime : accessible quand l'arme est au niveau 5 et son passif associé au niveau 3 ou plus (évolution) ; toujours une seule ultime par partie. Ultimes alternatives (v4) gardées, même condition.
- Écran de fin : dégâts infligés par arme.

### Progression permanente (révisée le 18/12/2026)
- Les quêtes étant mises de côté, les plafonds ne se relèvent plus par quête. 12 caractéristiques, chacune plafonnée au rang 15 (20 avec la Couronne déchue).
- Le niveau de personnage reste plafonné à 100 (99 points pour 12 × 15 = 180 rangs) ; 200 avec la Couronne (199 points pour 240 rangs). Il faut toujours choisir.
| Caractéristique | Par rang |
|---|---|
| Vitalité | +4 PV max |
| Puissance | +2 % de dégâts |
| Cadence | −1,5 % de recharge |
| Mobilité | +1,5 % de vitesse |
| Amplitude | +2 % de zone |
| Magnétisme | +6 % de rayon de ramassage |
| Régénération | +0,05 PV par seconde |
| Savoir | +3 % d'XP en partie |
| Armure | +0,2 d'armure |
| Maîtrise des états | +5 % de durée et de force des états infligés |
| Précision | +1,5 % de chances de coup critique (dégâts ×2) |
| Ténacité | −4 % de durée des effets subis (gel, ralentissement) |
- La Couronne déchue permet de passer au niveau 200 et monte le plafond de chaque caractéristique de 15 à 20.
  - Elle est donnée obligatoirement à la fin de la campagne, avec le choix de fin, à chaque personnage qui la termine : une couronne par personnage, liée à lui, dans un emplacement à part (en plus des 3), toujours équipée.
  - Son apparence suit la fin choisie (homme, démon, ange) : soignée, très visible sur le personnage.
- XP pour passer du niveau L au L+1 : 40 + 6 × L (inchangé). Niveau 100 ≈ 33 700 XP ; niveau 200 ≈ 127 400 XP.

### Armure (nouvel effet)
- Réduction fixe des dégâts de chaque coup reçu, 1 dégât au minimum par coup. Valeurs à chiffrer à l'équilibrage (hypothèse : Veilleur 3 ; passif Blindage +1 par niveau en plus de ses PV).

### Personnages : affinité et trait renforcé
Affinité : +15 % de dégâts sur la famille, et ses armes reviennent un peu plus souvent dans les choix (sans être imposées).
| Perso | Affinité | Arme de départ | Trait |
|---|---|---|---|
| Veilleur | directionnelle | Grande lame | armure renforcée (encaisse) |
| Tireuse | sniper | Fusil | plus de dégâts en mouvement |
| Grenadier | zone | Grenades | explosions en chaîne : un ennemi tué par une explosion explose à son tour, en plus petit |
| Brûleur | directionnelle | Brasier | les ennemis qui meurent en brûlant lui rendent des PV |
| Foudroyeuse | visée proche | Arc électrique | ses éclairs étourdissent toujours |
| Danseur de lames | directionnelle | Lames orbitales | fragile mais mortel : PV max réduits, +2 % de dégâts par ennemi au contact (jusqu'à +30 %), épines (renvoie des dégâts aux ennemis qui le touchent) |
| Sapeuse | zone | Mines | ses mines se rechargent deux fois plus vite à l'arrêt |
| Opérateur | visée proche | Drones | flotte à composer : à chaque niveau de Drones, il choisit entre +1 drone et améliorer un de ses drones (3 niveaux d'amélioration par drone) |
Pas de capacité active.
- Opérateur : quand la carte « Drones » sort au tirage, il choisit « +1 drone » ou « Améliorer un drone », puis le drone à améliorer.
  - 6 drones au maximum ; 3 niveaux d'amélioration par drone.
  - Les améliorations portent sur : dégâts, type d'arme, cadence, effet d'état. Valeurs et liste des types d'arme à chiffrer.
  - Ultime Essaim chez l'Opérateur : débloque un niveau d'amélioration supplémentaire pour tous les drones (plafond 3 → 4) ; il ne porte pas les drones au maximum, pour ne pas avantager ceux qui ont surtout ajouté des drones.

### Objets permanents
- Trouvés dans les coffres à objets (zones complémentaires, portes secrètes, certains boss). Chacun n'existe qu'à un endroit : pas de doublons.
- Raretés : rare ou légendaire uniquement. Environ vingt objets, dont 5 ou 6 légendaires ; répartition par niveau à décider avec la campagne.
- 3 emplacements par perso ; un objet se déplace librement d'un perso à l'autre (équipé sur un seul à la fois).
- Effets : ils changent une règle (ex. Égide fêlée : annule un coup toutes les 20 s ; Seconde peau, légendaire : une fois par partie, revient à 50 % de PV au lieu de mourir).
- Liste arrêtée le 18/12/2026 (21 objets : 15 rares, 6 légendaires), un emplacement chacun :
| Niveau | Où | Objet | Rareté | Effet |
|---|---|---|---|---|
| 1 Village | zone complémentaire | Égide fêlée | rare | annule un coup toutes les 20 s |
| 2 Grande ville | zone complémentaire | Aimant de fer-noir | rare | aspire toutes les gemmes de l'écran toutes les 30 s |
| 2 Grande ville | dernier lieutenant | Médaille du lieutenant | rare | +25 % de dégâts contre élites et mini-boss |
| 3 Fonderie | zone complémentaire | Gantelet de forge | rare | +2 d'armure |
| 3 Fonderie | boss (mage noir) | Charbon ardent | rare | la brûlure dure deux fois plus longtemps |
| La Faille | niveau caché | Œil du chasseur | légendaire | la marque double les dégâts reçus |
| 4 Col | zone complémentaire | Bottes du col | rare | +10 % de vitesse, insensible aux ralentissements |
| 5 Morgoroth | zone complémentaire | Étendard du Morgoroth | rare | un soldat allié t'accompagne dans chaque niveau |
| 6 Cathédrale | boss (démon monstrueux) | Seconde peau | légendaire | une fois par partie, revient à 50 % de PV au lieu de mourir |
| 7 Labyrinthe | zone complémentaire | Boussole tordue | rare | la minimap montre dès le départ coffres et portes secrètes du niveau |
| 8 Église noire | zone complémentaire | Chapelet noir | rare | tuer une élite rend 10 PV |
| 9 Église assiégée | fin du siège | Cloche d'alarme | rare | toutes les 45 s, une onde repousse les ennemis proches |
| 10 Capitale | zone complémentaire | Carquois sans fond | rare | +1 projectile pour les armes de visée et sniper |
| 11 Vers le cœur | zone complémentaire | Sceau du bûcher | légendaire | les ennemis qui meurent en brûlant propagent la brûlure |
| 11 Vers le cœur | zone complémentaire | Cœur de givre | rare | les ennemis gelés se brisent en éclats |
| 12 Cœur de la terre | boss (diable) | Pacte infernal | légendaire | +40 % de dégâts, −25 % de PV max |
| 13 Prison | zone complémentaire | Poings de pierre | rare | les armes directionnelles étourdissent brièvement |
| 14 Château | zone complémentaire | Plume d'ange | rare | les gemmes valent 20 % de plus |
| 14 Château | zone complémentaire | Miroir d'épines | rare | renvoie 5 dégâts à chaque ennemi qui te touche |
| La Brèche céleste | niveau caché | Auréole brisée | légendaire | l'arme de départ garde l'effet de l'arme angélique (dégâts ×1,5, halo) dans tous les niveaux |
| 15 Trône | récompense de fin de campagne | Couronne déchue | légendaire | niveau de personnage plafonné à 200 au lieu de 100, plafond de chaque caractéristique 15 → 20 (voir Progression permanente) |
- Coffres ordinaires : bonus de partie seulement (niveau d'arme, soin). Distinction visuelle nette :
| Coffre | Apparence | Minimap |
|---|---|---|
| ordinaire | petit coffre en bois brun | non affiché |
| rare | métal bleu, halo pulsant | affiché une fois aperçu |
| légendaire | doré, colonne de lumière visible de loin | affiché une fois aperçu |

### Contrôle et interface
- Joystick seul. À l'arrêt, les armes directionnelles s'orientent vers le plus gros paquet proche.
- Flèche vers l'objectif du niveau.
- Minimap d'environ 80 × 80 px : murs en schéma, joueur, objectif, portails, boss, élites et mini-boss ; pas les ennemis ordinaires.
- Écarté : deux allures, capacité active, relance et bannissement des choix de niveau, conversion des doublons.

## Équilibrage
### v5, niveau 15 « Salle du trône », fins et Couronne déchue, mesures du 19/12/2026
Salle à colonnes de 40 × 44 cases (`outils/breche_cartes/trone.py`). L'Ange Suprême, colosse à trois phases : ailes (comme les bras), tête, cœur. Le cœur reste protégé tant que les ailes **et** la tête tiennent. Phase 2 (ailes tombées) : 2 s d'invulnérabilité, onde, six zones de feu sacré, tir en cercle, attaques 1,4 fois plus rapides. Phase 3 (tête tombée) : 2 s d'invulnérabilité, onde, le cœur frappe en trois lignes toutes les 3,2 s et appelle 8 renforts au lieu de 5, attaques 1,6 fois plus rapides. Renforts célestes toutes les 30 s. Arme de départ angélique.
Robot de campagne, Veilleur.
| Points de perso | Parties | Victoires | Durée d'une victoire |
|---|---|---|---|
| 70 | 24 | 21 % (5/24), marge ±20 points | 1:36 à 2:54 |
| 90 | 12 | 67 % (8/12), marge ±27 points | 1:29 à 1:48 |
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Membres | ailes 900, tête 1 200, cœur 1 600 (×1,6) | |
| Ennemis | PV ×1,6, dégâts ×1,2 ; flux 1 → 3 ; 8 % de spéciaux (séraphins, arbalétriers, templiers) | avec 15 % de spéciaux et dégâts ×1,3 : 25 % à 70 points |
| Fins | chez les hommes : +20 PV max et +2 d'armure, cape ; comme démon : +15 % de dégâts, cornes et teinte rouge ; comme ange : +0,8 PV/s et +10 % de vitesse, ailes et teinte bleue | valeurs du cahier |
| Couronne déchue | donnée avec la fin, à chaque personnage qui finit la campagne : niveau maximal 200 au lieu de 100, plafond de chaque caractéristique +5 ; dessinée sur le personnage (or, rouge ou blanche selon la fin) | |

### v5, niveau 14 « Le château » et La Brèche céleste, mesures du 19/12/2026
Le château : îlots de pierre dans les nuages (46 × 84 cases, `outils/breche_cartes/chateau.py`), reliés par des ponts de 2 cases au-dessus du vide (infranchissable). Départ au sud, porte de la salle du trône au nord. Quatre sceaux célestes, un sur chacun des îlots latéraux, ferment la porte ; ils font apparaître des anges tant qu'ils tiennent. Deux îlots à l'écart fermés par des décombres (Miroir d'épines, Plume d'ange), douze coffres ordinaires, un groupe posté par îlot, une salle secrète derrière un mur fissuré qui ouvre La Brèche céleste. L'arme de départ est angélique dès le début.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 65 (après les niveaux 1 à 13) | 79 % (19/24) | médiane 1:31 (1:14 à 1:56) | arbalétriers (3), anges (2) |
| Essai | Résultat |
|---|---|
| porte toujours ouverte | 100 % en 0:22 : on file tout droit à la porte |
| sceaux de 700 PV, flux 2 → 6, ennemis ×1,7 / ×1,55 | 12 % |
| Valeur | Réglage (proposition) |
|---|---|
| Sceau céleste | 500 PV ×1,5 ; 3 anges toutes les 4 s quand on est à moins de 750 px (20 % de gardiens) |
| Templier | 45 PV, vitesse 70 → 82, 8 dégâts au contact |
| Arbalétrier | 28 PV, tire de loin (10 dégâts toutes les 2,8 s, carreau rapide) |
| Ennemis | PV ×1,5, dégâts ×1,35 ; flux 1,5 → 4,5 ; diablotins remplacés par des anges, brutes par des gardiens ; spéciaux : séraphins, arbalétriers, templiers |
| Miroir d'épines | renvoie 5 dégâts à chaque contact qui blesse |
| Plume d'ange | gemmes +20 % |

La Brèche céleste (niveau caché, ouvert par la salle secrète du niveau 14, joué depuis l'écran Campagne) : La Brèche en version anges. Les démons y sont remplacés par des anges, des gardiens, des séraphins et des templiers ; boss : l'Archange. Gagné une fois : Auréole brisée.
| Points de perso | La Faille (référence) | La Brèche céleste |
|---|---|---|
| 99 (12 parties) | 50 % | 50 % (PV ×2,6, dégâts ×1,6) ; à PV ×3,4, dégâts ×2,6, comme La Faille : 0 % (les anges frappent deux fois plus fort que les diablotins) |

### v5, niveau 13 « Prison angélique », mesures du 19/12/2026
Labyrinthe de 13 × 17 cellules (53 × 69 cases, `outils/breche_cartes/prison.py`). Trois étapes : 1) le héros est dans sa cellule, aux poings, sans aucun ennemi ; il pousse le mur fissuré (la brèche) ; 2) les anges arrivent, il faut rejoindre l'armurerie au milieu du labyrinthe (l'arme angélique : l'arme de départ du personnage, dégâts ×1,5, halo bleu) ; 3) casser les huit cages des culs-de-sac : chaque cage libère deux alliés, un démon et un humain. Victoire quand toutes les cages sont cassées. Poings de pierre derrière des décombres.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 60 (après les niveaux 1 à 12) | 58 % (14/24) | médiane 1:50 (1:29 à 2:24) | séraphins (5), anges (5) |
Le robot sort de sa cellule en 2 s et atteint l'arme en 15 s : il connaît la brèche et le chemin. Un joueur cherchera plus longtemps (le cahier prévoyait environ 30 s).
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Ange | 14 PV, vitesse 92 → 112, 4 dégâts au contact | ennemi de base du flux |
| Séraphin | 30 PV, tire à distance (9 dégâts toutes les 2,4 s), 15 % du flux | |
| Gardien céleste | 90 PV, 12 dégâts, 8 % du flux après 1:00 | remplace la brute |
| Cage | 120 PV ×1,6 ; deux alliés (70 PV, 16 dégâts) | |
| Poings | 8 dégâts toutes les 0,45 s, portée 44 ; aucun choix d'arme tant qu'on est aux poings (seulement des passifs) | |
| Mur de la cellule | 80 PV ; poussé : 30 PV/s ; aucun ennemi n'apparaît tant qu'il tient | |
| Ennemis | PV ×1,6, dégâts ×1,5 ; flux 1,5 → 4 ennemis/s | à ×1,7 / ×1,55 et flux 1,8 → 4,5 : 17 % ; à ×2 / ×1,8 : 0 % |
| Poings de pierre | la Grande lame, les Lames orbitales et les poings étourdissent 0,3 s | |

### v5, niveau 12 « Le cœur de la Terre », mesures du 19/12/2026
Caverne ronde de 40 × 44 cases (`outils/breche_cartes/coeur_terre.py`), quatre piliers ; le Diable, colosse à membres, occupe le haut (deux bras, tête, cœur protégé tant que les bras vivent). Le combat commence dès l'arrivée.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 55 (après les niveaux 1 à 11) | 67 % (16/24) | médiane 1:44 (1:25 à 2:03) | le Diable (4), cracheurs (2), chargeur, diablotin |
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Membres | bras 800, tête 1 000, cœur 1 500 (×1,6) | à 520 / 650 / 950 : combat de 1:00 ; à 1 000 / 1 300 / 1 900 : 12 % de victoires |
| Attaques | coups des bras toutes les 4,2 s (20 dégâts, en ligne) ; tête : 9 orbes de 6 dégâts toutes les 4 s ; cœur : 1 brute et 5 diablotins toutes les 5 s | |
| Seconde phase | quand les deux bras tombent : 2 s d'invulnérabilité, onde qui repousse les ennemis, six mares de lave apparaissent, la tête tire en cercle (12 orbes), attaques 1,5 fois plus rapides | |
| Hordes | toutes les 35 s depuis le réveil, de tous côtés : brutes, chargeurs, scindeurs, cuirassés, brutes, boutefeux, chargeurs | |
| Ennemis | PV ×1,6, dégâts ×1,3 ; flux 1 → 3 ennemis/s | dégâts ×1,55 : 21 % |
| Pacte infernal | +40 % de dégâts, −25 % de PV max | |

### v5, niveau 11 « Vers le cœur de la Terre », mesures du 19/12/2026
Galerie de 30 × 300 cases (12 000 px de haut, `outils/breche_cartes/vers_le_coeur.py`) : elle serpente vers le nord, avec un goulet toutes les 22 cases, une rivière de lave toutes les 24 cases franchie par un pont de 3 cases, des éboulis et des mares de lave. Un groupe posté par goulet (10 diablotins, 3 brutes, 3 spéciaux, qui attendent qu'on approche à 380 px), une embuscade à une rivière sur deux, deux niches fermées par des décombres (Cœur de givre, puis Sceau du bûcher). Le cœur de la Terre (sortie visible, flèche) est tout en haut.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 50 (après les niveaux 1 à 10) | 67 % (16/24) | médiane 1:52 (1:45 à 2:09) | diablotins (4), brutes (2), élites (2) |
| Essai | Résultat |
|---|---|
| galerie de 110 cases | 100 % en 0:30 : le robot traverse en courant |
| 300 cases, sans groupes postés | 100 % en 1:25 |
| ponts de 2 cases, lave près des ponts | 33 % : le robot reste coincé sur la lave |
| Ennemis | PV ×1,6, dégâts ×1,55 ; flux 3 → 8 ennemis/s, 75 % venant du nord ; élites à 0:50, 1:50, 2:50, 3:50 |
| Sceau du bûcher | un ennemi qui meurt en brûlant enflamme les ennemis à 80 px (même force de brûlure) |
| Cœur de givre | sans effet : aucune arme ne gèle encore |

### Correctifs du moteur (version 16) et nouvelles mesures
- Grille spatiale : elle ne couvrait que 2 400 px. Au-delà, armes de zone, séparation des ennemis et objets à effet de zone ne trouvaient aucun ennemi (niveaux 7, 8 et 11, dans leur partie haute). Elle couvre maintenant toute la carte.
- Séparation des ennemis : dans une pile d'ennemis, la poussée était calculée sur une distance périmée et s'emballait (ennemis projetés à des milliards de pixels, puis jeu figé). Corrigé.
Mêmes graines qu'avant, 24 parties, marge ±20 points :
| Niveau | Points | Avant | Après | Décision |
|---|---|---|---|---|
| 4 | 15 | 92 % | 88 % | |
| 5 | 20 | 54 % | 88 % | dégâts des ennemis ×1,3 → ×1,5 : 54 % |
| 6 | 25 | 75 % | 92 % | à surveiller |
| 7 | 30 | 75 % | 83 % | |
| 8 | 35 | 58 % | 54 % | |
| 9 | 40 | 75 % | 83 % | |
| 10 | 45 | 79 % | 83 % | |

### v5, niveau 10 « La capitale », mesures du 19/12/2026
Ville en ruine de 52 × 60 cases (`outils/breche_cartes/capitale.py`) : rues et grandes places, ruelles de 2 cases, palais au nord, cour fermée par des décombres (Carquois sans fond).
Objectif : abattre sept élites postées (3 traits chacune, ce niveau étant au-delà du 9). Une élite postée attend qu'on approche à 420 px (ou qu'on la touche) ; quatre diablotins postés autour d'elle. Un léger flux de diablotins (1,5 → 3 par seconde, 4 % de brutes) nourrit l'XP de la partie et s'arrête avec la dernière élite.
Robot de campagne (il prend plus de risques contre la cible de l'objectif tant qu'il a plus de 40 % de PV), Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 45 (après les niveaux 1 à 9) | 79 % (19/24) | médiane 3:00 (1:49 à 6:17) | élites (4), diablotin |
| Essai | Résultat | Décision |
|---|---|---|
| dix élites, sans aucun autre démon | joueur bloqué au niveau 1 : une élite régénérante et blindée ne descend plus ; 2 victoires sur 8 | flux de diablotins et escorte |
| dix élites, flux, dégâts ×1,45 | 71 %, médiane 4:00 | trop long pour un « niveau court » : sept élites |
| Ennemis | PV ×1,3, dégâts ×1,45 | |

### v5, niveau 9 « L'église noire, assiégée », mesures du 19/12/2026
Nef de l'église noire en grand (40 × 50 cases) : deux rangées de piliers, bancs cassables, autel au fond, quatre coffres aux coins. Carte : `outils/breche_cartes/eglise_assiegee.py`.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires (tenir 4:00) | Niveau du joueur à la fin | Causes de défaite |
|---|---|---|---|
| 40 (après les niveaux 1 à 8) | 75 % (18/24) | 29 | élites (3), cracheurs (3) |
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Durée | tenir 4:00 | |
| Ennemis | PV ×1,65, dégâts ×1,45 ; flux 3 → 9 ennemis/s ; élites à 1:00, 2:00, 2:50, 3:30 | à ×1,25 / ×1,3 et 2,5 → 7 ennemis/s : 96 % de victoires ; à ×1,5 / ×1,4 : 88 % |
| Vagues | toutes les 30 s, de tous côtés : brutes, chargeurs, cuirassés, scindeurs, brutes, boutefeux, cuirassés | |
| Cloche d'alarme | donnée à la fin du siège ; toutes les 45 s, onde de 220 px qui repousse les ennemis (poussée 520, divisée par leur masse) | |

### v5, niveau 8 « L'église noire », mesures du 19/12/2026
Église en labyrinthe de 13 × 17 cellules (53 × 69 cases) : nef centrale du porche à l'autel, couloirs de part et d'autre, six chapelles de 7 × 7 cases à piliers (un prêtre démoniaque chacune), sacristie fermée par des décombres au fond (Chapelet noir), coffres dans des culs-de-sac. Carte : `outils/breche_cartes/eglise_noire.py`.
Robot de campagne, Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 35 (après les niveaux 1 à 7) | 58 % (14/24) | médiane 2:51 (2:12 à 4:26) | prêtres (4), diablotins (5), brute |
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Prêtre démoniaque | 320 PV ×1,2 ; garde ses distances (recule sous 220 px), reste dans sa chapelle (420 px) ; salve de 3 orbes (4 dégâts) toutes les 3,5 s ; 3 diablotins toutes les 8 s ; 2 diablotins d'escorte | à 450 PV, salves de 5 orbes à 5 dégâts : 0 victoire sur 4 |
| Ennemis | PV ×1,2, dégâts ×1,25 ; flux 1,5 → 4 ennemis/s ; spéciaux : chargeurs, scindeurs, boutefeux ; élites à 1:30, 2:40, 3:50 | avec les cracheurs dans les couloirs : 19 % (3/16) ; sans : 62 % |
| Chapelet noir | abattre une élite rend 10 PV | |

### v5, niveau 7 « Labyrinthe démoniaque », mesures du 19/12/2026
Labyrinthe de 13 × 19 cellules (53 × 77 cases, 2120 × 3080 px) : couloirs de 3 cases, 22 boucles en plus d'un labyrinthe parfait (plusieurs chemins), mares de lave aux carrefours. Carte générée par `outils/breche_cartes/labyrinthe.py` (graine fixe). Cinq culs-de-sac finissent sur un mur fissuré : la sortie (le plus lointain du tiers haut), la Boussole tordue, trois coffres ordinaires ; une embuscade attend devant chacun.
Robot explorateur (il voit à 6 cases, pousse tout mur fissuré aperçu, sinon va vers la case inconnue la plus proche ; il ne sait pas où est la sortie), Veilleur, 24 parties, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 30 (après les niveaux 1 à 6) | 75 % (18/24) | médiane 1:18 (1:14 à 2:28) | brutes (2), lave, chargeur, diablotins, élite |
| Valeur | Réglage (proposition) | Raison |
|---|---|---|
| Ennemis | PV ×1,2, dégâts ×1,3 ; flux 1,5 → 4,5 ennemis/s sur 3:00 ; élites à 1:00, 2:10, 3:20 | |
| Mur fissuré | 80 PV ; se casse aux armes ou en le poussant (40 PV/s) | sans arme de zone ou directionnelle, la sortie serait inaccessible |
| Lave | 5 PV toutes les 0,5 s, comme le métal en fusion | |
| Taille | 13 × 19 cellules | 11 × 13 : sortie trouvée en 0:40 ; 15 × 25 : simulations trop lentes et parties de plus de 3:00 |
Écart : un joueur ne fouille pas aussi méthodiquement que le robot ; la durée réelle sera sans doute plus longue. À juger en jeu.

### v5, lot des effets (version 11), mesures du 19/12/2026
États sur les ennemis, sixième arme de visée lointaine (Rayon), élites à traits, ralentissement du joueur. Robot de campagne ou robot classique, Veilleur.
| Valeur | Réglage (proposition) | Effet voulu |
|---|---|---|
| Brûlure | 50 % des dégâts du coup qui l'allume, répartis sur 2 s (un tic toutes les 0,5 s) ; Charbon ardent : 4 s | dégâts qui continuent après le passage |
| Étourdissement | Arc électrique : 35 % de chances par éclair (toujours avec la Foudroyeuse), 0,5 s ; un ennemi étourdi ne bouge pas et ne blesse pas au contact | répit bref |
| Marque | posée par le Rayon, dure 3 s : +30 % de dégâts reçus de toutes les sources ; Œil du chasseur : ×2 | concentrer le feu sur les gros |
| Rayon | faisceau continu sur l'ennemi qui a le plus de PV (le boss en priorité) : 30 → 60 dégâts/s, portée 340 → 420, 1 → 2 faisceaux ; ultime « Jugement » : 110 dégâts/s, portée 520, 3 faisceaux | arme de visée lointaine |
| Élites à traits | 1 trait aux niveaux 1 à 3 de la campagne et sur La Brèche ; 2 aux niveaux 4 à 9 et sur La Fonderie ; 3 au-delà et sur L'Abîme | élites qui demandent une réponse différente |
| Traits | rapide (vitesse ×1,5) ; blindé (−8 par coup) ; bouclier (réduit de moitié les dégâts reçus par les démons à 100 px) ; explosif (mèche de 0,7 s à sa mort, 22 dégâts à 85 px) ; régénérant (3 % des PV/s) ; invocateur (4 diablotins toutes les 6 s) ; enragé (vitesse et dégâts ×1,5 sous 50 % de PV) ; aura de gel (ralentit le joueur de 35 % à 150 px) ; vampirique (rend 15 % de ses PV quand il touche) | |
| Bottes du col | le joueur ne peut plus être ralenti (en plus des +10 % de vitesse) | |
| Niveau 4 « Le col » | élites déplacées à 1:50 et 2:20, 8 % de brutes au lieu de 10 % | avec 2 traits, les élites de 1:30 et 2:10 faisaient tomber la victoire à 54 % (13/24) |
Mesures (marge ±20 points sur 24 parties, ±14 sur 48) :
| Situation | Avant (v10) | Après (v11) |
|---|---|---|
| La Brèche, 0 point, 48 parties | 50 % (24/48) | 58 % (28/48) ; le Rayon pris dans 22 parties sur 48 |
| La Fonderie, 30 points, 24 parties | 17 % (4/24) | 17 % (4/24) ; défaites par les brutes 13 fois sur 20 |
| Niveau 4, 15 points, 24 parties | 79 % (19/24) | 92 % (22/24) |
| Niveau 5, 20 points, 24 parties | 67 % (16/24) | 54 % (13/24) ; élites 4 défaites, cuirassés 4 |
| Niveau 6, 25 points, 24 parties | 92 % (11/12) | 75 % (18/24) ; orbes du colosse 3, diablotins 3 |
Aucun écart ne dépasse la marge. Non codés dans ce lot : le gel sur les ennemis (aucune arme de givre n'existe encore), la Ténacité, les objets des niveaux 11 et 13.
### v5, niveau 6 « La cathédrale », mesures du 18/12/2026
Nef de 30 × 58 cases (1200 × 2320) : allée centrale, piliers, rangées de bancs cassables, deux chapelles (coffres ordinaires), deux portails ; le démon colossal occupe le haut. Robot de campagne (il évite les bandes rouges), Veilleur.
| Points de perso | Victoires | Durée d'une victoire | Combat contre le colosse |
|---|---|---|---|
| 25 (après les niveaux 1 à 5) | 92 % (11/12) | médiane 1:17 | médiane 1:05 |
| Valeur | Réglage | Raison |
|---|---|---|
| PV des membres | bras 220, tête 300, cœur 400 (×1,1) | à 700/900/1 100 : 0 victoire sur 8 ; à 450/600/700 : combats de 1:50 |
| Éveil | à 12 cases du colosse | à 20 cases, le combat commençait au niveau 5 du joueur |
| Flux | 1,4 → 4,2 ennemis/s, ×0,7 venant du nord, ×0,6 pendant le combat | à 1,5 → 4,5 sans réduction : 1 victoire sur 8 |
| Dégâts | ennemis ×1,3 ; coup en ligne 22 ; orbes de la tête 7 | à ×1,1 et 18/6 : 100 % de victoires |
Écart : le robot gagne encore souvent (92 %) ; à rendre plus dur si le ressenti en jeu va dans le même sens.

### v5, niveau 5 « Champs du Morgoroth », mesures du 18/12/2026
Champs de 56 × 56 cases (2240 × 2240) : neuf îlots séparés par des rivières (l'eau bloque le passage mais pas les tirs), reliés par des gués de 3 cases. Enclos de haies au nord-est, entrée par des décombres (Étendard du Morgoroth). Robot de campagne, Veilleur, 24 parties par ligne, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Causes de défaite |
|---|---|---|---|
| 20 (après les niveaux 1 à 4) | 67 % (16/24) | médiane 2:26 (1:56 à 3:41) | élites (3), cuirassés (3) |
| 35 | 96 % (23/24) | médiane 2:16 | cuirassé (1) |
| Valeur | Réglage | Raison |
|---|---|---|
| Ennemis | PV et dégâts ×1,3 ; élites à 0:50, 1:40, 2:30 | à ×1 avec 2 élites : 96 % de victoires, les alliés faisaient tout ; à ×1,5 : 30 % |
| Portails | 600 PV, 3 démons toutes les 3 s (20 % de brutes) | à 300 PV et 2 démons : niveau gagné en 1 minute |
| Flux | 1,5 → 4 ennemis/s tant qu'il reste un portail | sans flux, le niveau était vide |

### v5, niveau 4 « Le col », mesures du 18/12/2026
Couloir enneigé de 26 × 60 cases (1040 × 2400) qui serpente vers le nord, avec trois goulets ; niche latérale fermée par des décombres (Bottes du col). Robot de campagne, Veilleur, 24 parties par ligne, marge ±20 points.
| Points de perso | Victoires (tenir 2:30) | Niveau du joueur à la fin | Causes de défaite |
|---|---|---|---|
| 15 (après les niveaux 1 à 3) | 79 % (19/24) | 16 | élites (4), cracheur (1) |
| 30 | 96 % (23/24) | 21 | cracheur (1) |
| Valeur | Réglage | Raison |
|---|---|---|
| Flux | 2 → 6 ennemis/s sur 2:30, ×0,75 venant du nord | « face à l'armée » |
| Élites | à 1:30 et 2:10 | à 1:00 et 1:50 : 50 % de victoires, l'élite de 1:00 tuait le joueur |
| Spéciaux | 8 % (chargeurs, scindeurs, cracheurs) | |

### v5, lot 3 — niveau 3 « La Fonderie », mesures du 18/12/2026
Carte de 48 × 60 cases (1920 × 2400) : six îlots en enfilade sur une mer de métal en fusion, reliés par des passerelles de 2 cases ; chemin départ → boss de 132 cases par les passerelles (on peut couper par le métal, en le payant). Îlot complémentaire fermé par des décombres (Gantelet de forge). Chambre secrète dans l'îlot ouest, derrière un mur fissuré (La Faille). Le maître des forges donne le Charbon ardent.
Robot de campagne (il évite le métal), Veilleur, 24 parties par ligne, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Combat de boss | Niveau du joueur |
|---|---|---|---|---|
| 10 (après les niveaux 1 et 2) | 79 % (19/24) | médiane 1:25 (1:04 à 2:34) | médiane 58 s | 5 |
| 25 | 71 % (17/24) | médiane 1:14 (0:55 à 1:56) | médiane 43 s | 4 à 5 |
Valeurs retenues (hypothèses, réglées sur mesure) :
| Valeur | Réglage | Raison |
|---|---|---|
| PV du maître des forges | 11 % du colosse (1 100) | le joueur l'atteint vers 0:25, niveau 3 à 5 ; à 35 % : 0 victoire sur 8 ; à 14 % : combats de 60 à 100 s |
| Recul du mage | aucun (il avance) | en gardant 230 px, il fuyait l'épée : 1 victoire sur 8, combats de 90 s |
| Dégâts de contact du mage | 15 (colosse : 25) | |
| Flux | comme les niveaux 1 et 2, ×0,6 pendant le combat | |
| Embuscades | entrer sur l'îlot est (3 cuirassés), ouest (6 boutefeux), nord-ouest (4 cracheurs) | |
| Carte | îlots en enfilade | première version avec deux chemins courts : boss atteint en 15 s |
Écart : comme les niveaux 1 et 2, le niveau se gagne en 1 à 2 minutes ; le combat de boss en fait la moitié.

### v5, lot 2 — niveau 2 « Grande ville », mesures du 18/12/2026
Carte de 56 × 56 cases (2240 × 2240) : rues pavées en grille, trois places (ouest, est, nord) avec chacune une église et un lieutenant, place centrale, départ au sud, cour fermée par des décombres au sud-est (coffre bleu : Aimant de fer-noir). Le dernier lieutenant abattu donne la Médaille du lieutenant. Victoire : tous les lieutenants abattus. Défaite : les trois églises détruites, ou la mort.
Robot de campagne (il ignore les églises : il fonce sur le lieutenant le plus proche), Veilleur, 24 parties par ligne, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Défaites par les églises |
|---|---|---|---|
| 5 (après le niveau 1) | 67 % (16/24) | médiane 1:50 (1:29 à 2:20) | 3 sur 8 |
| 20 | 92 % (22/24) | médiane 1:53 (1:20 à 2:37) | 1 sur 2 |
Valeurs retenues (hypothèses, réglées sur mesure) :
| Valeur | Réglage | Raison |
|---|---|---|
| Flux | comme le niveau 1 (1,2 → 4,5 ennemis/s) ; 20 % du flux marche sur l'église la plus proche et la frappe au contact, sauf si le joueur passe à moins de 160 px | à 35 % et 600 PV, les églises tombaient avant la 2e minute |
| Églises | 1 800 PV chacune | à 1 200 PV : 42 % de victoires à 5 points, la moitié des défaites par les églises |
| Lieutenants | 400 PV, escorte de 3 diablotins, salve de 3 orbes (4 dégâts) toutes les 4,5 s, 3 diablotins toutes les 7 s | à 900 PV et 5 orbes de 9 dégâts : 0 victoire sur 8, le joueur meurt sur le premier lieutenant |
| Embuscades | entrer sur une place : 6 scindeurs (ouest), 4 chargeurs (est), 5 brutes (nord) | |
| Gemmes | ×1,5 (comme le niveau 1) | |
Les orbes des lieutenants sont orange (vertes : cracheurs) et s'arrêtent sur les murs, comme toutes les orbes en campagne.

### v5, lot 1 — niveau 1 « Village attaqué », mesures du 18/12/2026
Carte de 32 × 54 cases de 40 px (1280 × 2160). 4 portails, grand portail au nord, départ au sud. Robot de campagne : essaie 16 directions et garde la plus sûre (murs, ennemis), tiré vers l'objectif par le chemin le plus court. Veilleur, 24 parties par ligne, marge ±20 points.
| Points de perso | Victoires | Durée d'une victoire | Combat de boss | Niveau du joueur au boss |
|---|---|---|---|---|
| 0 | 63 % (15/24) | médiane 2:30 (1:45 à 3:46) | 47 s | 11 |
| 20 | 92 % (22/24) | médiane 1:55 (1:30 à 3:33) | 44 s | 11 |
Valeurs retenues (hypothèses, réglées sur mesure) :
| Valeur | Réglage | Raison |
|---|---|---|
| Flux continu | 1,2 → 4,5 ennemis/s sur 5 min ; spéciaux 6 % ; brutes 8 % après 1:00 | « léger flux » du cahier |
| Portails | 250 PV ; 2 diablotins toutes les 4 s quand le joueur est à moins de 750 px, côté opposé au joueur | à 500 PV et 3 toutes les 3 s : 0 victoire sur 8, le joueur reste collé au portail |
| Embuscades (franchir une ligne) | 30 diablotins, 6 scindeurs, 4 brutes, 3 chargeurs | à 8 brutes et 6 chargeurs, mort sur l'embuscade |
| Élites | à 1:40, 3:40, 5:40 | |
| Gemmes | ×1,5 dans ce niveau | moins d'ennemis qu'en arène : sans ça, le joueur arrive au boss niveau 8 et perd |
| Démon du portail | 30 % des PV du colosse, salves de 8 orbes, invoque 12 diablotins | à 60 % : combats de plus de 60 s perdus |
| Décombres | 80 PV (cassés en 4,5 s par l'épée de départ) | |
Écart avec le cahier : une partie gagnée dure 2 à 4 minutes, plus court que les 5 minutes du mode classique (pas de cible écrite pour les niveaux de campagne).

### v4 — mesures du 13/12/2026
24 parties simulées par ligne, même robot qu'en v2, Veilleur, armes de base seulement, sans bonus de quête. Marge ±20 points.
| Niveau | Points / plafond | Victoires | Morts avant 4:00 | Combat de boss |
|---|---|---|---|---|
| La Brèche | 0 / 5 | 71 % | 13 % | 38 s |
| La Brèche | 40 / 5 | 100 % | 0 % | 32 s |
| La Fonderie | 40 / 5 | 25 % | 25 % | 72 s |
| La Fonderie | 60 / 10 | 58 % | 13 % | 66 s |
| L'Abîme | 99 / 15 | 88 % | 13 % | 57 s |
| La Faille | 99 / 15 | 38 % | 33 % | 62 s |
Avec les plafonds, La Fonderie ne devient confortable qu'après une ou deux quêtes de plafond : c'est voulu. Réglages faits sur mesure : boutefeu (explosait au contact et à sa mort, 14 dégâts → mèche de 0,7 s, 10 dégâts, pas d'explosion s'il est tué ; La Fonderie tombait à 0 % de victoires), chargeur (12 → 8 dégâts, élan 0,6 → 0,8 s, vitesse 380 → 300 ; 38 % sur La Brèche au lieu de 67 %), cuirassé (14 → 10 dégâts au contact).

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
- 18/12/2026 — v5 : feu vert pour enchaîner les niveaux jusqu'aux enfers (niveaux 4, 5 et 6).
- 18/12/2026 — v5 : les objets permanents équipés agissent dans tous les modes (campagne, mode libre, mode classique, niveau caché), conformément au cahier (« communs à la campagne et au mode libre »).
- 18/12/2026 — v5 : le niveau 1 reste tel quel, court (2 à 4 minutes).
- 18/12/2026 — v5 (conception) : 12 caractéristiques (ajout d'Armure, Maîtrise des états, Précision, Ténacité), plafond 15, 20 avec la Couronne déchue.
- 18/12/2026 — v5 (conception) : Armure devient une caractéristique permanente ; on cherche deux caractéristiques de plus plutôt que des plafonds à 20.
- 18/12/2026 — v5 (conception) : la Couronne déchue devient la récompense obligatoire de fin de campagne (une par personnage, emplacement à part, apparence selon la fin) : niveau 200 et plafonds de rang à 25.
- 18/12/2026 — v5 (conception) : caractéristiques montables jusqu'au rang 20 dès le début ; niveau de personnage plafonné à 100 ; un objet légendaire permet d'aller au niveau 200.
- 18/12/2026 — v5 (conception) : ton des textes validé ; liste des 21 objets permanents validée.
- 18/12/2026 — v5 (conception) : arme angélique gardée pour les niveaux 14-15 ; mage du niveau 4 intouchable (s'en approcher déclenche un afflux de démons) ; niveau caché « La Brèche céleste » ; quêtes mises de côté pour refonte complète.
- 18/12/2026 — v5 (conception) : campagne de 15 niveaux arrêtée (histoire, objectifs, boss, cinématiques en images fixes, alliés, structures à défendre, phase sans arme courte, fins par personnage, hardcore après une première victoire, mode libre par niveau réussi, perso commun à la campagne et au mode libre, chaque niveau repart de zéro).
- 18/12/2026 — v5 (conception) : Opérateur — à chaque niveau de Drones, choix entre +1 drone et améliorer un drone ; 6 drones au plus, 3 niveaux d'amélioration (dégâts, type d'arme, cadence, effet d'état) ; l'Essaim débloque un niveau d'amélioration de plus pour tous les drones.
- 18/12/2026 — v5 (conception) : campagne de 15 niveaux (5 types × 3) avec niveaux cachés ; un objectif par niveau ; portails à détruire ; vagues écrites + flux + déclencheurs ; comportements d'ennemis variés et élites à traits ; boss à phases croissantes et boss colossaux à membres ; 4 familles d'armes, 12 armes, 4 états, variantes facultatives, ultime conditionnée par l'évolution ; armure ; affinités et traits renforcés ; objets permanents rares et légendaires, 3 emplacements déplaçables ; orientation automatique, flèche d'objectif et minimap.
- 13/12/2026 — v4 : 8 nouveaux ennemis, chaque carte a son bestiaire. Quêtes : 3 tirées au sort sur un tableau, une seule active choisie avant la partie, et seule elle avance. Une centaine de quêtes, suivies dans un journal ; la plupart donnent de petits bonus, quelques très difficiles donnent de gros déblocages (persos, armes, ultimes, terrain caché). Caractéristiques plafonnées (5, puis 10, 15… par quête).
- 13/12/2026 — v3 : correctif de l'écran de fin après la victoire.
- 13/12/2026 — v2 : 3 niveaux au choix libre (même durée, difficulté affichée) ; 6 personnages, chacun avec une arme de départ et un trait, débloqués par objectifs ; une seule arme ultime (niveau 6) par partie, la première qui y arrive ; expérience permanente par personnage jusqu'au niveau 100, avec des choix sur l'usage des gains.
- 16/11/2026 — Survivors-like, univers original (pas de Warhammer 40K). Portrait, joystick, parties de 5 minutes pour commencer. Hordes très denses de petits démons, ennemis plus imposants, méga-boss au centre de la carte. Progression entre parties voulue, mais pas dans ce MVP.

## Questions ouvertes
- Niveau 15 et fins (propositions codées, à valider en jeu) : trois phases (ailes, puis tête, puis cœur) ; combat très difficile voulu (21 % à 70 points, 67 % à 90) ; choix de la fin proposé une seule fois par personnage, juste après la cinématique ; Couronne déchue : le cahier parle d'un plafond de caractéristique « 15 → 20 », alors que le jeu a des plafonds qui montent par quêtes de 5 à 25 : traduit en « +5 sur chaque plafond » (donc jusqu'à 30), à trancher. Le skin reste léger (cornes, ailes ou cape, couronne) dessiné par-dessus le personnage.
- Pas encore fait : le mode hardcore (ouvert après une première campagne réussie), le Cœur de givre (aucune arme ne gèle), les compagnons « Étendard » et autres effets éventuellement non chiffrés.
- Niveau 14 (propositions codées, à valider en jeu) : quatre sceaux célestes à briser pour ouvrir la porte du trône (sans eux, le niveau se traverse en 0:22) ; vide infranchissable entre les îlots ; humains au service des anges : templiers et arbalétriers. La Brèche céleste : remplacement automatique des démons par des anges, boss l'Archange (dessin nouveau, comportement du boss de La Faille). Bandeau d'objectif sur fond sombre, dans tous les niveaux, pour rester lisible sur les sols clairs.
- Niveau 13 (propositions codées, à valider en jeu) : la brèche de la cellule est un mur fissuré qu'on pousse ; aucune attaque tant qu'on est dans la cellule ; aux poings, les montées de niveau ne proposent que des passifs ; l'arme angélique est l'arme de départ du personnage avec dégâts ×1,5 et un halo bleu (pas de couleur par famille) ; deux alliés par cage (un démon, un humain) ; l'objectif est de casser toutes les cages (« tuer des anges » n'est pas un objectif chiffré) ; trois types d'anges (ange, séraphin, gardien céleste). Les humains au service des anges arrivent au niveau 14.
- Niveau 12 (propositions codées, à valider en jeu) : le Diable reprend le colosse du niveau 6 (bras, tête, cœur) avec une seconde phase quand les bras tombent (invulnérabilité de 2 s, onde, lave, tir en cercle, attaques plus rapides) ; hordes toutes les 35 s ; combat d'environ 1:45.
- Niveau 11 (propositions codées, à valider en jeu) : galerie très longue (12 000 px) plutôt qu'un obstacle à franchir, groupes postés dans les goulets, rivières de lave à ponts ; deux objets dans le niveau (Sceau du bûcher, Cœur de givre) ; le Cœur de givre est donné sans effet tant qu'aucune arme ne gèle (à décider : une arme de givre, ou un autre effet). La mini-carte d'une carte aussi haute n'est qu'un trait.
- Niveau 10 (propositions codées, à valider en jeu) : objectif « abattre les sept élites » (le reste n'a pas besoin d'être tué) ; élites postées qui attendent qu'on approche, avec quatre diablotins ; léger flux de diablotins pour l'XP, qui contredit un peu « peu de démons » mais sans lui la partie reste au niveau 1 ; Carquois sans fond : +1 projectile pour le Fusil, l'Arc électrique, les Drones et le Rayon.
- Niveau 9 (propositions codées, à valider en jeu) : tenir 4:00 dans la nef, vagues écrites toutes les 30 s venant de tous côtés, flux qui monte jusqu'à 9 ennemis/s ; les anges n'apparaissent que dans la cinématique ; la Cloche d'alarme est donnée à la victoire.
- Niveau 8 (propositions codées, à valider en jeu) : le prêtre démoniaque (comportement ci-dessus, dessin à capuche et cornes) ; une chapelle par prêtre ; pas de cracheurs dans ce niveau ; la Médaille du lieutenant compte aussi contre les prêtres.
- Niveau 7 (propositions codées, à valider en jeu) : pas de flèche tant que la sortie n'est pas découverte, la ligne d'objectif dit qu'elle est derrière un mur fissuré ; la mini-carte montre les murs mais pas les murs fissurés (sauf avec la Boussole tordue) ; un mur fissuré se casse aussi en le poussant (règle propre à ce niveau) ; cinq murs fissurés, dont un seul mène à la sortie ; une embuscade devant chacun ; mares de lave.
- Lot des effets (propositions codées en version 11, à valider en jeu) : toutes les valeurs du tableau « lot des effets » (brûlure, étourdissement, marque, Rayon, les 9 traits, nombre de traits par niveau) ; le Rayon est l'arme « visée lointaine » ajoutée à tous les tirages, pas seulement à un personnage ; le Brasier allume la brûlure, l'Arc étourdit, le Rayon marque ; les élites du niveau 4 déplacées à 1:50 et 2:20.
- Niveau 6 (propositions codées, à valider en jeu) : le démon colossal bouche le haut de la nef et s'éveille quand on arrive à 12 cases de lui. Bras (220 PV ×1,1 chacun) : coup en ligne vers le joueur, prévenu 1 s à l'avance par une bande rouge, 22 dégâts, en alternance toutes les 4,2 s (plus vite quand il ne reste qu'un bras). Tête (300 PV) : salve de 9 orbes toutes les 4 s. Cœur (400 PV) : appelle 1 brute et 5 diablotins toutes les 6 s ; protégé (bouclier bleu) tant qu'un bras vit ; le détruire fait tomber le colosse. Pas encore de balayage ni de rayon. Les bancs de la nef sont cassables ; deux portails entre les bancs alimentent la nef. Seconde peau : une fois par partie, au lieu de mourir, retour à 50 % des PV, 1,5 s d'invulnérabilité.
- Levels 3 à 6 : le robot atteint vite l'objectif ; les combats de boss durent 45 à 90 s. Ressenti à vérifier en jeu.
- Niveau 5 (propositions codées, à valider en jeu) : victoire quand les 6 portails et tous les démons sont détruits ; le flux s'arrête quand le dernier portail tombe ; 8 groupes de démons posés sur la carte au départ (16 diablotins, 3 brutes, 4 spéciaux chacun) ; 8 alliés au départ.
- Alliés (proposition codée) : 70 PV, coup de pique de 16 dégâts toutes les 0,7 s, portée de détection 380 px ; ils vont sur le démon le plus proche, sinon sur le portail le plus proche (niveau 5), sinon suivent le joueur ; les démons au contact les blessent ; ils ne touchent jamais le joueur, et le joueur ne les touche pas. Étendard du Morgoroth : un allié porte-drapeau dans chaque partie, tous modes confondus (et tout de suite quand on le ramasse).
- Niveau 4 (propositions codées, à valider en jeu) : tenir 2:30 ; l'armée arrive surtout du nord (3 ennemis sur 4 apparaissent au-dessus du joueur) ; vagues écrites à 0:20, 0:45, 1:10, 1:35 et 2:00 ; le mage noir est posé en haut du col, intouchable : à moins de 560 px, toutes les 0,8 s il fait surgir 7 diablotins et 1 brute entre lui et le joueur. Bottes du col : +10 % de vitesse ; « insensible aux ralentissements » sans effet tant qu'aucun ennemi ne ralentit le joueur (aura de gel des élites à traits).
- Niveau 3 (propositions codées, à valider en jeu) :
  - Métal en fusion : on peut le traverser, il retire 5 PV toutes les 0,5 s au joueur (sans le rendre invulnérable, l'Égide ne l'arrête pas) et 25 PV/s aux démons ; les démons le contournent par les passerelles.
  - Maître des forges : endormi sur son îlot, il s'éveille quand le joueur y pose le pied ; il avance sur le joueur, salves de 8 orbes toutes les 4,5 s, appelle 3 boutefeux toutes les 9 s. Deuxième phase à 50 % : 2 s d'invulnérabilité, onde qui repousse les démons, salves doublées, appelle 3 cuirassés.
  - Mur fissuré : 80 PV comme les décombres, dessiné comme un mur avec de fines fêlures ; la chambre derrière reste couverte tant qu'il tient (sur la carte et la mini-carte). Entrer dans la faille la découvre : La Faille devient jouable depuis l'écran Campagne, avec n'importe quel perso, sans interrompre le niveau 3. C'est l'arène « La Faille » du mode classique ; la gagner donne l'Œil du chasseur.
  - Charbon ardent et Œil du chasseur : effets actifs depuis la version 11.
- Lieutenants du niveau 2 (proposition codée, à valider en jeu) : chacun garde son quartier (rayon de 520 px), tire une salve de 3 orbes en éventail toutes les 4,5 s, appelle 3 diablotins toutes les 7 s.
- v5 — campagne : cinématiques écrites dans CINEMATIQUES.md, à relire ; bonus des trois fins proposés, à valider.
- Quêtes : mises de côté, à refondre entièrement avec les nouveaux niveaux.
- v5 — valeurs chiffrées (armure, épines, variantes, objets) : hypothèses à fixer puis mesurer.
- v4 — propositions de Claude, à valider : les 8 ennemis et leur répartition, La Faille et son boss, Mines et Drones, les 3 ultimes alternatives, Sapeuse et Opérateur, le catalogue des quêtes et les montants des récompenses.
- v4 — pas de bouton pour remplacer une quête du tableau qui ne te plaît pas : à ajouter si besoin.
- v2 — propositions de Claude, à valider : liste et traits des personnages, objectifs de déblocage, effets des ultimes, la sixième arme (Lames orbitales), les 8 caractéristiques permanentes, les boss des niveaux 2 et 3, réinitialisation gratuite des points.
- v2 — nouveaux ennemis propres à chaque carte : non inclus (même bestiaire partout).
- v2 — l'ultime est tirée au sort parmi les choix ; option : la proposer à coup sûr dès qu'une arme est au niveau 5.
- v2 — XP permanente aussi en cas d'abandon (comptée comme une défaite) : à confirmer.
- Moment du combat contre le boss : éveil à 4:00 (version actuelle), ou attaquable dès le début ?
- « Grosse épée » : prise comme arme de départ. À confirmer.
- Ce qui se passe si le boss n'est pas tué : rien pour l'instant (la partie continue). Option : enragement après 2 minutes.
- Évolutions d'armes, coffres, objets de soin au sol : non inclus, à proposer plus tard.
