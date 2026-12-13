# Rejeu d'un article récent : la signature « invasion périneurale / lésion nerveuse » est bien enrichie chez les non-répondeurs à l'anti-PD-1, contre le hasard apparié et contre la permutation des patients (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique, aucun conseil médical. Règles `protocol/IMMUNOTHERAPY-SIGNATURE-PNI-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées et poussées avant le run (`d3e2a9d`) ; script `sim/immunotherapy-signature-pni_replay.py` (auto-test 9/9, trois fichiers d'entrée épinglés par sha256). Un run, une analyse (3 min 34 s, CPU). Article : Baruch et al., « Cancer-induced nerve injury promotes resistance to anti-PD-1 therapy », Nature 2025, PMID 40836096, [doi 10.1038/s41586-025-09370-8](https://doi.org/10.1038/s41586-025-09370-8). Données : GEO GSE289743 (comptages bruts, étiquettes) et tableau supplémentaire 1 de l'article. Valeurs : `results/immunotherapy-signature-pni_replay_20261213_result.json` ; journal : `results/immunotherapy-signature-pni_replay_20261213_log.txt`.*

## Énoncé rejoué
R1 (figure 1f de l'article) : « The signature was enriched among the cSCC clinical trial non-responder pretreatment samples (false-discovery rate (FDR) < 0.01) ».

## Verdict (règle écrite avant)
| Mesure | Résultat |
|---|---|
| Échantillons avant traitement | 17 (12 répondeurs, 5 non-répondeurs), 15 patients dont 5 non-répondeurs |
| Gènes de la signature dans l'univers (24 471 gènes) | 31 sur 44 listés (seuil de la règle : 30) |
| **Score d'enrichissement ES (GSEA, positif = non-répondeurs)** | **0,721** |
| **E1** : 10 000 panels au hasard appariés (expression, écart-type) | ES moyen 0,033 ; écart-type 0,309 ; 95ᵉ centile 0,413 ; **p₁ = 0,0001** (aucun panel sur 10 000 n'atteint la signature) |
| **E2** : permutation exacte des étiquettes par patient (3 003 attributions) | 95ᵉ centile 0,587 ; **p₂ = 0,0010** (3 attributions sur 3 003, la vraie comprise) |
| **Verdict R1** | **CONFIRMÉ** |
| « Aussi fort qu'annoncé » (p₁ ≤ 0,01 et p₂ ≤ 0,01) | oui |

Secondaire, descriptif : score simple (moyenne des z-scores), AUC « un non-répondeur a un score plus haut » **0,833** ; contre les panels appariés p 0,002 (95ᵉ centile 0,667) ; contre la permutation des patients p 0,026.

## Témoin positif E3 (pas un énoncé de l'article)
Profil « T-cell-inflamed » de 18 gènes (Ayers 2017), enrichi chez les répondeurs : ES 0,561 ; contre les panels appariés p 0,016 ; **contre la permutation des patients p 0,256**. Le témoin n'est donc retrouvé que contre des gènes au hasard, pas contre la permutation des patients : sur ces 17 échantillons, le test par permutation des patients est peu puissant, et la signature de l'article le passe quand même.

## Vérifications
- **E0** : les comptes GEO sont ceux relevés avant la règle (83 échantillons : 46 et 20 après traitement, 12 et 5 avant).
- **Écarts de description** : l'article annonce 46 gènes, son tableau supplémentaire 1 en liste 44. L'article décrit 56 patients (33 répondeurs, 14 non-répondeurs, 9 exclus) ; le dépôt GEO en contient 39, dont 15 avec un échantillon avant traitement.
- **13 gènes non testés** : 11 petits ARN (snoRNA, scaRNA) et 2 pseudogènes, sous le filtre d'expression (≥ 10 lectures dans ≥ 5 échantillons). La signature testée est celle de ses 31 gènes mesurables ici.

## Lecture
- **L'énoncé de l'article tient dans ses propres données, au seuil qu'il annonce**, et pas seulement parce que « toute signature marche » : aucun des 10 000 panels de même profil d'expression n'atteint son score, et seules 3 des 3 003 façons de répartir les étiquettes entre patients font aussi bien.
- Ce que cela dit : cohérence entre l'énoncé et les données déposées. Ce que cela ne dit pas : que la signature mesure une lésion nerveuse, ni qu'elle prédit la réponse chez d'autres patients.

## Ce qui n'a pas été vérifié
Les trois cohortes externes de la figure 1g (mélanome, estomac) ; les 66 échantillons après traitement ; les expériences chez la souris, l'imagerie, la transcriptomique spatiale ; la définition de la réponse (reprise telle quelle de GEO).

## Limites
- Cinq non-répondeurs, quinze patients, un essai, deux centres : le résultat est exact pour ces données et fragile hors d'elles.
- Notre chaîne n'est pas celle des auteurs : log2(CPM + 1) au lieu de TMM d'edgeR, ES recalculé par notre script et non par le logiciel GSEA ; le type de permutation des auteurs n'est pas précisé dans l'article.
- Univers de gènes et filtre d'expression choisis par nous (avant le run).
- 31 gènes sur 44 : les petits ARN de la signature ne sont pas testés.
- L'appariement des panels porte sur l'expression moyenne et l'écart-type, pas sur le type de gène ni sur la corrélation entre gènes ; E2 couvre ce dernier point.

## Post hoc (remarqué après le verdict ; aucun calcul ajouté, rien ici ne change le verdict)
- Le plus petit p possible sous E2 est 1/3003 ; la valeur obtenue (3/3003) signifie que deux autres répartitions des étiquettes donnent un ES au moins égal. Elles n'ont pas été examinées.
- Deux rejeux du même jour portent sur des signatures « neurales » et la réponse à l'immunothérapie (celui-ci, carcinome cutané ; `results/nrts_replay_20261213_facts.md`, poumon) et les deux passent le contrôle par panels appariés. Ce sont deux articles, deux listes de gènes et deux cancers différents ; le recouvrement des deux listes n'a pas été calculé. Rapprochement à tester par une analyse enregistrée, pas une conclusion.
- Le témoin T-cell-inflamed est moins net que la signature de l'article sur ces échantillons. Aucune lecture biologique n'en est tirée ici (17 échantillons).
