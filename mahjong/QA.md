# QA
## Version 1 — 31/12/2026
Livrable. Chromium, iPhone simulé en paysage (844 × 390 et 812 × 375 avec zones sûres imitées, 667 × 375 sans).
- Règles : mains connues, 60 000 mains au hasard pour la détection de main prête, 6 000 manches avec coups au hasard. 108 tuiles présentes et scores à somme nulle après chaque coup.
- Adversaires : 4 000 manches par variante (chiffres dans DESIGN.md).
- Écran : 24 manches jouées au doigt. Cibles d'au moins 44 px, aucun chevauchement ni débordement au dernier passage, zéro erreur console, aucune requête externe.
- Reprise après rechargement, export puis import du code, relance hors ligne : ok.
- Rythme : attente médiane 2,5 s entre deux décisions, 7,7 s au pire. Processeur ralenti ×4 : tâche la plus longue 75 ms.
- Mineur : sur un écran de 667 px, un bilan 血流 très fourni peut demander un petit défilement.

Non vérifié : Safari iOS, zones sûres réelles, sons, force ressentie des adversaires, conformité aux habitudes de jeu.
