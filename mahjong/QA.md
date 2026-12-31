# QA
## Version 2 — 01/01/2027
Livrable, avec une réserve : la liaison entre deux téléphones n'a été prouvée qu'entre deux navigateurs Chromium.
- À deux : liaison par QR codes lus par une caméra imitée (réponse scannée 20 s plus tard), par texte, et par lien ouvert dans l'appareil photo. 3 manches complètes 血流 jouées au doigt des deux côtés, coupure en pleine manche puis reprise à l'identique, coups illégaux ou périmés ignorés, départ d'un joueur signalé. Vue de l'invité contrôlée à chaque coup de 1 200 manches : aucune main cachée, aucune tuile du mur.
- Tutoriel : 40 étapes jouées au doigt (une erreur, puis la bonne réponse) et 4 manches guidées, sur trois tailles d'écran. Réponses et points des leçons recalculés par le moteur. 17 581 conseils contrôlés, tous jouables.
- Non-régression du mode seul : 24 manches au doigt, reprise, export et import, hors ligne. Aucun constat, zéro erreur console.

Non vérifié : liaison entre deux iPhone (Safari, réseau local, autorisation de la caméra dans l'appli installée), mise en veille d'un téléphone, clarté des leçons pour un vrai débutant.

## Version 1 — 31/12/2026
Livrable. Chromium, iPhone simulé en paysage (844 × 390 et 812 × 375 avec zones sûres imitées, 667 × 375 sans).
- Règles : mains connues, 60 000 mains au hasard pour la détection de main prête, 6 000 manches avec coups au hasard. 108 tuiles présentes et scores à somme nulle après chaque coup.
- Adversaires : 4 000 manches par variante (chiffres dans DESIGN.md).
- Écran : 24 manches jouées au doigt. Cibles d'au moins 44 px, aucun chevauchement ni débordement au dernier passage, zéro erreur console, aucune requête externe.
- Reprise après rechargement, export puis import du code, relance hors ligne : ok.
- Rythme : attente médiane 2,5 s entre deux décisions, 7,7 s au pire. Processeur ralenti ×4 : tâche la plus longue 75 ms.
- Mineur : sur un écran de 667 px, un bilan 血流 très fourni peut demander un petit défilement.

Non vérifié : Safari iOS, zones sûres réelles, sons, force ressentie des adversaires, conformité aux habitudes de jeu.
