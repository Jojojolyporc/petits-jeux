# Brèche — rapports de test

## 19/12/2026 — version 20 (campagne, niveau 15, fins)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne15.py` (reprise au niveau 15, « Ailes 2/2 · cœur protégé », arme angélique ; ailes détruites → seconde phase, le cœur ne prend aucun dégât tant que la tête vit, « Frappe la tête · cœur protégé » ; tête détruite → troisième phase ; cœur abattu → cinématique de 6 images → choix des trois fins → « Comme démon » → image de fin → écran de fin « Campagne terminée » ; sauvegarde : fin « demon », couronne ; écran Campagne : « Campagne terminée » ; fiche du Veilleur : « 6 / 200 », « Comme démon · Couronne déchue » ; en mode classique : +15 % de dégâts, cornes et couronne dessinées ; 0 erreur). Non-régression : `breche_campagne.py`, `breche_campagne3.py`, `breche_campagne6.py`, `breche_campagne9.py`, `breche_campagne12.py` à `breche_campagne14.py`, `breche_etats.py`, `breche_qa.py 0` (60 images/s ; avec le processeur ralenti ×4 : 15 images/s, comme la version 11 mesurée le même jour), `breche_fps_niveau.py 15 100` (60 images/s).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Cornes du skin démon invisibles sur un sol sombre | capture zoomée | cornes claires cernées de sombre |
| mineur | Le combat final dépend beaucoup des points du personnage | 21 % à 70 points, 67 % à 90 | voulu (« très difficile ») |
À vérifier sur l'iPhone : les trois phases se comprennent ; le choix de la fin se lit bien ; la couronne et le skin se voient sur le personnage.

## 19/12/2026 — version 19 (campagne, niveau 14, La Brèche céleste)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne14.py` (reprise au niveau 14 : Grande lame angélique dès le départ, « Brise les sceaux célestes : 4/4 » ; en 10 s, le flux n'amène que des anges, séraphins et templiers ; les deux îlots à objet ouverts → Miroir d'épines et Plume d'ange ; Miroir : 10 dégâts renvoyés en 2 contacts ; salle secrète ouverte → secret « celeste » enregistré ; sceaux brisés → « Gagne la salle du trône » ; porte → cinématique de 2 images → écran de fin, campagne au niveau 15 ; écran Campagne : bouton « Niveau caché : La Brèche céleste » → cinématique d'entrée → partie avec uniquement des anges → victoire → cinématique de sortie → Auréole brisée ; 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Bandeau d'objectif illisible sur les sols clairs | capture | fond sombre derrière le bandeau |
| gênant (corrigé) | Niveau traversé en 22 s | 100 % de victoires | sceaux célestes |
| mineur | Mini-carte : couleurs d'origine (vert, bleu) | capture | teinte par niveau si gênant |
À vérifier sur l'iPhone : les ponts se voient sur le vide ; les sceaux se repèrent ; le bandeau d'objectif reste lisible partout.

## 19/12/2026 — version 18 (campagne, niveau 13)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne13.py` (reprise au niveau 13 : aux poings, « Cherche une brèche dans ta cellule », choix de montée de niveau limités aux passifs, aucun ennemi en 3 s dans la cellule ; mur poussé → « Une brèche ! » ; armurerie → Grande lame angélique, 24 dégâts au lieu de 16 ; Poings de pierre ramassés ; une cage cassée → un démon et un humain alliés ; toutes les cages → cinématique de 2 images → écran de fin, campagne au niveau 14 ; 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Texte du bandeau illisible sur le sol blanc de la première palette | capture | palette gris-bleu plus sombre |
| mineur | Le robot connaît la brèche et l'armurerie | sorti en 2 s, armé en 15 s | durée réelle à juger en jeu |
À vérifier sur l'iPhone : on comprend qu'il faut pousser le mur de la cellule ; on repère l'armurerie (halo) ; les alliés libérés se distinguent des anges.

## 19/12/2026 — version 17 (campagne, niveau 12)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne12.py` (reprise au niveau 12, Diable réveillé dès l'arrivée, « Bras 2/2 · cœur protégé » ; première horde à 0:35 : 6 brutes ; bras détruits → seconde phase : 72 cases de lave, 2 s d'invulnérabilité ; cœur abattu → Pacte infernal → cinématique de 3 images → écran de fin, campagne au niveau 13 ; 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Premiers réglages trop durs | 21 % de victoires | dégâts ×1,3, attaques plus lentes |
| mineur | La tête du Diable est collée au bandeau du haut au départ | capture `01_diable.png` | comme au niveau 6 |
À vérifier sur l'iPhone : on voit venir les coups en ligne des bras ; l'enragement se comprend ; durée réelle du combat.

## 19/12/2026 — version 16 (campagne, niveau 11, correctifs du moteur)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Scripts : `breche_campagne11.py` (reprise au niveau 11, « Atteins le cœur de la Terre », flèche présente, 208 démons postés ; les deux niches ouvertes → Cœur de givre et Sceau du bûcher équipés ; Sceau : un diablotin qui meurt en brûlant enflamme les 4 voisins ; cœur atteint → cinématique de 2 images → écran de fin, campagne au niveau 12 ; 0 erreur) ; `breche_fps_niveau.py 11 80` (60 images/s, pire seconde 53 ; 15 avec le processeur ralenti ×4 et 310 ennemis).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Jeu figé : la séparation des ennemis s'emballait dans une pile | une partie bloquée plus de 5 min sur une seule image | distance recalculée à chaque voisin |
| bloquant (corrigé) | Au-delà de 2 400 px, la grille spatiale ne trouvait aucun ennemi | Sceau du bûcher : 0 voisin enflammé à y = 3 800 px, 5 à y = 800 px | grille à la taille de la carte |
| gênant (corrigé) | Équilibre des niveaux 5 à 10 décalé par ces correctifs | voir DESIGN.md | niveau 5 rééquilibré |
| mineur | Mini-carte du niveau 11 : un simple trait | capture `01_depart.png` | mini-carte qui suit le joueur si gênant |
| mineur | 15 images/s avec le processeur ralenti ×4 et 310 ennemis | `breche_fps_niveau.py` | à juger sur le téléphone |
À vérifier sur l'iPhone : fluidité dans la galerie avec beaucoup d'ennemis ; les ponts se repèrent ; durée réelle.

## 19/12/2026 — version 15 (campagne, niveau 10)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne10.py` (reprise au niveau 10, « Élites 7/7 », une élite postée ne bouge pas en 2 s, puis bouge quand on approche ; Carquois sans fond : Fusil 3 balles au lieu de 2 ; plus qu'une élite → « Élites 1/7 » ; victoire → cinématique de 3 images → écran de fin, campagne au niveau 11 ; 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Sans démons ordinaires, le joueur reste au niveau 1 face à des élites à 3 traits | 2 victoires sur 8, parties bloquées | flux de diablotins, escorte |
| gênant (corrigé) | Une élite (rayon 30) se coince dans une ruelle d'une case | robot bloqué | ruelles de 2 cases |
| mineur (corrigé, robot) | Le robot fuyait les élites sans jamais les combattre ; à moins de 120 px d'une cible derrière un mur, il ne bougeait plus | parties à 15:00 | il suit le chemin quand la cible est à plus de 4 cases de marche |
À vérifier sur l'iPhone : on repère les élites (points jaunes de la mini-carte) ; une élite à trois traits reste lisible.

## 19/12/2026 — version 14 (campagne, niveau 9)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Scripts : `breche_campagne9.py` (reprise au niveau 9, « Tiens jusqu'aux secours : 3:58 », première vague de 6 brutes répartie au-dessus (2) et au-dessous (4) du joueur, victoire à 4:00 → Cloche d'alarme → cinématique de 2 images → écran de fin, campagne au niveau 10 ; onde de la Cloche : distance moyenne des diablotins 130 → 204 px ; 0 erreur) ; `breche_fps_niveau.py 9 200` (60 images/s, 30 avec le processeur ralenti ×4) ; non-régression `breche_campagne4.py` (niveau 4 inchangé).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Siège trop facile en arène ouverte | 96 % de victoires à 40 points | PV ×1,65, dégâts ×1,45, flux 3 → 9 : 75 % |
| mineur | Nom des traits d'une élite coupé au bord de l'écran | capture `02_siege.png` | décaler l'étiquette si gênant |
À vérifier sur l'iPhone : fluidité à 3:30 (flux de 9 ennemis/s) ; on voit l'onde de la Cloche ; lisibilité dans la foule.


## 19/12/2026 — version 13 (campagne, niveau 8)
Verdict : livrable avec réserves (robot uniquement, comportement des prêtres à juger en jeu, rien de vérifié sur iPhone).
Script : `breche_campagne8.py` (reprise au niveau 8 : « Prêtres démoniaques 6/6 », un prêtre approché à 60 px recule à 181 px en 2 s, sacristie ouverte → Chapelet noir équipé, élite abattue → +10 PV, plus qu'un prêtre → « 1/6 », victoire → cinématique de 3 images → écran de fin, campagne au niveau 9 ; 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Prêtres trop forts à la première version | 0 victoire sur 4 | PV, salves et escorte réduits |
| gênant (corrigé) | Les cracheurs tirent à l'angle des couloirs, le robot meurt tôt | 19 % de victoires avec, 62 % sans | remplacés par des boutefeux dans ce niveau |
| mineur (corrigé) | Les dégâts des orbes des prêtres étaient comptés comme « lieutenant » | `dmgBy` | source propre à chaque mini-boss |
À vérifier sur l'iPhone : on rattrape un prêtre qui recule sans se faire coincer ; les chapelles se repèrent (mini-carte : points jaunes) ; durée réelle.


## 19/12/2026 — version 12 (campagne, niveau 7)
Verdict : livrable avec réserves (robot uniquement ; temps de recherche d'un humain inconnu ; rien de vérifié sur iPhone).
Scripts : `breche_campagne7.py` (reprise au niveau 7, ligne d'objectif, mur fissuré poussé → salle ouverte, Boussole tordue ramassée et équipée, sortie découverte → « Rejoins la sortie ! », victoire → cinématique de 3 images → écran de fin, campagne au niveau 8) ; `breche_fps_niveau.py 7 50` (60 images/s, 36 avec le processeur ralenti ×4, pire seconde 26) ; non-régression `breche_campagne6.py`, `breche_qa.py 0` (60 images/s, 0 erreur).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Le robot restait immobile sur la lave (pas de chemin depuis une case de lave) | 4 défaites sur 24 par la lave | il ne s'arrête plus sur la lave |
| gênant (corrigé) | Labyrinthe trop petit à la première version | sortie trouvée en 0:40 | 13 × 19 cellules : 1:18 de médiane |
| mineur | Une mare de lave d'une case ressemble à un bloc | capture `01_depart.png` | à juger sur le téléphone |
| mineur | Mini-carte aux couleurs vertes des niveaux précédents | capture | teinte par niveau si gênant |
À vérifier sur l'iPhone : on repère les fêlures d'un mur fissuré ; on comprend qu'on peut le pousser ; temps réel pour trouver la sortie ; lisibilité de la mini-carte de 53 × 77 cases.


## 19/12/2026 — version 11 (lot des effets)
Verdict : livrable avec réserves (robot uniquement, lisibilité des traits et des états à juger sur iPhone).
Scripts : `breche_etats.py` (Rayon : 58 dégâts en 2 s, marque visible 60 images sur 60 ; Rayon + Œil du chasseur : 87, rapport 1,5 = 2 / 1,3 attendu ; brûlure du Brasier : 2 s, 4 s avec le Charbon ardent ; Arc : 15 étourdissements sur 120 images ; élites de La Brèche : 1 trait chacune, noms affichés ; aura de gel : 98 px parcourus en 1 s contre 165 avec les Bottes du col ; élite explosive : 22 dégâts) ; non-régression `breche_campagne.py`, `breche_campagne3.py`, `breche_campagne6.py`, `breche_qa.py 0` (60 images/s, 21,5 avec le processeur ralenti ×4, 0 erreur, 0 requête externe).
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Plantage à l'apparition d'une élite (variable utilisée avant sa déclaration) | toutes les simulations s'arrêtaient | corrigé dans `spawnEnemy` |
| gênant (corrigé) | Niveau 4 plus dur avec des élites à 2 traits | 54 % (13/24) au lieu de 79 % | élites à 1:50 et 2:20, 8 % de brutes → 92 % (22/24) |
| mineur | Niveau 5 un peu plus dur | 54 % au lieu de 67 % (dans la marge de ±20 points) | à surveiller en jeu |
| mineur | Texte des traits sous la couronne petit | capture | à juger sur le téléphone |
À vérifier sur l'iPhone : on lit le nom des traits des élites ; on voit la flamme, les étoiles et l'anneau de marque ; l'aura de gel et le ralentissement se comprennent ; le faisceau du Rayon reste lisible dans la foule ; images par seconde avec plusieurs faisceaux.


## 18/12/2026 — version 10 (campagne, niveau 6)
Verdict : livrable avec réserves (robot uniquement, combat de boss peut-être trop facile, rien de vérifié sur iPhone).
Scripts : `breche_campagne6.py` (reprise au niveau 6, éveil du colosse, bande rouge du coup en ligne, cœur intouchable tant qu'un bras vit, puis frappable, victoire → Seconde peau → cinématique → écran de fin ; Seconde peau en mode classique : le joueur revient à 60 PV au lieu de mourir). Non-régression complète : campagnes 1 à 5, niveau caché, mode classique (60 i/s, ×4 : 26 i/s), écran de fin, export/import, paysage, hors ligne : 0 erreur.
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Colosse intenable à la première version | 0 victoire sur 8 | PV des membres divisés par 3, éveil plus près, flux réduit pendant le combat |
| gênant | Combat contre le colosse long | 1:05 de médiane | PV encore réductibles si le ressenti est le même |
| mineur (corrigé) | Case de départ dessinée comme un trou dans le tapis | capture `01_depart.png` | une case de repère prend le sol de ses voisines |
| mineur (corrigé) | Ligne d'objectif sur deux lignes | capture | textes raccourcis |
À vérifier sur l'iPhone : les bandes rouges se voient assez tôt pour esquiver ; on comprend qu'il faut d'abord les bras (bouclier bleu sur le cœur) ; durée du combat.


## 18/12/2026 — version 9 (campagne, niveau 5)
Verdict : livrable avec réserves (robot uniquement, IA des alliés à juger en jeu, rien de vérifié sur iPhone).
Script : `breche_campagne5.py` (reprise au niveau 5 : 8 alliés, 185 démons au départ, Étendard ramassé → allié porte-drapeau tout de suite, portails détruits → flux arrêté, victoire quand tout est nettoyé → cinématique → écran de fin ; l'Étendard donne un allié en mode classique) : OK, 0 erreur.
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Le flux continuait après le dernier portail : victoire impossible | 0 victoire sur 8, partie arrêtée à 15:00 | flux coupé quand il n'y a plus de portail |
| bloquant (corrigé) | Un démon apparu dans l'enclos fermé restait hors d'atteinte | 1 partie bloquée avec 1 démon restant | pas d'apparition sur une case coupée du joueur ; un démon coincé hors d'atteinte est retiré une fois les portails détruits |
| gênant (corrigé) | Trop facile avec les alliés | 96 % à 20 points | ennemis ×1,3, 3 élites → 67 % |
À vérifier sur l'iPhone : on voit où sont les alliés (mini-carte : points bleus) ; ils suivent sans gêner ; les démons restants se retrouvent (flèche, points sur la mini-carte sous 25 démons).


## 18/12/2026 — version 8 (campagne, niveau 4)
Verdict : livrable avec réserves (robot uniquement, rien de vérifié sur iPhone).
Script : `breche_campagne4.py` (reprise au niveau 4, chrono, vague du nord, niche et Bottes du col, approche du mage → légions, victoire au chrono → cinématique → écran de fin) ; non-régression du mode classique (`breche_qa.py`) : 0 erreur, 60 i/s.
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant (corrigé) | Élite à 1:00 : 4 défaites sur 8 | simulations | élites à 1:30 et 2:10 → 79 % à 15 points |
| mineur (corrigé) | Neige tachetée de couleurs | capture `02_vague.png` | texture du sol en gris-bleu uni |
| — | « trop près du mage » s'affiche et 30 ennemis surgissent en 2,5 s ; pas de flèche (pas de cible) ; victoire à 2:30 | OK | |
À vérifier sur l'iPhone : lisibilité de la neige et des ennemis dessus ; pression de l'armée ressentie ; on comprend qu'il ne faut pas monter vers le mage.


## 18/12/2026 — version 7 (campagne, lot 3)
Verdict : livrable avec réserves (équilibrage au robot, propositions du niveau 3 à valider en jeu, rien de vérifié sur iPhone).

Scripts : `breche_campagne3.py` (nouveau : reprise au niveau 3, métal en fusion, mur fissuré, faille, coffre à objet, éveil du boss, phase 2, victoire en jeu réel, cinématique, niveau caché La Faille de bout en bout, écran des objets), `breche_campagne2.py`, `breche_campagne.py`, `breche_qa.py`, `breche_victoire.py`, `breche_flow.py`.

| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| bloquant (corrigé) | Première carte : boss atteint en 15 s, niveau 3 du joueur | 0 victoire sur 8 | îlots en enfilade (132 cases), boss à 11 % du colosse → 79 % à 10 points |
| gênant (corrigé) | Le mage qui garde ses distances fuit l'épée du Veilleur | 1 victoire sur 8, combats de 90 s | il avance sur le joueur |
| gênant (corrigé) | Le métal en fusion rendait invulnérable aux démons (chaque brûlure relançait l'invulnérabilité) et consommait l'Égide | lecture du code | brûlure sans invulnérabilité, ignorée par l'Égide |
| gênant (corrigé) | La chambre secrète et la faille se voyaient du dehors | capture `03_mur.png` | chambre couverte (carte et mini-carte) tant que le mur tient |
| mineur | Le robot meurt parfois dans le métal (2 défaites sur 48) | causes de défaite | défaut du robot ; à surveiller en jeu réel |
| mineur | Processeur ralenti ×4 : 20 à 30 i/s sur les îlots | normal : 60 i/s | — |
| — | Métal : 20 PV perdus en 2 s ; mur fissuré cassé ; faille découverte ; Gantelet donné ; boss éveillé sur son îlot ; phase 2 à 50 % ; victoire → cinématique → Charbon ; niveau caché : écran Campagne → perso → cinématique → La Faille → victoire → cinématique → Œil du chasseur | OK | |
| — | Non-régression : niveaux 1 et 2 (« Continuer la campagne » mène au niveau suivant), mode classique, export/import, hors ligne ; 0 erreur | OK | |

Équilibrage : voir DESIGN.md, « v5, lot 3 ».

### À vérifier sur l'iPhone
1. Le métal en fusion se distingue bien du sol, et on sent qu'il brûle (barre de PV, flash).
2. On repère le mur fissuré sans qu'il saute aux yeux.
3. Combat contre le maître des forges : durée et lisibilité des salves.
4. Le bouton « Niveau caché : La Faille » apparaît sur l'écran Campagne après la découverte.
5. Fermer puis relancer l'appli pour passer en version 7.


## 18/12/2026 — version 6 (campagne, lot 2)
Verdict : livrable avec réserves (équilibrage au robot, comportement des lieutenants à valider en jeu, rien de vérifié sur iPhone).

Scripts : `breche_campagne2.py` (nouveau : reprise de campagne au niveau 2, églises attaquées, lieutenants, victoire en jeu réel, cinématique, médaille, écran des objets, défaite par les églises, fluidité), `breche_campagne.py`, `breche_qa.py`, `breche_victoire.py`, `breche_flow.py`.

| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant | Premières valeurs des lieutenants intenables | 0 victoire sur 8 (900 PV, 5 orbes de 9) | réglées : 400 PV, 3 orbes de 4 toutes les 4,5 s → 67 % à 5 points |
| gênant | Les orbes ennemies traversaient les maisons | constaté en lisant le code | corrigé : une orbe disparaît sur un mur |
| gênant | Le robot ne voyait pas les orbes | il mourait surtout sous les salves | danger des orbes ajouté au robot de campagne |
| mineur | Ligne d'objectif sur deux lignes | capture `01_depart.png` | raccourcie : « Lieutenants 3/3 · Églises 3/3 » |
| mineur | Processeur ralenti ×4 : 18 à 24 i/s dans la ville | normal : 58 à 62 i/s | — |
| — | Reprise de campagne au niveau 2, alerte « L'église … est attaquée », église qui clignote sur la mini-carte, victoire → cinématique → « Niveau suivant : prochaine version », médaille donnée et équipée, défaite « Les églises sont tombées » → « Recommencer le niveau » | OK | |
| — | Écran des objets : retirer puis remettre, 3 emplacements au plus | OK | |
| — | Non-régression : niveau 1 (« Continuer la campagne » mène au niveau 2), mode libre, mode classique, export/import, hors ligne ; 0 erreur | OK | |

Équilibrage : voir DESIGN.md, « v5, lot 2 ».

### À vérifier sur l'iPhone
1. On voit venir les salves des lieutenants (orbes orange) et on peut les esquiver.
2. On remarque à temps qu'une église est attaquée (alerte, mini-carte).
3. Lisibilité de la ville : rues, ruelles sombres, églises.
4. Écran des objets : on comprend comment équiper et retirer.
5. Fermer puis relancer l'appli pour passer en version 6.


## 18/12/2026 — version 5 (campagne, lot 1)
Verdict : livrable avec réserves (équilibrage au robot uniquement, niveau court, rien de vérifié sur iPhone).

Scripts : `breche_campagne.py` (nouveau : titre → Campagne → perso → ouverture → niveau 1 → portails → boss → victoire en jeu réel → cinématique de fin → écran de fin ; fluidité ; export, effacement, import), `breche_qa.py`, `breche_victoire.py`, `breche_flow.py` (mode classique, non-régression).

| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant | Le robot d'avant (fait pour l'arène) se coinçait contre les maisons : 0 victoire sur 8 quel que soit le réglage | 10 s sur place, PV perdus au contact | robot de campagne réécrit (16 directions, murs, objectif) ; mesures refaites avec lui |
| gênant | Niveau court | victoire médiane 2:30 à 0 point | question ouverte (DESIGN.md) |
| mineur | Processeur ralenti ×4 : 23 i/s dans le village (mode classique : 13 i/s) | normal : 59 à 61 i/s | — |
| — | Parcours campagne complet, cinématiques passables (toucher ou « Passer »), écran de fin « Niveau suivant : prochaine version » | OK | |
| — | Coffre brun : +1 choix et +20 PV ; coffre bleu : Égide fêlée enregistrée pour le perso ; décombres cassés, passage ouvert | OK | |
| — | Reprise après mise en arrière-plan en plein niveau : même temps, mêmes portails, même position, carte et mini-carte rétablies | OK | |
| — | Mode libre : niveau 1 listé dans « Mode classique » une fois réussi, se joue sans faire avancer la campagne | OK | |
| — | Mode classique : victoire → écran de fin, migration, paysage, export/import, hors ligne ; 0 erreur, 0 requête externe | OK | |

Équilibrage : voir DESIGN.md, « v5, lot 1 ».

### À vérifier sur l'iPhone
1. Lisibilité de la carte : maisons, arbres, décombres, coffres brun et bleu.
2. Mini-carte et flèche : on trouve les portails sans chercher.
3. Déplacements dans les ruelles : on ne se coince pas contre les coins de maisons.
4. Durée et difficulté ressenties du niveau 1.
5. Fermer puis relancer l'appli pour passer en version 5.


## 13/12/2026 — version 4
Verdict : livrable avec réserves (équilibrage au robot, rien de vérifié sur iPhone, fluidité en baisse sur processeur lent).

Scripts : `breche_quetes.py` (nouveau : tableau, activation, journal, quête accomplie en jeu réel, plafond relevé, arme / ultime alternative / terrain / perso débloqués, migration v2 → v3), `breche_balance.js` (avec plafonds), `breche_flow.py`, `breche_victoire.py`, `breche_qa.py`.

| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant | La Fonderie bloque tant que les plafonds sont à 5 | 25 % de victoires avec 40 points | voulu (progression par quêtes) ; à juger en vrai |
| gênant | Fluidité sur processeur ralenti ×4 | 28 → 14 i/s (normal : médiane 60, pire seconde 57) | surveiller sur iPhone, scène pleine sur La Faille |
| mineur | La ligne de quête en jeu passe parfois sur deux lignes | capture `8_faille.png` | raccourcir les textes si gênant |
| — | Quêtes : tableau de 3, activation et désactivation, journal (97 lignes), quête accomplie en jeu (alerte, ligne verte, écran de fin), plafond 5 → 10, arme et ultime alternative proposées, Faille jouable, Sapeuse jouable | OK |  |
| — | Quête de victoire sur la mauvaise carte : non accomplie | OK |  |
| — | Migration v2 → v3 : rangs ramenés à 5, tableau rempli, victoires conservées ; v1 → v3 aussi | OK |  |
| — | Victoire → écran de fin ; export / import ; hors ligne ; paysage ; cibles ≥ 44 px ; 0 erreur, 0 requête externe | OK |  |

Équilibrage : voir DESIGN.md, « v4 — mesures du 13/12/2026 ».

### À vérifier sur l'iPhone
1. Fluidité sur La Faille et L'Abîme en fin de partie.
2. Lisibilité des nouveaux ennemis (mèche du boutefeu, élan du chargeur, aura du porte-bouclier).
3. Tableau et journal des quêtes : défilement et lisibilité.
4. Tes rangs au-delà de 5 ont bien été rendus en points libres.
5. Fermer puis relancer l'appli pour passer en version 4.


## 13/12/2026 — version 3 (correctif)
Bug signalé sur iPhone : après la mort du boss, la partie restait figée ; seule « Abandonner » permettait d'en sortir.
Cause : le délai d'1,5 s avant l'écran de fin se comptait en temps de partie, qui cesse d'avancer dès que la partie est finie. Le délai ne s'écoulait jamais. Les tests v1 et v2 ne l'ont pas vu : les victoires y étaient simulées hors de la boucle d'affichage.
Correctif : délai compté en temps réel. Test de régression ajouté : `outils/qa/breche_victoire.py` (boss achevé en jeu réel → écran de fin affiché en moins de 3 s). Parcours complet `breche_flow.py` repassé : 0 erreur.


## 13/12/2026 — version 2
Verdict : livrable avec réserves (équilibrage mesuré au robot, rien de vérifié sur iPhone).

Scripts : `outils/qa/breche_balance.js` (via `breche_eval.py`), `breche_qa.py` (fps), `breche_flow.py` (parcours, ergonomie, migration v1), `breche_captures.py` (captures des 3 niveaux et d'un choix d'ultime). Graines 1 à 30 (niveaux) et 101 à 130 (personnages).

### Équilibrage (30 parties par ligne, marge ±18 points)
| Configuration | Victoires | Combat de boss (médiane) |
|---|---|---|
| La Brèche, perso niveau 1 | 67 % | 48 s |
| La Fonderie, 0 / 30 / 60 points | 10 % / 57 % / 90 % | 119 / 83 / 62 s |
| L'Abîme, 30 / 60 / 99 points | 20 % / 60 % / 77 % | 122 / 81 / 67 s |
| Personnages, La Brèche sans points | de 40 % (Tireuse) à 80 % (Veilleur) | — |
XP de personnage par partie (médiane) : ~700 sur La Brèche, ~1 200 sur La Fonderie, ~2 000 sur L'Abîme. Niveau 100 : ~33 700 XP.

### Constats
| Sévérité | Constat | Mesure | Piste |
|---|---|---|---|
| gênant | Combats de boss longs quand on n'a pas assez de points (Fonderie sans points, Abîme à 30 points) | 119 et 122 s | voulu par la progression ; à revoir si c'est pénible en vrai |
| mineur | Écart entre personnages au robot | 40 à 80 % | le robot favorise la mêlée ; à juger en jeu réel |
| — | Parcours titre → Personnages → fiche (répartition de points) → niveau → partie → abandon → écran de fin (XP, niveau, déblocage) | OK |  |
| — | Migration d'une sauvegarde v1 avec partie en cours | records repris, Tireuse et Brûleur débloqués d'après les records v1, partie reprise à 1:02 |  |
| — | Export / purge / import, arrière-plan, hors ligne, paysage | OK |  |
| — | Fluidité, ~500 ennemis | médiane 60 i/s, pire seconde 60 ; processeur ×4 : 28 i/s |  |
| — | Erreurs console, échecs réseau, requêtes externes, cibles < 44 px | 0, 0, 0, 0 |  |
| mineur | Textes secondaires à 14–15 px (fiche perso, niveaux) | 14 px |  |

### À vérifier sur l'iPhone
1. Défilement de la fiche personnage (8 lignes + boutons) au doigt.
2. Fluidité sur L'Abîme quand le boss lâche ses salves de 28 orbes.
3. La sauvegarde v1 déjà installée est bien reprise (records, déblocages).
4. Lisibilité des boss du Fondeur et du Dévoreur.
5. Fermer puis relancer l'appli pour passer en version 2.


## 16/11/2026 — version 1
Verdict : livrable avec réserves (équilibrage mesuré avec un robot seulement, rien de vérifié sur iPhone).

Environnement : Chromium (google-chrome) via Playwright, viewport 390 × 844, DPR 3, tactile. Scripts : `outils/qa/breche_qa.py` (simulations, fps, captures), `outils/qa/breche_flow.py` (parcours, ergonomie), `outils/qa/breche_eval.py` (expressions ponctuelles). Graines 1 à 50.

### Équilibrage (50 parties, robot simple)
| Valeur | Cible | Mesure | Écart |
|---|---|---|---|
| Victoire | 30 à 70 % | 32 % (±14) | dans la cible, limite basse |
| Mort avant 4:00 | < 30 % | 18 % | OK |
| Durée d'une victoire | 4:45 à 5:45 | 4:42 à 5:21, médiane 4:59 | OK |
| Combat contre le colosse | 45 à 90 s | 42 à 81 s, médiane 59 s | OK |
| Niveau à 4:00 | 18 à 26 | 22 | OK |
| Pic d'ennemis | 150 à 400 | 226 | OK |

Réglages passés pendant la mise au point (le robot perdait 100 % des parties avec les valeurs d'origine) : dégâts des diablotins 5 → 2, invulnérabilité 0,5 → 0,7 s, brutes 12 → 10 dégâts et 45 → 40 de vitesse, PV ennemis (1 + t/150) → (1 + t/240), XP par niveau 5 + 4(n−1) → 5 + 12(n−1) (le robot finissait au niveau 45, tout au maximum), colosse 9000 → 7000 PV, apparitions 18/s → 16/s au maximum, encerclements 70/100 → 80/140.
Dégâts subis dans les défaites : diablotins et brutes ~80 %, colosse au contact ~15 %, coup au sol ~3 %.

### Fluidité
| Mesure | Résultat |
|---|---|
| Scène à ~500 ennemis, 10 s | médiane 60 i/s, pire seconde 57 |
| Même scène, processeur ralenti ×4 (test de résistance) | 14 i/s |
| Rendu | canevas plafonné à DPR 2 |

### Robustesse et ergonomie
| Sévérité | Constat | Mesure |
|---|---|---|
| — | Parcours titre → partie → niveau → pause → export → purge → import → reprise | OK, partie retrouvée au même instant (4,2 s) |
| — | Passage en arrière-plan en pleine partie | pause automatique + sauvegarde |
| — | Rechargement hors ligne | écran titre OK depuis le cache |
| — | Paysage | message « Tourne ton téléphone » affiché |
| — | Erreurs console, échecs réseau, requêtes externes | 0, 0, 0 |
| — | Cibles tactiles < 44 px | aucune |
| mineur | Textes secondaires sous 16 px | inventaire 14 px, étiquettes de carte 15 px, numéro de version 13 px |
| mineur | Le joystick n'a pas d'emplacement fixe | voulu (il apparaît sous le pouce) |

### À vérifier sur l'iPhone
1. Fluidité réelle avec la horde à 3:00–4:00.
2. Le joystick ne déclenche ni défilement ni geste iOS, y compris près du bas de l'écran (barre d'accueil).
3. Lisibilité de la horde et des orbes roses du colosse sur l'écran du téléphone.
4. Copier le code de sauvegarde (presse-papier Safari).
5. Son après le premier toucher.
