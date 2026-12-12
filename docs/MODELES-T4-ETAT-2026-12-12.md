# OrgaCell, CellGemma, OrgaGemma : état des progrès avec le GPU T4 (2026-12-12)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire. Non relu par un humain. Recherche uniquement, aucun usage clinique. Chaque chiffre renvoie à un fichier `results/`; rien n'est ajouté ici qui n'ait été mesuré.*

## Cadre fixé par le propriétaire (2026-12-12)
- Même un faible gain est valable : les modèles (nouvelles versions), les GPU (plus puissants) et les contributions vont améliorer l'approche.
- **CellGemma comme base de connaissances** : une source de savoir très dense, accessible par l'espace latent (parcours, optimisation, techniques vectorielles et plongements), que nous n'avions pas. On continue même avec de faibles gains ou des résultats négatifs, **tant qu'ils sont meilleurs que le hasard** et mieux que « aucune connaissance ».
- Règles qui restent : tout test est enregistré avant son run; une seule analyse; une règle n'est jamais assouplie après un résultat (un échec reste un échec); les nouvelles règles restent indulgentes au départ.

## 1. CellGemma (T4, 16 bits, `google/cellgemma-e4b` commit `6212145e`)
Le critère « mieux que le hasard » se lit dans les contrastes de **spécificité** : la prédiction pour le bon gène éteint contre celle d'un autre gène.

| Jeu de cellules | Résultat enregistré | Spécificité (bon gène contre autre gène) | Fichier |
|---|---|---|---|
| K562 (mélange 0,1) | **PASS** +0,0067 [+0,0039, +0,0095] | modèle seul non significatif; mélange meilleur que le hasard apparié (part du hasard 25 %, p 0,005) | `cellgemma_blend_prior_20261210_*` |
| HepG2 | FAIL +0,0019 [−0,0011, +0,0050] contre la moyenne | **+0,0148 [+0,0113, +0,0184]** | `hepg2_cellgemma_20261208_*` |
| Jurkat | **PASS** +0,0207 [+0,0132, +0,0288] contre la moyenne | **+0,0470 [+0,0380, +0,0566]** | `jurkat_cellgemma_20261209_*` |
| Jurkat, mélange (réplication) | **PASS** +0,0086 [+0,0056, +0,0118] | spécifique +0,0097 | `cellgemma_blend_secondary_jurkat_first_run_20261210_*` |
| Jurkat, 3 contextes | FAIL enregistré +0,0088 [−0,0023, +0,0206] contre la moyenne; mélange secondaire **+0,0084 [+0,0057, +0,0114]** | mauvais gène −0,0010 | PR #388 |
| CD4+ primaires | **FAIL** −0,0069 [−0,0110, −0,0027] | hasard apparié 101 % : **pas mieux que le hasard** | PR #398 |
| iPSC humaines | **FAIL** −0,0093 [−0,0140, −0,0044] | la vraie prédiction bat une prédiction au hasard (p 0,005), mais reste sous la moyenne observée | PR #407 |

**Lecture honnête.** Le modèle porte une information **spécifique au gène** dans trois lignées déjà probablement vues à l'entraînement (K562, HepG2, Jurkat). Sur des cellules plus éloignées, l'information existe encore dans les iPSC (mieux que le hasard) mais pas assez pour améliorer une référence observée, et n'est pas distinguable du hasard dans les CD4+. Le gain en mélange est petit (+0,007 à +0,009) quand il passe. Les modèles futurs sont la raison de continuer, pas une preuve déjà obtenue.

**Exploration non enregistrée (PR #409)** : 3 contextes de contrôle valent environ +0,003 de plus qu'un seul (Jurkat, gain tenu à l'écart +0,0144 contre +0,0110); sur HepG2 le poids 0,3 n'est pas soutenu (+0,0016 à 0,1). **Test enregistré en cours** (PR #411) : iPSC à 3 contextes, 240 lignes.

## 2. OrgaCell (pont avec CellGemma, coupes spatiales)
- Premier pont : tuyauterie validée, **aucune preuve de transfert** (`orgacell_cellgemma_bridge_20261207_*`).
- Signatures **mesurées** : informatives par gène dans la rate et le foie (HepG2 dans la métastase hépatique : **PASS**, p 0,015); K562 dans la moelle saine : FAIL (`orgacell_tissue_match_20261207_*`).
- Ponts spécialisés sur coupes fraîches d'autres donneurs : **les deux ponts testés passent** (p 0,005), lus « génériques »; dans le thymus la lignée assortie mène (`orgacell_bridges_20261208_*`).
- Signatures **prédites** par CellGemma : aucun signal dans le thymus (Jurkat prédit, p 0,975) ni dans le foie (HepG2 prédit, p 0,25, 4,4 % de l'avance mesurée) (`orgacell_tcell_predicted_20261209_*`). Cinq hypothèses d'auto-recherche, aucune retenue (`orgacell_autoresearch1_20261208_*`).
- **Point à améliorer** : la prédiction de CellGemma est mesurable contre les profils de gènes éteints, mais n'a pas encore été utile dans les coupes tissulaires. C'est l'écart que les modèles futurs doivent fermer.

## 3. OrgaGemma (modèle de métastases, patients MSK-MET tenus à l'écart, 4 675 patients)
- v3 (sites) contre un registre d'autopsies : **FAIL**, pas plus proche qu'un profil sans modèle (+0,003 [−0,034, +0,040]) (`orgagemma_v3_sites_20261208_*`).
- v4 (sous-type tumoral ajouté) : **PASS**, AUROC intra-primaire **+0,042 [+0,035, +0,049]** (`orgagemma_v4_subtype_20261208_*`).
- v5 (instabilité) : **PASS**, **+0,029 [+0,020, +0,039]**, meilleur Brier (`orgagemma_v5_holdout_d235_20261210_*`). L'audit du hasard par panel aléatoire (D235) tempère la lecture : plusieurs gains viennent de la taille du panel.
- Réplication colorectale D234 (indice P1, q 0,070 sur DFCI) : **lancée** (PR #412), cohortes SYSUCC et TCGA.

## 4. Chemin vers la « base de connaissances » : l'espace latent (proposition, rien n'est fait)
Pas encore mesuré : aucun résultat de ce document ne porte sur l'espace latent. Étapes proposées, chacune à enregistrer avec un contrôle de hasard et un contraste de spécificité :
1. **Extraire** les représentations internes (couches intermédiaires) pour les 392 gènes éligibles; vérifier qu'elles prédisent la similarité des signatures observées mieux qu'un plongement aléatoire ou qu'un plongement du seul nom du gène.
2. **Recherche de voisins** : pour un gène éteint, retrouver les gènes dont l'effet observé est le plus proche; mesurer le rang contre le hasard (déjà « mieux que le hasard » = critère du propriétaire).
3. **Parcours / optimisation latente** : chercher dans l'espace latent une perturbation qui rapproche un profil d'un profil cible; vérifier sur des profils observés non vus.
4. **Mélange vectoriel** : remplacer le mélange en espace de signatures par un mélange en espace latent, et comparer au mélange actuel (+0,007 à +0,009).
Barrière connue : la fidélité 16 bits contre la référence n'a jamais atteint 0,95 (r 0,359); les résultats se lisent comme ceux de ce modèle, tel qu'il tourne sur le T4.

## 5. En cours, pour le GPU
- GPU : iPSC à 3 contextes (PR #411, `ipsc_ctx3_df1afdc`, 240 lignes, fin attendue vers 22:45 UTC, une seule analyse ensuite).
- CPU : réplication D234 (PR #412).
- Fenêtre GPU : jusqu'à environ 2026-12-13 06:40 UTC (au-delà, demander).
- Décisions du propriétaire en attente : relecture de #409, #407, #398, #388; adresse d'AureliaDB et de Lia; #324, #293/#294, #254.
