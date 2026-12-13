# Rejeu d'un article récent : signature « invasion périneurale / lésion nerveuse » et non-réponse à l'anti-PD-1 (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Commité avec le script avant le run.*

## Objet
Baruch et al., « Cancer-induced nerve injury promotes resistance to anti-PD-1 therapy », *Nature* 2025 (PMID 40836096, PMCID PMC12406299, [doi 10.1038/s41586-025-09370-8](https://doi.org/10.1038/s41586-025-09370-8)). Identifiants ouverts à la source (PubMed, Europe PMC texte intégral, GEO).

Données publiques, sans connexion :
- GEO **GSE289743** : comptages bruts (featureCounts) de 83 échantillons FFPE de carcinome épidermoïde cutané, essai néoadjuvant de cémiplimab ; fichier `GSE289743_Raw_counts_RNAseq_18139NR-R.csv.gz` (4,2 Mo) et `GSE289743_series_matrix.txt.gz` (étiquettes).
- Tableau supplémentaire 1 de l'article (`41586_2025_9370_MOESM2_ESM.xlsx`) : la liste des gènes de la signature.

Les trois fichiers sont épinglés par leur sha256 dans le script.

## Énoncé rejoué (mots de l'article)
- **R1** (Résultats, section « Nerve injury dampens anti-PD-1 efficacy », figure 1f) : « we used an independently established and publicly available gene signature developed to assess PNI in cSCC (Supplementary Table 1). The signature was enriched among the cSCC clinical trial non-responder pretreatment samples (false-discovery rate (FDR) < 0.01; Fig. 1f). »
- Méthode de l'article (section « PNI and nerve injury signature ») : « the final gene set consisted of 46 genes » ; GSEA « in the pretreatment trial tumour samples performing 1,000 permutations » ; seuil P < 0,05, sans correction multiple. Le type de permutation (gènes ou étiquettes) n'est pas précisé.

Non rejoués, dit d'avance : les trois cohortes externes de la figure 1g (mélanome, estomac ; autres dépôts), les expériences chez la souris, l'imagerie, la transcriptomique spatiale.

## Ce qui a été regardé avant d'écrire la règle (et rien d'autre)
Formats de fichiers, nombres et étiquettes d'échantillons, présence des gènes. Aucune valeur d'expression par groupe, aucune statistique.
- 83 échantillons, 39 patients : 66 après traitement (46 répondeurs, 20 non-répondeurs), **17 avant traitement (12 répondeurs, 5 non-répondeurs), 15 patients dont 5 non-répondeurs** (deux patients ont deux échantillons avant traitement).
- **Écarts relevés avant tout calcul** : l'article annonce 46 gènes, le tableau supplémentaire 1 en liste **44** ; beaucoup sont de petits ARN (snoRNA, scaRNA) ; **31** passent notre filtre d'expression. L'article décrit 56 patients (33 répondeurs, 14 non-répondeurs, 9 exclus) ; le dépôt GEO en contient 39.

## Question posée
Un jeu de gènes peut paraître « enrichi » pour deux raisons sans rapport avec sa biologie : (a) beaucoup de panels de même profil d'expression le seraient aussi ; (b) avec 5 non-répondeurs, une permutation des gènes ignore que les gènes sont corrélés entre eux et que les patients sont peu nombreux. D'où deux contrôles.

## Méthode (fixée)
- Échantillons : les 17 échantillons avant traitement. Classe 1 = non-répondeurs.
- Gènes : une ligne par symbole (celle au plus grand total de lectures) ; gardés si ≥ 10 lectures dans ≥ 5 des 17 échantillons (filtre sans étiquette). Expression : log2(CPM + 1), CPM sur le total des lectures de l'échantillon.
- Classement des gènes : rapport signal sur bruit de GSEA (non-répondeurs moins répondeurs ; plancher d'écart-type de GSEA). **Statistique : score d'enrichissement ES de GSEA (Kolmogorov-Smirnov pondéré, poids 1), signé ; positif = enrichi chez les non-répondeurs.** C'est la statistique de l'article ; la normalisation (la leur : TMM d'edgeR) et la version de GSEA peuvent différer, dit.
- **E1, panels au hasard appariés** : 10 000 panels de même taille ; chaque gène de la signature est remplacé par un gène du même décile d'expression moyenne et du même tertile d'écart-type (calculés sur les 17 échantillons, sans étiquette), tirage sans remise, signature exclue ; graine 20261213. p₁ = (1 + nombre de panels avec ES ≥ ES observé) / 10 001.
- **E2, permutation des étiquettes par patient** : toutes les façons d'attribuer « non-répondeur » à 5 patients parmi 15 (énumération exacte, 3 003), les deux échantillons d'un même patient restant ensemble ; le classement des gènes est recalculé à chaque fois. p₂ = part des attributions avec ES ≥ ES observé (l'attribution réelle comprise ; plus petit p possible 1/3003).
- **E0 (descriptif)** : comptes d'échantillons par temps et réponse ; nombre de gènes de la signature trouvés.
- **Secondaire, descriptif** : score simple (moyenne des z-scores des gènes de la signature) et AUC « un non-répondeur a un score plus haut qu'un répondeur », avec les mêmes deux contrôles.
- **E3, témoin positif (pas un énoncé de l'article)** : le profil de 18 gènes « T-cell-inflamed » (Ayers et al., J Clin Invest 2017 ; liste écrite dans le script), même test, sens inverse (enrichi chez les répondeurs), graine 20261214. Il dit si ce test, sur ces 17 échantillons, sait retrouver une signature de réponse connue. Il ne change pas le verdict.

## Règle de décision (écrite avant, seuil 0,05, unilatéral)
| Cas | Verdict R1 |
|---|---|
| moins de 30 gènes de la signature dans l'univers | NON CONCLUANT |
| ES ≤ 0 | NON CONFIRMÉ (sens contraire) |
| ES > 0, p₁ ≤ 0,05 et p₂ ≤ 0,05 | **CONFIRMÉ** |
| ES > 0, p₁ ≤ 0,05 et p₂ > 0,05 | **CONFIRMÉ CONTRE DES GÈNES AU HASARD SEULEMENT** (ne résiste pas à la permutation des patients) |
| ES > 0, p₁ > 0,05 et p₂ ≤ 0,05 | **NON SPÉCIFIQUE** (lié à la réponse, mais pas plus qu'un panel apparié) |
| ES > 0, p₁ > 0,05 et p₂ > 0,05 | **NON CONFIRMÉ** |

En plus, descriptif : « aussi fort qu'annoncé » si p₁ ≤ 0,01 et p₂ ≤ 0,01 (l'article écrit FDR < 0,01).

## Lecture écrite avant
- La puissance de E2 est faible : 5 non-répondeurs. **Un « non confirmé » sous E2 n'est pas une réfutation** de la biologie de l'article ; il dit que ces 17 échantillons ne suffisent pas à porter l'énoncé au seuil annoncé. Le témoin E3 aide à lire ce cas : s'il échoue aussi, le test est trop faible ici et le verdict se lit « non décidable sur ces données ».
- Un « confirmé » dit que l'énoncé est cohérent avec les données déposées, pas qu'il est vrai chez les patients.
- 31 gènes sur 44 : la signature testée est amputée de ses petits ARN peu mesurés par ce protocole ; dit.

## Commande exacte
```
python3 -I -B sim/immunotherapy-signature-pni_replay.py --selftest
python3 -I -B sim/immunotherapy-signature-pni_replay.py --run <DATA_DIR> --out results/immunotherapy-signature-pni_replay_20261213_result.json
```
`<DATA_DIR>` : dossier hors dépôt contenant les trois fichiers épinglés. Un run, une analyse, CPU, quelques minutes. Si le script s'arrête sur un détail des données réelles : amendement écrit avant toute correction ; aucune règle changée après lecture d'un résultat.

## Candidats écartés avant celui-ci
- Chevrier et al., Clin Cancer Res 2026 (PMID 41528984), GEO GSE307931 : étiquettes de réponse présentes, mais article fermé (ni PMC ni dépôt ouvert) : la liste de gènes de la signature n'est pas lisible sans abonnement.
- Kimura et al., Commun Med 2026 (PMID 41501359), GEO GSE282471 : pas d'étiquette de réponse dans le dépôt GEO.
- Dugo et al., Ann Oncol 2026 (PMID 42162664), GEO GSE319641 : ni bras ni réponse pathologique dans le dépôt GEO.
