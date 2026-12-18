# Brèche

Survivors-like pour iPhone, en portrait : tu te déplaces, tes armes frappent seules, la horde grossit. Deux façons de jouer : la **campagne** (niveaux à objectif, cinématiques ; cinq niveaux et un niveau caché pour l'instant) et le **mode classique** (trois arènes, colosse éveillé à 4:00, partie d'environ 5 minutes).

**Jouer :** https://jojojolyporc.github.io/petits-jeux/breche/
Pour l'installer, ouvrir l'adresse dans Safari, puis Partager → « Sur l'écran d'accueil ».

## Règles
- Pose le pouce n'importe où : un joystick apparaît sous ton doigt.
- Campagne : un seul personnage la mène de bout en bout ; chaque niveau repart de zéro (armes, bonus) mais le personnage garde son expérience et ses objets. Niveau 1, « Village attaqué » : détruis les 4 portails, le grand portail s'ouvre et son démon en sort. Les maisons et les arbres bloquent le passage, les décombres se cassent. Flèche et mini-carte indiquent l'objectif. Coffre brun : bonus pour la partie ; coffre bleu : objet permanent (Égide fêlée, qui annule un coup toutes les 20 s). Niveau 2, « Grande ville » : abats les 3 lieutenants, chacun sur sa place ; une partie des démons marche sur les églises, et si les trois tombent, le niveau est perdu. Objets du niveau : Aimant de fer-noir (coffre bleu, aspire les gemmes de l'écran toutes les 30 s) et Médaille du lieutenant (dernier lieutenant, +25 % de dégâts contre élites et lieutenants). Niveau 3, « La Fonderie » : des îlots sur du métal en fusion (on peut le traverser, mais il brûle), reliés par des passerelles ; abats le maître des forges, qui s'éveille quand tu poses le pied sur son îlot. Objets du niveau : Gantelet de forge (coffre bleu, +2 d'armure) et Charbon ardent (boss). Un mur fissuré cache une faille : la trouver ouvre le niveau caché **La Faille**, jouable depuis l'écran Campagne ; la gagner donne l'Œil du chasseur. Niveau 4, « Le col » : un couloir enneigé ; tiens 2:30 face à l'armée qui descend du nord. Le mage noir, en haut, est intouchable : t'approcher de lui fait surgir ses légions. Objet du niveau : Bottes du col (+10 % de vitesse), dans une niche fermée par des décombres. Niveau 5, « Champs du Morgoroth » : avec 8 alliés à pique, détruis les 6 portails et tous les démons des champs, séparés par des rivières (l'eau arrête les pas, pas les tirs). Objet du niveau : Étendard du Morgoroth (un allié porte-drapeau t'accompagne dans chaque partie). Chaque perso a 3 emplacements d'objets ; l'écran « Objets » de la fiche du perso permet d'équiper, retirer ou prendre un objet à un autre perso. Un niveau réussi en campagne devient jouable en mode libre depuis « Mode classique ».
- Mode classique : trois niveaux au choix, chacun avec son boss et ses ennemis propres : La Brèche (normal), La Fonderie (difficile), L'Abîme (extrême). Un quatrième terrain est caché.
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
- **9** (18/12/2026) : campagne — niveau 5 « Champs du Morgoroth » (alliés, portails, nettoyer le champ de bataille), cinématique de fin du niveau 5, Étendard du Morgoroth. Les rivières bloquent le passage mais pas les tirs.
- **8** (18/12/2026) : campagne — niveau 4 « Le col » (tenir 2:30, mage intouchable), cinématique de fin du niveau 4, Bottes du col.
- **7** (18/12/2026) : campagne, lot 3 — niveau 3 « La Fonderie » (îlots, métal en fusion, maître des forges en deux phases), mur fissuré et niveau caché La Faille, cinématiques du niveau 3 et de La Faille, trois objets (Gantelet de forge, Charbon ardent, Œil du chasseur — les deux derniers sans effet tant que la brûlure et la marque n'existent pas). Les objets équipés agissent maintenant dans tous les modes.
- **6** (18/12/2026) : campagne, lot 2 — niveau 2 « Grande ville » (églises à défendre, lieutenants), cinématique de fin du niveau 2, deux nouveaux objets (Aimant de fer-noir, Médaille du lieutenant), écran des objets dans la fiche du perso. Les orbes ennemies s'arrêtent sur les murs.
- **5** (18/12/2026) : campagne, premier lot — moteur de niveaux (carte en cases, obstacles, décombres destructibles, chemin des ennemis), niveau 1 « Village attaqué » (portails, embuscades, grand portail et son boss, coffres), cinématiques d'ouverture et de fin du niveau 1, flèche d'objectif, mini-carte, orientation automatique des armes à l'arrêt, premier objet permanent (Égide fêlée). Le mode classique est inchangé.
- **4** (13/12/2026) : 8 nouveaux ennemis répartis par carte ; 97 quêtes (tableau de 3, journal) ; plafonds de caractéristiques à relever par quête ; armes Mines et Drones ; 3 ultimes alternatives ; persos Sapeuse et Opérateur ; terrain caché. Les rangs déjà répartis au-delà de 5 sont rendus en points libres.
- **3** (13/12/2026) : correctif — après la mort du boss, l'écran de fin ne s'affichait jamais (il fallait abandonner pour sortir). Bug présent depuis la v1.
- **2** (13/12/2026) : trois niveaux, six personnages à débloquer, sixième arme (Lames orbitales), armes ultimes, progression permanente jusqu'au niveau 100. Colosse renforcé (10000 PV).
- **1** (16/11/2026) : première version jouable — une carte, 5 armes, 7 bonus, 3 types d'ennemis, le colosse, records et code de sauvegarde.
