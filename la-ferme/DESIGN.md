# La Ferme — conception (valeurs codées, v1)
Conception complète et décisions : document `claude/survie-design.md` du projet Claude. Ici, ce que fait vraiment le code (objet `CFG` et tables en tête du moteur).

## Intention
Un jeu de moral et de relations : comprendre les gens, pas lire une grille.

## Boucle
Réveil → conseil (tout le monde parle, 1 ou 2 demandes) → tâches et chantiers → journée → nuit, avec ou sans attaque. 1 tour = 1 semaine.

## Écarts avec le document de conception, nés de la simulation
| Sujet | Prévu | Codé | Raison |
|---|---|---|---|
| Stock de départ | 600 portions | 300 | à 600, les champs ne servaient à rien en 26 semaines |
| Récolte d'un champ | 300 à l'automne | 120 à la semaine 13, 240 à la 26 | donner un cap à mi-partie |
| Risque d'attaque | 1 % par point de visibilité | 2 % | trop peu d'attaques sur 26 semaines |
| Chasse et pêche | illimitées | s'épuisent (−0,12 par sortie, +0,07 par semaine) | sinon, ne rien construire gagnait |
| Repos | +3 | +5 | sinon, une tâche lourde ne se rattrapait pas |
| Faim et soif | tous égaux | les enfants mangent et boivent d'abord | |
| Énergie du conseil égalitaire | 2 | 1 ou 2, en alternance | mode trop faible |
| Fin | survivre | survivre, puis « hiver assuré » avec 20 semaines de vivres | |

## Équilibrage
| Valeur | Cible | Statut |
|---|---|---|
| Stratégie équilibrée | 55 à 70 % de survie | mesurée |
| Trois modes | moins de 10 points d'écart | non tenue : jusqu'à 12, l'égalitaire est en retrait |
| Ne rien construire | moins bien que construire | mesurée, écart faible |
| Durée d'un tour | 1 min à 1 min 15 | à mesurer sur téléphone |

## Pas dans la v1
Culture sous lampes, éolienne, batteries, infirmerie, atelier, mur, pont levant, barbelés, poste d'observation, bibliothèque, aire de jeux, scène. Parties de 104 semaines. Son.

## Questions ouvertes
- Le successeur du leader garde le mode en cours : faut-il qu'il impose le sien ?
- Progression d'une partie à l'autre.
