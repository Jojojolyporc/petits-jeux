# La Ferme — tests

## v1 (28/12/2026)
### Équilibrage : 500 parties par ligne, joueur automatique
Le joueur automatique ne voit que ce que la confiance permet de voir. Il est prudent et répétitif : un humain attentif devrait faire mieux.
```
stratégie        mode  survie hiver | vivants morts partis abandons attaques percées sec horde% moral
Équilibré        egal   59%   23% |   2.8   3.1   0.1   0.0   4.2   2.9   2.9  enf†   9%   3.0
Équilibré        equi   66%   28% |   3.1   2.9   0.1   0.0   4.3   2.9   2.9  enf†   8%   3.7
Équilibré        auto   67%   31% |   3.2   2.8   0.1   0.1   4.5   3.0   2.7  enf†   8%   3.5
Petit discret    egal   39%    8% |   2.0   3.0   0.0   0.0   3.5   2.6   2.7  enf†   7%   1.8
Petit discret    equi   49%    8% |   2.3   2.7   0.0   0.0   3.5   2.5   2.7  enf†   6%   2.4
Petit discret    auto   48%    6% |   2.4   2.6   0.0   0.0   3.5   2.5   2.5  enf†   5%   2.5
Grand défendu    egal   58%   43% |   2.8   4.0   0.1   0.0   4.8   3.6   3.0  enf†  15%   2.3
Grand défendu    equi   68%   50% |   3.3   3.6   0.1   0.0   5.0   3.6   3.1  enf†  12%   3.2
Grand défendu    auto   70%   53% |   3.4   3.6   0.1   0.1   5.1   3.7   2.8  enf†  12%   3.1
Sans garde       egal   52%   19% |   2.4   3.4   0.1   0.0   4.2   3.2   2.7  enf†  13%   2.2
Sans garde       equi   53%   24% |   2.6   3.3   0.1   0.0   4.3   3.4   2.7  enf†   9%   2.9
Sans garde       auto   59%   30% |   2.8   3.1   0.1   0.0   4.3   3.2   2.3  enf†  10%   3.0
Sans écouter     egal   44%   13% |   2.3   3.5   0.2   0.0   4.2   2.9   1.3  enf†   8%   1.1
Sans écouter     equi   50%   26% |   1.8   4.3   0.1   0.2   4.0   2.7   1.4  enf†  11%   0.6
Sans écouter     auto   51%   33% |   2.1   4.1   0.1   0.2   4.2   2.6   1.1  enf†   7%   1.1
Rien construire  egal   46%    1% |   2.6   2.3   0.1   0.0   1.8   1.3   0.9  enf†   2%   1.3
Rien construire  equi   43%    6% |   1.9   3.1   0.0   0.2   1.8   1.4   0.9  enf†   4%   0.7
Rien construire  auto   51%    1% |   2.7   2.3   0.0   0.3   1.8   1.4   0.5  enf†   2%   2.1
```
`hiver` : parties finies avec 20 semaines de vivres. `sec` : secrets découverts. `enf†` : parties où un enfant meurt.

- Refuser toutes les demandes fait perdre 15 à 16 points de survie : c'est plus que de ne jamais monter la garde.
- Rester petit survit moins souvent et n'assure presque jamais l'hiver.
- Ne pas monter la garde coûte des survivants, mais moins que prévu.
- L'égalitaire reste en retrait : 8 points avec la stratégie équilibrée, 12 avec un grand groupe.

### Robustesse
- 3 000 parties jouées au hasard, tous modes : aucun blocage, aucune jauge hors limites, aucun texte cassé.
- Une partie entière au doigt en 844 × 390 : aucune erreur, aucun fichier manquant.
- Sauvegarde exportée, effacée, réimportée : la partie revient. Rechargement hors ligne : correct.
- 271 répliques affichées à 8 personnes, en 844 × 390 et 667 × 375 : seuls les aveux sont coupés, lisibles en entier en touchant la carte.

### Pas vérifié
- Safari iOS : tests faits sous Chromium.
- Durée réelle d'un tour, ressenti des dialogues, répétition des phrases.
- Fluidité sur l'iPhone.
