# RP1 : rejeu de la figure 4A de Birla et al. avec un test binomial négatif (type DESeq2), enregistré avant le run (2026-12-13)

*Rédigé par un modèle de langage (Claude), à la demande du propriétaire (« faire un test plus puissant sur les données de l'article MAIT »). Non relu par un humain. Recherche uniquement, données in vitro (lignée U266), aucune affirmation clinique. Commité avec le script avant le run.*

## Pourquoi
Le premier rejeu (`protocol/MAIT-ENTEROCOCCUS-REPLAY-PREREG.md`, fusionné) utilisait un test de Welch sur log2 : 0 gène aux seuils de la figure 4A, alors que la figure en annote plusieurs. Ce rejeu utilise le type de test qui produit d'ordinaire un tel graphique (binomial négatif, statistique de Wald, ajustement de Benjamini-Hochberg), pour savoir si la figure se reproduit à puissance égale. Le texte de l'article (Méthodes) ne nomme pas l'outil d'analyse ; le séquençage a été fait par Novogene.

## Données
`GSE320009_gene_count_all_samples.txt.gz`, sha256 `c71c5c6b…` (le même fichier, déjà vérifié). Correspondance des colonnes inchangée : A4-6 5-A-RU (« Riboflavin » dans GEO) ; A10-12 E. faecalis + 5-A-RU.

## Méthode (fixée)
`pydeseq2` (version imprimée dans le résultat), plan `~condition` sur les 18 échantillons (6 conditions), lignes entièrement nulles retirées, aucun autre filtre, aucun échantillon exclu ; contraste E. faecalis + 5-A-RU contre 5-A-RU ; Wald, BH, pas de réduction des effets (« shrinkage »).

## Règles
- **R1 (la figure 4A se reproduit-elle ?)** : nombre de gènes avec padj < 0,01 et |log2 FC| > 1,5 (seuils de la légende). **REPRODUIT si ≥ 10**, PARTIEL de 1 à 9, NON REPRODUIT si 0. La figure ne donne pas de nombre ; 10 est fixé ici avant lecture comme « plusieurs gènes annotés ».
- **R2 (« l'ARNm de MR1 n'est pas affecté »)** : CONFIRMÉ si |log2 FC| < 0,585 et padj > 0,05 ; sinon NON CONFIRMÉ. Mêmes bornes que le premier rejeu.
- Descriptif : nombre de gènes à padj < 0,05 ; log2 FC des cinq gènes de l'énoncé P2 dans ce contraste ; listes des gènes appelés. Pas d'enrichissement de voies (pas de base hors ligne).
- Un run, une analyse. Le verdict du premier rejeu (P1 non confirmé, P2 confirmé) n'est pas modifié ; ce rejeu est un second test, rapporté à côté.

## Lecture écrite avant
R1 REPRODUIT : l'écart avec le premier rejeu venait de la puissance du test, pas des données. R1 NON REPRODUIT : la figure ne se retrouve pas sur les comptages déposés avec ce test non plus (cause possible : autre comparaison, autre normalisation, ou erreur). R2 ne teste pas le mécanisme post-transcriptionnel.
