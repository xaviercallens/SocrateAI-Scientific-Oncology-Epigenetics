# Rejeu de Birla et al. (PNAS 2026) sur ses propres données publiques : résultat du 2026-12-12

*Rédigé par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement, données in vitro (cellules de myélome U266), aucune affirmation clinique. Protocole : `protocol/MAIT-ENTEROCOCCUS-REPLAY-PREREG.md`, enregistré par son commit avant le run. Script `sim/mait_enterococcus_replay.py` (sha256 `cbe39557…`), un run, résultat lu une fois. Source de l'article : [doi 10.1073/pnas.2617943123](https://doi.org/10.1073/pnas.2617943123) (d'après PubMed, PMID 42611994). Données : GEO GSE320009, matrice de comptage sha256 `c71c5c6b…`.*

## Ce qui a été fait
Matrice des 18 échantillons (6 conditions × 3 réplicats ; le texte de l'article ne donne pas le nombre de réplicats, le dépôt en montre 3). 17 912 gènes sur 58 735 après le filtre écrit d'avance. Contrôle des étiquettes : corrélation médiane 0,995 entre réplicats d'une même condition, 0,967 entre conditions ; huit échantillons sont plus proches d'une autre condition que de la leur (A1, A2, A5, A12, A14, A16, A17, A18), signalés et conservés. Les conditions diffèrent peu globalement, donc ce contrôle est faible.

## Résultats

| Énoncé de l'article | Règle écrite avant | Résultat | Verdict |
|---|---|---|---|
| **P2** : E. faecalis augmente DEPP1, MT1G, BBS12, FICD, HILPDA par rapport à E. coli | moyenne positive et p unilatéral ≤ 0,05 contre 5 gènes tirés dans le même décile d'expression, dans les deux comparaisons | cinq gènes sur cinq vers le haut dans les deux comparaisons ; log2 FC moyen +1,50 sans ligand et +1,28 avec 5-A-RU ; gènes au hasard : +0,003 et +0,007 ; p = 0,0001 dans les deux (plancher des 10 000 tirages) | **CONFIRMÉ** |
| **P1** : l'ARNm de MR1 n'est pas affecté par E. faecalis (E. faecalis + 5-A-RU contre 5-A-RU) | |log2 FC| < 0,585 et p > 0,05 | log2 FC **−0,451** (environ 27 % de moins), p de Welch 0,024 (non corrigé), intervalle à 90 % [−0,66 ; −0,24], hors de la borne ; MR1 au rang 5 504 sur 17 912 par |log2 FC| | **NON CONFIRMÉ** |

Descriptif : avec les seuils de la figure 4 de l'article (q < 0,01 et |log2 FC| > 1,5), notre test donne 0 gène en hausse et 0 en baisse pour E. faecalis + 5-A-RU contre 5-A-RU. Les enrichissements de voies (transport vers le RE, endocytose, traitement des protéines) ne sont **pas** rejoués : pas de base de voies hors ligne.

## Lecture
- **P2 tient** sur les données déposées, avec un contrôle de hasard que l'article ne montre pas. Cela soutient l'énoncé que E. faecalis (et non E. coli) change l'expression de ces cinq gènes. Cela ne dit rien du lien avec MR1.
- **P1, lu à la lettre, ne tient pas** : l'ARNm de MR1 n'est pas inchangé, il baisse un peu. **Lecture secondaire, écrite après coup et sans valeur de règle** : cette baisse va dans le sens de l'inférence « post-transcriptionnelle » de l'article (la protéine de surface monte sans que l'ARNm monte) ; elle contredit seulement la formulation « non affecté ». Le verdict enregistré reste NON CONFIRMÉ.
- **Limite de méthode, importante** : 0 gène à q < 0,01 contre une figure de l'article qui en annote plusieurs montre que notre test (Welch sur log2, 3 contre 3) est moins puissant que celui des auteurs, ou que leur comparaison diffère. Nous ne pouvons pas conclure que leur figure 4 est fausse ; nous n'avons pas pu la reproduire avec ce test. Un modèle binomial négatif (DESeq2 ou équivalent) serait le rejeu naturel suivant, à enregistrer à part.
- Documentaire : le réactif est nommé 5-OP-RU dans le texte, 5-A-RU dans le dépôt GEO, « Riboflavin » dans les titres d'échantillons, et décrit en méthodes comme promédicament de 5-A-RU. Le dépôt confirme 6,25 µM (le texte des méthodes écrit 6,25 nM).

## Ce que cela ne montre pas
La reconnaissance par le TCR, les patients, la réponse au PD-1, les souris, les voies. Une seule lignée, un seul jeu.

## Ce que cela ajoute à notre approche
Un cas de plus où l'application de nos règles (règle écrite avant, hasard apparié, verdict à la lettre, lecture secondaire séparée) sépare ce qui tient (P2) de ce qui est formulé trop fort (P1). Sur l'article lui-même, deux défauts de formulation et un test non reproduit, sans remettre en cause son résultat principal in vitro, qui n'est pas dans ces données.
