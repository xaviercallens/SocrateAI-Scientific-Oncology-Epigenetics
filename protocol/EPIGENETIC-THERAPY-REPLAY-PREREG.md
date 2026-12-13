# Rejeu d'un article récent : méthylation de l'ADN et réponse à l'azacitidine dans les syndromes myélodysplasiques (2026-12-13)

*Rédigé par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil de traitement. Commité avec le script avant le run.*

## Objet
Yang et al., *J Clin Invest* 2026;136(22) (PMID 42809629, doi 10.1172/JCI208317, texte libre PMC13767612) : chez 98 patients atteints de syndrome myélodysplasique (SMD) traités par azacitidine, la méthylation de l'ADN mesurée avant traitement dans les cellules CD34+ de moelle prédirait la réponse (AUC 0,82), alors que l'expression des gènes seule ne le ferait pas.

Données publiques GEO, ouvertes sans compte :
- **GSE281562** (RNA-seq, 83 échantillons, archive de 23 Mo, comptages featureCounts par échantillon) : **rejouée ici**.
- **GSE281610** (méthylation ERRBS, 97 échantillons) : archive de **20 Go**, au-delà de la limite fixée (2 Go). **Non rejouée.**

## Ce qui a été regardé avant d'écrire la règle
Seulement des comptes d'échantillons, des étiquettes et des formats : 83 fichiers ; 76 patients SMD étiquetés (25 « Responder », 51 « NonResp »), 1 patient SMD sans étiquette, 6 témoins sains ; deux plateformes de séquençage (GPL11154 : 8 répondeurs et 18 non-répondeurs ; GPL21290 : 17 et 33) ; fichiers à deux colonnes (identifiant Ensembl Gencode v19, comptage), 57 290 lignes ; les cinq premières lignes de deux fichiers pour le format. **Aucune statistique d'expression n'a été calculée sur les données réelles avant ce commit.** Le script a tourné seulement sur des données synthétiques (auto-test 22/22).

## Énoncés de l'article rejoués
| N° | Énoncé, dans les mots de l'article | Où |
|---|---|---|
| R1 | « While transcriptional profiles alone failed to distinguish responders » ; « PCA based on gene expression profiles could not effectively differentiate between AZA responders and nonresponders » | Résumé ; Résultats, section « Sensitivity to AZA… », figure 4A |
| R2 | « a supervised analysis approach identified only 25 DEGs between the 2 groups » (variation ≥ 1,5 fois, FDR ≤ 0,05) | Résultats, même section, figure 4B |
| R3 | « sensitivity to DNMTi associated with an expression profile characterized by a lower degree of inflammation » | Résultats, même section, figure 4C (GSEA) |

## Énoncés non rejoués (dit d'avance)
Classifieur de méthylation AUC 0,82 ; modèle intégré AUC 0,93 et 0,88 en cohorte externe ; groupe VI à 71 % de réponse ; modèle sans méthylation AUC 0,54. Tous demandent l'archive de 20 Go, les mutations ou les données cliniques, absentes de GSE281562. **Le résultat central de l'article n'est donc pas testé ici.** Ce rejeu teste la moitié « expression » de la comparaison, pas la moitié « méthylation ».

## Préparation (fixée)
- Échantillons : les 76 patients SMD étiquetés. Témoins sains et patient sans étiquette exclus.
- Gènes : au moins 10 lectures dans au moins 20 des 76 échantillons.
- Pour R1 et R3 : log2(CPM + 1), puis z-score de chaque gène **à l'intérieur de chaque plateforme** (aucune étiquette utilisée). Les permutations d'étiquettes se font à l'intérieur de chaque plateforme.
- Graine 20261213.

## R1 : l'expression seule distingue-t-elle les répondeurs ?
- Classifieur : validation croisée à 5 plis, stratifiée (réponse × plateforme), répétée 5 fois. Dans chaque pli d'apprentissage : t de Welch par gène, les 200 gènes de plus grand |t|, score = somme des t × z sur le pli de test. Statistique : AUC moyenne sur les plis de test.
- Hasard : 1 000 permutations d'étiquettes, toute la procédure refaite à chaque fois ; p unilatéral.
- **Règle** : l'énoncé de l'article (« ne distingue pas ») est **CONFIRMÉ** si l'AUC est < 0,65 ou si p > 0,05 ; **RÉFUTÉ** si l'AUC est ≥ 0,70 et p ≤ 0,05 ; **NON CONCLUANT** entre les deux.
- R1b (secondaire, sans verdict) : plus grand |AUC − 0,5| sur les 5 premières composantes principales, avec p par permutation (2 000). C'est le test le plus proche de la figure 4A.
- Contrôle de sensibilité (sans verdict) : étiquettes permutées, puis un écart de 0,4 ou 0,8 écart-type ajouté à 100 gènes chez les « répondeurs » ; 20 tirages chacun. Dit quelle taille d'effet ce classifieur aurait vue avec 76 patients. Sans cela, un « CONFIRMÉ » sur une absence ne vaudrait rien.
- Descriptif : même classifieur avec 50 et 1 000 gènes. Ne change pas le verdict.

## R2 : combien de gènes différentiels ?
- Test binomial négatif de type DESeq2 (`pydeseq2`), plan `~plateforme + réponse` (les auteurs disent avoir tenu compte des lots, sans dire lesquels ; la plateforme est le seul lot visible dans GEO). Gène différentiel : p ajusté ≤ 0,05 et variation ≥ 1,5 fois, dans un sens ou l'autre.
- **Règle** : « peu de gènes » est **CONFIRMÉ** si le nombre est ≤ 125 (cinq fois les 25 de l'article) ; **RÉFUTÉ** s'il est > 250 ; **NON CONCLUANT** entre 126 et 250.
- Descriptif : nombre sans le terme plateforme ; liste des gènes. La liste des 25 gènes de l'article (tableau supplémentaire 10) n'a pas été ouverte : le recouvrement n'est pas testé.

## R3 : moins d'inflammation chez les répondeurs ?
- Panel principal : **Hallmark « Inflammatory Response »** (MSigDB Hallmark 2020, fichier public de la bibliothèque Enrichr, épinglé). Choisi parce que c'est le mot de l'article ; les voies exactes de la figure 4C ne sont pas lisibles dans le texte, écart possible, dit.
- Score : moyenne des z-scores des gènes du panel. Statistique : probabilité qu'un répondeur ait un score plus bas qu'un non-répondeur, calculée dans chaque plateforme, moyenne pondérée par la taille.
- Hasard apparié : **10 000 panels aléatoires** de même taille, appariés gène à gène sur le décile d'expression moyenne et le tertile de détection, pris hors du panel. Permutation d'étiquettes : 2 000.
- **Règle** : **NON CONFIRMÉ** si p de permutation > 0,05 ; **ASSOCIÉ, NON SPÉCIFIQUE** si p ≤ 0,05 mais la part de panels aléatoires qui font au moins aussi bien est > 0,05 ; **CONFIRMÉ ET SPÉCIFIQUE** si les deux sont ≤ 0,05.
- Secondaires, sans verdict : TNF-alpha Signaling via NF-kB, Interferon Gamma Response, Interferon Alpha Response, IL-6/JAK/STAT3 Signaling.

## E0 (descriptif)
Comptes par plateforme et par réponse ; lien plateforme × réponse (Fisher) ; lien sexe × réponse (Fisher ; l'article dit qu'il n'y en a pas).

## Lecture écrite avant
- R1 CONFIRMÉ : dans ces données, un classifieur simple sur l'expression ne prédit pas la réponse. Cela appuie la moitié négative de la comparaison de l'article, dans la limite de ce que le contrôle de sensibilité montre détectable. Cela ne dit rien de l'AUC 0,82 de la méthylation.
- R1 RÉFUTÉ : l'expression seule porte un signal de réponse que l'article dit absent ; la supériorité annoncée de la méthylation serait à réexaminer à méthode égale.
- R2 et R3 : cohérence de l'article avec ses propres données. Une confirmation prouve cette cohérence, pas que l'énoncé est vrai chez d'autres patients.
- Un classifieur différent de celui des auteurs peut donner un autre résultat ; le nôtre est fixé ici et ne sera pas changé après lecture.

## Commande
`python sim/epigenetic_therapy_replay.py --run DATA_DIR --out results/epigenetic_therapy_replay_20261213_result.json` (environnement de travail avec `pydeseq2` ; `DATA_DIR` contient les quatre fichiers épinglés par sha256 dans le script : `GSE281562_RAW.tar`, `GSE281562_family.soft.gz`, `MSigDB_Hallmark_2020.txt`, `gencode.v19.annotation.gtf.gz`). Un run, une analyse. Si le script échoue sur un détail des données réelles : amendement écrit avant toute correction, règles inchangées.

## Candidats écartés
- GSE281610 (méthylation du même article) : 20 Go.
- Thoms et al., Nat Commun 2025 (PMID 40360497), GSE274997 : 1,8 Go de fichiers bisulfite par échantillon, à la limite de taille, et énoncés surtout par région, lourds à rejouer en 40 minutes.
- Yamatani et al., Blood Neoplasia 2025 (PMID 40757392), GSE270621 : faisable (comptages, 26 échantillons), mais venetoclax + décitabine et 5 échantillons après traitement seulement ; gardé comme repli, non utilisé.
