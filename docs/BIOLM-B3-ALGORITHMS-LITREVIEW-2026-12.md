# Revue de littérature et sélection d'algorithmes — Banque étendue JEPA-BioLM B3 & Formalisation Lean 4 (2026-12-20)

*Rédigé le 2026-12-20 par un modèle de langage (Antigravity / Gemini). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Recherche uniquement ; aucune revendication clinique, diagnostique, pronostique ou thérapeutique. Règle pare-feu NBI `F1` : `JEPA-BioLM` est un modèle de code bio-informatique Python (`Plane C`), jamais un prédicteur biologique ni un oracle clinique.*

## 1. Problème diagnostiqué sur les candidats Bio et objectif de la banque B3

L'audit des candidats de la campagne précédente a mis en évidence deux faiblesses structurelles sur le domaine Bio : seulement **3 groupes** en validation dans le jeu d'oracle historique, et un biais de longueur sévère (**75 %** des paires avec `chosen` plus long que `rejected`, souvent dû à des contre-exemples réduits à des stubs d'une ligne). Pour préparer la phase suivante d'entraînement et d'évaluation de `JEPA-BioLM` (compatible avec `protocol/JEPA-BIOLM-B3-REALISTIC-PREREG.md` et la banque `B2` de 36 tâches déjà verrouillée), cette revue sélectionne **36 nouveaux algorithmes** purs en bibliothèque standard Python (`12 train` + `12 validation` + `12 test_ext`), répartis de manière équilibrée sur **4 piliers** (9 algorithmes par pilier) :

1. **Biologie (séquences, phylogénie, expression, écologie)** — 9 algorithmes.
2. **Génétique (génétique des populations, déséquilibre de liaison, sélection, tests multiples)** — 9 algorithmes.
3. **Oncologie (survie, architecture clonale, synergie pharmacologique, microenvironnement tumoral)** — 9 algorithmes.
4. **Épigénétique (méthylation de l'ADN, îlots CpG, horloges épigénétiques, mémoire chromatinienne, spatial)** — 9 algorithmes.

Combinée à la banque `B2` existante (`36` clusters), cette extension `B3` porte le corpus à **72 clusters vérifiés par oracle** (`24 train` / `24 validation` / `24 test_ext`, multipliant par 8 la couverture de validation par rapport aux 3 groupes initiaux), tout en imposant :

- **Zéro prompt vide** (`len(prompt.strip()) >= 150` caractères, signature complète, formule mathématique et cas limites).
- **Équilibre strict de longueur** (`chosen_longer_pct` dans `[40 %, 60 %]`, cible `~50 %`, et `|AUROC_len - 0.50| <= 0.05` en caractères, lignes et jetons) grâce à des contre-exemples *full-length* ne comportant qu'un seul défaut algorithmique réaliste.
- **Zéro contamination** : recouvrement nul avec les 10 fonctions uniques vues à `d3e0aeb` (`frailty_log`, `weight`, `gamma`, `sensitivity`, `cells_for_fraction`, `shrunk_factor`, `from_biology`, `bh_fdr`, `initiation_from_tissue`, `observed_expected`), recouvrement nul avec les 36 identifiants `B2` et les 18 fonctions historiques de `biolm_oracle_verifier.py`, et similarité `difflib < 0.85` vérifiée mécaniquement.
- **Extension formelle Lean 4** (`lean/BioAlgorithms.lean`) prouvant les invariants algébriques clés des quatre piliers (bornes, symétrie, monotonie, positivité) avec transparence explicite sur le statut de compilation (`lake`/`lean` absent sur cette VM CPU).

---

## 2. Corpus bibliographique vérifié en direct (PubMed `esummary` — 2026-12-20)

Toutes les références ci-dessous ont été vérifiées en direct via NCBI E-utilities (`esearch` / `esummary`) le 2026-12-20 ; aucun PMID ni DOI n'est deviné.

| Pilier | Référence | Journal / Année | PMID | DOI | Algorithme / Méthode clé |
|---|---|---|---|---|---|
| Biologie | Needleman SB & Wunsch CD | *J Mol Biol* 1970 | `5420325` | `10.1016/0022-2836(70)90057-4` | Alignement global par programmation dynamique |
| Biologie | Smith TF & Waterman MS | *J Mol Biol* 1981 | `7265238` | `10.1016/0022-2836(81)90087-5` | Alignement local par programmation dynamique |
| Biologie | Kimura M | *J Mol Evol* 1980 | `7463489` | `10.1007/BF01731581` | Distance évolutive à 2 paramètres (K2P) et lien Jukes–Cantor |
| Biologie | Felsenstein J | *J Mol Evol* 1981 | `7288891` | `10.1007/BF01734359` | Modèles évolutifs sur séquences d'ADN |
| Biologie | Saitou N & Nei M | *Mol Biol Evol* 1987 | `3447015` | `10.1093/oxfordjournals.molbev.a040454` | Méthode Neighbor-Joining (matrice Q) |
| Biologie | Sharp PM & Li WH | *Nucleic Acids Res* 1987 | `3547335` | `10.1093/nar/15.3.1281` | Codon Adaptation Index (CAI) |
| Biologie | Robinson MD & Oshlack A | *Genome Biol* 2010 | `20196867` | `10.1186/gb-2010-11-3-r25` | Normalisation RNA-seq TMM (Trimmed Mean of M-values) |
| Biologie | Subramanian A *et al.* | *Proc Natl Acad Sci USA* 2005 | `16199517` | `10.1073/pnas.0506580102` | Gene Set Enrichment Analysis (GSEA) |
| Biologie | Barbie DA *et al.* | *Nature* 2009 | `19847166` | `10.1038/nature08460` | Single-sample GSEA (ssGSEA) |
| Génétique | Lewontin RC | *Genetics* 1964 | `17248194` | `10.1093/genetics/49.1.49` | Déséquilibre de liaison ($D$, $D'$, $r^2$) |
| Génétique | Weir BS & Cockerham CC | *Evolution* 1984 | `28563791` | `10.1111/j.1558-5646.1984.tb05657.x` | Estimateur sans biais de $F_{ST}$ par composantes de variance |
| Génétique | Tajima F | *Genetics* 1989 | `2513255` | `10.1093/genetics/123.3.585` | Statistique $D$ de Tajima (test de neutralité) |
| Génétique | Wright F | *Gene* 1990 | `2110097` | `10.1016/0378-1119(90)90491-9` | Nombre effectif de codons ($N_c$ / ENC) |
| Génétique | Storey JD & Tibshirani R | *Proc Natl Acad Sci USA* 2003 | `12883005` | `10.1073/pnas.1530509100` | Contrôle du FDR et $q$-valeurs génomiques |
| Génétique | Wigginton JE *et al.* | *Am J Hum Genet* 2005 | `15789306` | `10.1086/429864` | Test exact d'équilibre de Hardy–Weinberg (HWE) |
| Génétique | Phipson B & Smyth GK | *Stat Appl Genet Mol Biol* 2010 | `21044043` | `10.2202/1544-6115.1585` | $p$-valeurs de permutation exactes $(b+1)/(m+1)$ |
| Génétique | Martincorena I *et al.* | *Cell* 2017 | `29056346` | `10.1016/j.cell.2017.09.042` | Sélection positive en oncologie par ratio $dN/dS$ |
| Oncologie | Mantel N | *Cancer Chemother Rep* 1966 | `5910392` | *(sans DOI PubMed)* | Test du log-rank de Mantel–Haenszel |
| Oncologie | Chou TC & Talalay P | *Adv Enzyme Regul* 1984 | `6382953` | `10.1016/0065-2571(84)90007-4` | Quantification dose-effet et interactions médicamenteuses |
| Oncologie | Smyth GK | *Stat Appl Genet Mol Biol* 2004 | `16646809` | `10.2202/1544-6115.1027` | Modèles linéaires empiriques de Bayes (`limma` moderated $t$) |
| Oncologie | Royston P & Parmar MK | *BMC Med Res Methodol* 2013 | `24314264` | `10.1186/1471-2288-13-152` | Temps de survie moyen restreint (RMST) |
| Oncologie | Newman AM *et al.* | *Nat Methods* 2015 | `25822800` | `10.1038/nmeth.3337` | Déconvolution cellulaire du microenvironnement tumoral |
| Oncologie | Yadav B *et al.* | *Comput Struct Biotechnol J* 2015 | `26949479` | `10.1016/j.csbj.2015.09.001` | Modèles de synergie pharmacologique Bliss et ZIP |
| Oncologie | Dentro SC *et al.* | *Cold Spring Harb Perspect Med* 2017 | `28270531` | `10.1101/cshperspect.a026625` | Fraction cellulaire cancéreuse (CCF) et architecture sous-clonale |
| Oncologie | Alexandrov LB *et al.* | *Nature* 2020 | `32025018` | `10.1038/s41586-020-1943-3` | Répertoire des signatures mutationnelles (COSMIC) |
| Oncologie | Buscaroli E *et al.* | *Genome Biol* 2025 | `41456010` | `10.1186/s13059-025-03835-9` | Inférence bayésienne et clustering de signatures mutationnelles (BASCULE) |
| Oncologie | Amblard E *et al.* | *Genome Biol* 2025 | `41408313` | `10.1186/s13059-025-03897-9` | Benchmark robuste de déconvolution multi-omique |
| Épigénétique | Gardiner-Garden M & Frommer M | *J Mol Biol* 1987 | `3656447` | `10.1016/0022-2836(87)90689-9` | Détection d'îlots CpG par fenêtre glissante (GC et ratio O/E) |
| Épigénétique | Dodd IB *et al.* | *Cell* 2007 | `17512413` | `10.1016/j.cell.2007.02.053` | Mémoire épigénétique bistable par modification coopérative des nucléosomes |
| Épigénétique | Du P *et al.* | *BMC Bioinformatics* 2010 | `21118553` | `10.1186/1471-2105-11-587` | Comparaison des valeurs Beta et M pour la méthylation de l'ADN |
| Épigénétique | Xie H *et al.* | *Nucleic Acids Res* 2011 | `21278160` | `10.1093/nar/gkr017` | Entropie de méthylation sur motifs d'épialèles |
| Épigénétique | Bock C | *Nat Rev Genet* 2012 | `22986265` | `10.1038/nrg3273` | Analyse statistique et combinaison de régions différentiellement méthylées (DMR) |
| Épigénétique | Horvath S | *Genome Biol* 2013 | `24138928` | `10.1186/gb-2013-14-10-r115` | Horloge épigénétique multi-tissus (transformation d'âge adulte) |
| Épigénétique | Landau DA *et al.* | *Cancer Cell* 2014 | `25490447` | `10.1016/j.ccell.2014.10.012` | Méthylation localement désordonnée (PDR) en hémato-oncologie |
| Épigénétique | Loyfer N *et al.* | *Nature* 2023 | `36599988` | `10.1038/s41586-022-05580-6` | Atlas de méthylation cellulaire et déconvolution cfDNA |
| Épigénétique | Heumos L *et al.* | *Nat Rev Genet* 2023 | `37002403` | `10.1038/s41576-023-00586-w` | Bonnes pratiques d'analyse single-cell et spatiale |
| Épigénétique | Chen X *et al.* | *Nat Methods* 2026 | `43173294` | `10.1038/s41592-026-03366-6` | Paysages spatiaux de colocalisation subcellulaire |

---

## 3. Critères de sélection des 36 algorithmes

Chaque algorithme retenu satisfait simultanément six critères :

1. **Autonomie stdlib déterministe** : implémentable en Python 3.12 pur (`math`, `re`, `statistics`, `collections`) sous `python3 -I -B`, temps d'exécution par oracle `< 0,2 s`.
2. **Densité mathématique non triviale** : implique une programmation dynamique, une optimisation contrainte sur le simplexe, une statistique exacte avec gestion des ex-aequo, ou une transformation non linéaire avec garde-fous numériques.
3. **Défaut sémantique réaliste de même longueur** : chaque contre-exemple conserve la structure et la longueur du code correct mais introduit un bug classique réellement observé dans les pipelines bio-informatiques (ex. absence de clamp à 0 dans Smith–Waterman, omission de la contamination diploïde normale `2*(1 - purity)` dans CCF, division par $k$ au lieu de $\sqrt{k}$ dans la combinaison de Stouffer, oubli de la conservation $a = 1 - u - m$ dans Dodd 2007).
4. **Décontamination stricte** : aucune intersection (ni nominale ni algorithmique) avec `d3e0aeb` (10 fonctions, y compris `bh_fdr` et `observed_expected`), `B2` (36 fonctions) ni `biolm_oracle_verifier.py` (18 fonctions).
5. **Équilibre de partition** : chaque domaine contribue exactement `3 train`, `3 validation` et `3 test_ext`, empêchant toute dérive de domaine entre entraînement et test.
6. **Pont vers la vérification formelle Lean 4** : les invariants algébriques clés des 4 piliers sont formalisés indépendamment dans `lean/BioAlgorithms.lean`.

---

## 4. Matrice complète des 36 algorithmes sélectionnés (`B3`)

| # | `task_id` | Split | Domaine | Fonction Python | Source vérifiée | Défaut sémantique du négatif | Pont Lean 4 (`lean/BioAlgorithms.lean`) |
|---:|---|---|---|---|---|---|---|
| 1 | `biob3_train_needleman_wunsch_score` | `train` | Biologie | `needleman_wunsch_score` | `PMID:5420325` | Première ligne/colonne initialisée à 0 (semi-global) | — |
| 2 | `biob3_train_smith_waterman_score` | `train` | Biologie | `smith_waterman_score` | `PMID:7265238` | Oubli du plancher `0` dans la récurrence locale | — |
| 3 | `biob3_train_shannon_hill_diversity` | `train` | Biologie | `shannon_hill_diversity` | Heumos 2023 `PMID:37002403` | Utilisation de `log2` au lieu de `ln` pour `exp(H)` | — |
| 4 | `biob3_val_jukes_cantor_distance` | `validation` | Biologie | `jukes_cantor_distance` | Kimura 1980 `PMID:7463489` | Oubli du facteur `4/3` (`1 - p` au lieu de `1 - 4p/3`) | `jc69_arg_pos`, `jc69_arg_le_one`, `jc69_arg_antitone` |
| 5 | `biob3_val_kimura_k2p_distance` | `validation` | Biologie | `kimura_k2p_distance` | Kimura 1980 `PMID:7463489` | Confusion transition/transversion (`A<->T` compté transition) | — |
| 6 | `biob3_val_codon_adaptation_index` | `validation` | Biologie | `codon_adaptation_index` | Sharp & Li 1987 `PMID:3547335` | Moyenne arithmétique au lieu de moyenne géométrique | — |
| 7 | `biob3_test_neighbor_joining_qmatrix` | `test_ext` | Biologie | `neighbor_joining_min_pair` | Saitou & Nei 1987 `PMID:3447015` | Facteur `n` au lieu de `(n - 2)` dans $Q_{ij}$ | — |
| 8 | `biob3_test_tmm_norm_factors` | `test_ext` | Biologie | `tmm_log_fold_factor` | Robinson & Oshlack 2010 `PMID:20196867` | Oubli du trimming symétrique de 30 % sur $M$ | — |
| 9 | `biob3_test_ssgsea_enrichment` | `test_ext` | Biologie | `ssgsea_enrichment_score` | Barbie 2009 `PMID:19847166` | Retourne le max ponctuel (GSEA) au lieu de l'intégrale (ssGSEA) | — |
| 10 | `biob3_train_hwe_chi2_stat` | `train` | Génétique | `hwe_chi2_statistic` | Wigginton 2005 `PMID:15789306` | Oubli du facteur 2 dans les hétérozygotes attendus $2pqN$ | `hwe_genotype_sum`, `hwe_het_le_half`, `wahlund_het_deficit_nonneg` |
| 11 | `biob3_train_ld_r_squared` | `train` | Génétique | `linkage_disequilibrium_r2` | Lewontin 1964 `PMID:17248194` | Oubli du carré au numérateur (`abs(D)` au lieu de `D**2`) | `ld_r2_nonneg`, `ld_r2_le_one`, `ld_zero_of_independent` |
| 12 | `biob3_train_wright_hudson_fst` | `train` | Génétique | `wright_fst_biallelic` | Weir & Cockerham 1984 `PMID:28563791` | Facteur 2 au dénominateur au lieu de 4 (`2*pbar*(1-pbar)`) | `wright_fst_nonneg`, `wright_fst_le_one`, `wright_fst_symm`, `wright_fst_eq_zero_iff` |
| 13 | `biob3_val_tajima_d_stat` | `validation` | Génétique | `tajima_d_statistic` | Tajima 1989 `PMID:2513255` | Somme harmonique $a_1$ jusqu'à $n$ inclus au lieu de $n-1$ | — |
| 14 | `biob3_val_watterson_theta_pi` | `validation` | Génétique | `watterson_theta_and_pi` | Tajima 1989 `PMID:2513255` | Dénominateur $n^2$ au lieu de $n(n-1)/2$ pour la diversité $\pi$ | — |
| 15 | `biob3_val_weir_cockerham_fst` | `validation` | Génétique | `weir_cockerham_biallelic_fst` | Weir & Cockerham 1984 `PMID:28563791` | Oubli de la correction de taille finie `1/(n_bar - 1)` sur $a$ | — |
| 16 | `biob3_test_dnds_nei_gojobori` | `test_ext` | Génétique | `dnds_codon_ratio` | Martincorena 2017 `PMID:29056346` | Oubli de la correction de Jukes–Cantor sur $p_N$ et $p_S$ | — |
| 17 | `biob3_test_hwe_exact_pvalue` | `test_ext` | Génétique | `hwe_exact_two_sided_p` | Wigginton 2005 `PMID:15789306` | Oubli du facteur $2^{n_{AB}}$ dans la probabilité exacte | — |
| 18 | `biob3_test_effective_codon_enc` | `test_ext` | Génétique | `effective_number_codons_f2` | Wright 1990 `PMID:2110097` | Oubli de la correction de biais d'échantillon `(n*sum(p^2)-1)/(n-1)` | — |
| 19 | `biob3_train_kaplan_meier_curve` | `train` | Oncologie | `kaplan_meier_survival` | Royston & Parmar 2013 `PMID:24314264` | Retrait des censures avant les événements au même temps $t$ | `km_step_nonneg`, `km_step_le_prev` |
| 20 | `biob3_train_cancer_cell_fraction` | `train` | Oncologie | `cancer_cell_fraction` | Dentro 2017 `PMID:28270531` | Oubli de la contribution diploïde normale `2*(1 - purity)` | `ccf_nonneg`, `ccf_clonal_vaf_eq_one`, `ccf_mono_vaf` |
| 21 | `biob3_train_bliss_drug_synergy` | `train` | Oncologie | `bliss_excess_synergy` | Yadav 2015 `PMID:26949479` | Modèle additif `eff_a + eff_b` au lieu de `eff_a + eff_b - eff_a*eff_b` | `bliss_in_unit_interval`, `bliss_comm`, `bliss_assoc`, `bliss_ge_left` |
| 22 | `biob3_val_rmst_difference` | `validation` | Oncologie | `restricted_mean_survival_time` | Royston & Parmar 2013 `PMID:24314264` | Oubli du dernier rectangle jusqu'à l'horizon $\tau$ | — |
| 23 | `biob3_val_logrank_mantel_haenszel` | `validation` | Oncologie | `logrank_mantel_haenszel_z` | Mantel 1966 `PMID:5910392` | Oubli du facteur hypergéométrique $(n - d)/(n - 1)$ dans la variance | — |
| 24 | `biob3_val_zip_drug_synergy` | `validation` | Oncologie | `zip_synergy_delta` | Yadav 2015 `PMID:26949479` | Signe inversé sur la pente de Hill (`-h` au lieu de `h`) | — |
| 25 | `biob3_test_cosine_mutational_sig` | `test_ext` | Oncologie | `mutational_signature_cosine_fit` | Alexandrov 2020 `PMID:32025018` / Buscaroli 2025 `PMID:41456010` | Normalisation L1 au lieu de norme L2 dans le cosinus | — |
| 26 | `biob3_test_nnls_tme_deconv` | `test_ext` | Oncologie | `simplex_deconvolve_tme` | Newman 2015 `PMID:25822800` / Amblard 2025 `PMID:41408313` | Oubli de la projection sur le simplexe ($\sum w_i = 1, w_i \ge 0$) | — |
| 27 | `biob3_test_eb_moderated_t` | `test_ext` | Oncologie | `empirical_bayes_moderated_t` | Smyth 2004 `PMID:16646809` | Mélange de variances sans poids `d0 / (d0 + df)` | — |
| 28 | `biob3_train_beta_to_m_value` | `train` | Épigénétique | `methylation_beta_to_m` | Du 2010 `PMID:21118553` | Utilisation de `ln` au lieu de `log2` pour la M-value | `beta_nonneg`, `beta_lt_one`, `beta_mono_meth` |
| 29 | `biob3_train_cpg_island_scanner` | `train` | Épigénétique | `scan_cpg_islands_ggf` | Gardiner-Garden & Frommer 1987 `PMID:3656447` | Oubli de la fusion des fenêtres chevauchantes qualifiées | `cpg_oe_nonneg`, `cpg_oe_zero_of_no_cg` |
| 30 | `biob3_train_methylation_entropy` | `train` | Épigénétique | `methylation_pattern_entropy` | Xie 2011 `PMID:21278160` | Oubli de la division par le nombre de CpG $b$ | — |
| 31 | `biob3_val_horvath_clock_age` | `validation` | Épigénétique | `horvath_epigenetic_age` | Horvath 2013 `PMID:24138928` | Formule linéaire appliquée aux valeurs négatives ($x < 0$) | — |
| 32 | `biob3_val_pdr_disordered_reads` | `validation` | Épigénétique | `proportion_discordant_reads` | Landau 2014 `PMID:25490447` | Inclusion des lectures courtes (`len < 4` CpGs) dans le dénominateur | — |
| 33 | `biob3_val_dmr_stouffer_z` | `validation` | Épigénétique | `stouffer_region_zscore` | Bock 2012 `PMID:22986265` | Division par $k$ au lieu de $\sqrt{k}$ dans la statistique de Stouffer | — |
| 34 | `biob3_test_dodd_nucleosome_rhs` | `test_ext` | Épigénétique | `dodd_chromatin_feedback_rhs` | Dodd 2007 `PMID:17512413` | Oubli de la conservation $a = 1 - u - m$ (utilise `1 - u` et `1 - m`) | `dodd_inward_u`, `dodd_inward_m`, `dodd_inward_a` |
| 35 | `biob3_test_methylation_deconv_atlas` | `test_ext` | Épigénétique | `methylation_atlas_fractions` | Loyfer 2023 `PMID:36599988` | Inclusion des fragments mixtes `X` (`0,25 < r < 0,75`) dans les reads `U` | — |
| 36 | `biob3_test_spatial_moran_i` | `test_ext` | Épigénétique | `spatial_moran_i_stat` | Chen 2026 `PMID:43173294` / Heumos 2023 `PMID:37002403` | Oubli du facteur d'échelle $N / S_0$ dans l'indice de Moran | — |

---

## 5. Couverture formelle Lean 4 associée (`lean/BioAlgorithms.lean`)

En complément de la banque Python exécutable, le module [`lean/BioAlgorithms.lean`](../lean/BioAlgorithms.lean) formalise **33 théorèmes algébriques** (et **17 définitions scalaires** séparées) couvrant les 4 piliers (Hardy–Weinberg et déficit de Wahlund, $F_{ST}$ de Wright, bornes de $r^2$ en déséquilibre de liaison, positivité de l'argument Jukes–Cantor, monotonie de Kaplan–Meier, monotonie et identité clonale de la CCF, propriétés d'intervalle/commutativité/associativité/dominance du modèle de Bliss, bornes et monotonie des valeurs Beta de méthylation, non-négativité du ratio CpG O/E, conditions rentrantes du simplexe de Dodd 2007, plus les bornes statistiques transversales $F_1 \le \frac{p+r}{2}$, plancher exact de Phipson–Smyth et bornes de $I^2$ de Cochran).

> **Divulgation honnête sur la chaîne d'outils Lean 4** : `lean` / `lake` / `elan` ne sont **pas installés** sur cette VM CPU. Le fichier `lean/BioAlgorithms.lean` a été audité statiquement (`0` jeton interdit, compatibilité syntaxique `Mathlib v4.34.1`, séparation stricte `def`/`theorem`, aucune modification du SHA-256 gelé de `JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`), et attend sa compilation officielle (`lake env lean` + `sim/lean_gate_file.py` + `#print axioms`) sur l'hôte disposant du noyau Lean 4.
