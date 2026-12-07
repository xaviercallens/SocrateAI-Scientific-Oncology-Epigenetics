# Loop D167 Facts — 100% Fresh Human PDAC Spatial Transcriptomics Cohort (`NCBI GEO GSE111672`, `5` Patients / `9` Full Sections, `0` Prior Mentions): Patient-Grouped `LOPO` (`30-2`) Incremental Held-Out OOS Benchmark (`28-5`) of `OrgaSim-Topo` Pillar 3 Mechanistic Paracrine Ligand–Receptor–Target Hyperedges vs Autocrine, Neighbor-Receptor Smoothing, and `B = 200` Expression-Matched Random Non-Cognate Spatial Nulls (`ext/D167`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3` & `24-2`):** `ext_d167_fresh_pdac_gse111672_spatial_lr_hypergraph_summary.psv` holds `268` rows with lowercase boolean `is_control` (`true`/`false`): `67` primary rows (`is_control == false`: `gse111672_section_provenance`, `paracrine_triplet_lopo_summary`, `paracrine_patient_triplet_cell`, `paracrine_patient_macro8_summary`, `paracrine_head_to_head_contrast`, `paracrine_pooled_observed`) and `201` control/QC rows (`is_control == true`: `200` `paracrine_matched_null_draw_200` draws + `1` `gse111672_qc_excluded_section` truncated-file QC row); filter `is_control == false` before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-06-08 (acknowledged REV-2026-12-06-09 / `31-1`) — changed: **`30-1`**: declared one primary metric explicitly prior to running any test (`patient_weighted_LOPO_5fold_delta_spearman_rho`, `Δρ` on `per_section_z` targets, equal weight per patient); **`30-2`**: enforced strict patient-level grouping (`GroupKFold` over `5` distinct `patient_id`s `PDAC-A`/`B`/`D`/`E`/`G` so all `3` same-patient sections of `PDAC-A` and all `3` of `PDAC-B` are held out together with `patient_overlap == 0`), plus a naive `LOSO` leakage diagnostic quantifying within-patient section leakage (`mean LOSO - LOPO = +0.00838`); **`30-3`**: kept ST microarray neighbor-degree/symmetry checks strictly as implementation sanity checks (never scientific findings); **`30-4`**: added **ZERO** new sheaf, FGW, or 2D-Möbius operators, testing instead a genuinely new `OrgaSim-Topo` Pillar 3 mechanistic paracrine ligand–receptor–target hyperedge on a 100% fresh public PDAC cohort (`GSE111672`, `0` prior hits across all `503` `ext_d*` files); not changed: **`30-5`** (`D113`/`D117` Lean 4 `v4.34.1` compile status belongs to the Lean 4 formalization track in sibling package `ext/D169`; zero `.lean` files in `D167`).

## Rule commit seen

Rule commit seen: `90c7015f31461f5c30e9dbdebc9c93dc03a4d214`

## Files opened

- `results/review-feedback/FEEDBACK-REV-2026-12-06-08.md`, `results/review-feedback/FEEDBACK-REV-2026-12-06-09.md`, `results/ext_d163_fresh_pancancer_visium_gse203612_sheaf_ufgw_facts.md`, `sim/writer_selfcheck.py`, `sim/ext_pr_check.py`, and `sim/check_ledger.py` (plus programmatic read-only scan of all `503` `results/ext_d*` files on `origin/main` @ `90c7015` verifying `0` prior hits for `GSE111672`).

## Search record

### 1. Executive Headline (`28-5` Opening Incremental Held-Out OOS Test, `30-1` Primary Metric `Δρ`, `18-1` Strongest Comparator Named First)

1. **Declared Primary Metric (`30-1`) & Outcome Summary:** Primary metric declared prior to evaluation is patient-weighted `5`-fold `LOPO` held-out Spearman **`Δρ`** across `8` canonical PDAC tumor–stroma–immune paracrine triplets `(L_k, R_k, T_k)` (`0` overlap between ligand/receptor and downstream target `T_k`) on **`9` full-transcriptome primary human PDAC ST sections (`2895` unique spots, `19736` common genes) from `5` distinct patients (`PDAC-A/B/D/E/G`)** in 100% fresh `NCBI GEO GSE111672` (`0` prior mentions across `503` `ext_d*` files). Overall outcome: **gains over non-spatial spot-only baseline M0 but ties/loses against matched random spatial-neighbor nulls (honest null for cognate LR specificity)**.
2. **Head-to-Head Against Strongest Non-Null Comparator (`M1_Neighbor_Receptor_Smooth`, Named First per `18-1`/`19-3`):** Across the `8` canonical PDAC triplets (equal-weight patient-level `5`-fold `LOPO`, zero patient overlap), the strongest non-null comparator is **`M1_Neighbor_Receptor_Smooth`** (macro-8 mean `ρ = +0.18296`, median `+0.18067`; secondary non-spatial baseline `M0_Autocrine_Spot_Only` mean `ρ = +0.16480`, median `+0.15591`). **`M2_Paracrine_Cognate_LR_Hyperedge`** achieves macro-8 mean `ρ = +0.16747` (median `+0.16222`): (a) vs strongest comparator **`M1_Neighbor_Receptor_Smooth`**: `mean Δρ = -0.01550` (median `-0.02349`, wins `3/8` triplets, Wilcoxon `p = 0.38281`, `q_BH = 0.76562` across `m = 4` contrasts; patient-level `N = 5`: `mean Δρ = -0.01550`, median `-0.01613`, wins `0/5` patients, `p = 0.06250`, `q_BH = 0.25000`); (b) vs **`M0_Autocrine_Spot_Only`**: `mean Δρ = +0.00266` (median `+0.00557`, wins `5/8` triplets, `p = 0.84375`, `q_BH = 0.84375`; patient-level `N = 5`: wins `3/5`, `mean Δρ = +0.00266`, `q_BH = 0.83333`).
3. **Against `B = 200` Expression-Matched Random Non-Cognate Spatial Hyperedge Nulls (`is_control = true`, ALL `200` Draws in PSV per `24-2`, Floor Notation `26-2`):** Drawing `B = 200` expression-decile-matched random non-cognate neighbor genes from the `5752`-gene disjoint background pool (`0` overlap with any of the `56` triplet genes), the matched random spatial-hyperedge null achieves pooled macro-8 `LOPO` mean `ρ = +0.16357` (median `+0.16244`, `SD = 0.00936`). Observed **`M2_Paracrine_Cognate_LR_Hyperedge`** (`+0.16747`) differs from the matched null mean by `Δρ = +0.00389`, yielding **`p = 0.31343 (rank #63/201)`**; per triplet, **`1/8`** triplets clear `q_BH < 0.05` after `multiplicity (BH-FDR multiple-testing correction)` across `m = 8` triplets.
4. **Strict `30-2` Patient Grouping & Within-Patient Leakage Diagnostic:** Under strict `LOPO_5fold`, `patient_overlap == 0` across every fold (`PDAC-A ST1/2/3` held out together; `PDAC-B ST1/2/3` held out together). Under naive section-level `LOSO_9fold` (which splits same-patient sections of `PDAC-A` and `PDAC-B` across train and test, `patient_overlap = 48`), `M2` section-mean `ρ` shifts by `mean (LOSO - LOPO) = +0.00838`, directly quantifying within-patient section leakage.

### 2. Fresh Cohort Provenance & Transparent QC (`NCBI GEO GSE111672`, `PMID 31932730`, `0` Prior Mentions)

Programmatic scan of all `503` `results/ext_d*` files on `origin/main` (`90c7015`) confirmed **`0` prior hits** for `GSE111672`, `Moncada`, and all GSM accessions. **Transparent QC (`2` forensic data findings documented verbatim):** (1) **`GSM4100727` (`PDAC-F_ST1`) excluded** (`is_control = true` QC row in PSV) because its NCBI GEO `.tsv.gz` file is truncated alphabetically after gene `ETFA` (`5,757` complete gene rows + partial truncated `ETFB` line out of `19,736` genes, missing 70.8% of the transcriptome `F*`–`Z*`); (2) **`GSM4100725` (`PDAC-D_ST1`) deduplicated** across `31` byte-for-byte identical duplicate spot columns (`max |diff| = 0.0` across all `19,736` genes), retaining `429` unique spatial spots. Lattice neighbor-degree and zero-diagonal symmetry values below are implementation sanity checks only (`30-3`), not scientific findings.

| GSM | Patient ID (`30-2` Group) | Section ID | BioSample | Raw Spots | Unique Spots (`Dup Removed`) | Common Genes | Mean Moore Deg (`Sanity`) | QC Status |
| :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| `GSM3036911` | `PDAC-A` | `PDAC-A_ST1` | `SAMN08685558` | `428` | `428` (`-0`) | `19736` | `6.93` | `RETAINED` |
| `GSM4100721` | `PDAC-A` | `PDAC-A_ST2` | `SAMN12867799` | `316` | `316` (`-0`) | `19736` | `6.27` | `RETAINED` |
| `GSM4100722` | `PDAC-A` | `PDAC-A_ST3` | `SAMN12867798` | `288` | `288` (`-0`) | `19736` | `7.26` | `RETAINED` |
| `GSM3405534` | `PDAC-B` | `PDAC-B_ST1` | `SAMN10140132` | `224` | `224` (`-0`) | `19736` | `6.90` | `RETAINED` |
| `GSM4100723` | `PDAC-B` | `PDAC-B_ST2` | `SAMN12867797` | `321` | `321` (`-0`) | `19736` | `6.98` | `RETAINED` |
| `GSM4100724` | `PDAC-B` | `PDAC-B_ST3` | `SAMN12867796` | `242` | `242` (`-0`) | `19736` | `7.03` | `RETAINED` |
| `GSM4100725` | `PDAC-D` | `PDAC-D_ST1` | `SAMN12867795` | `460` | `429` (`-31`) | `19736` | `6.98` | `RETAINED` |
| `GSM4100726` | `PDAC-E` | `PDAC-E_ST1` | `SAMN12867794` | `359` | `359` (`-0`) | `19736` | `7.32` | `RETAINED` |
| `GSM4100728` | `PDAC-G` | `PDAC-G_ST1` | `SAMN12867792` | `288` | `288` (`-0`) | `19736` | `7.15` | `RETAINED` |
| `GSM4100727` | `PDAC-F` | `PDAC-F_ST1` | `SAMN12867793` | `359` | `NA` | `5757` (last=`ETFA`) | `NA` | `EXCLUDED_TRUNCATED_GEO` |

### 3. Per-Triplet `LOPO_5fold` Results (`8` Canonical PDAC Paracrine Triplets vs `M0`, `M1`, and `B = 200` Matched Spatial Nulls)

Every score is patient-weighted `5`-fold `LOPO` Spearman `ρ` (`per_section_z` targets, zero patient overlap). `multiplicity (BH-FDR multiple-testing correction)` adjusts all `m = 8` per-triplet empirical null tests (`B = 200`).

| Triplet (`L -> R -> T`, Strictly Disjoint) | `M0_Autocrine` `ρ` | `M1_NbrReceptor` `ρ` | `M2_CognateLR` `ρ` | `M2 - M0` `Δρ` | `M2 - M1` `Δρ` | Matched Null Mean (`SD`) | Empirical `p` (`26-2`) | `q_BH` (`m=8`) |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| `TGFB_ECM` (`TGFB1,TGFB3` → `TGFBR1,TGFBR2` → `COL1A1,COL1A2,FN1`) | `+0.16647` | `+0.16380` | `+0.18859` | `+0.02212` | `+0.02479` | `+0.15882` (`0.02432`) | `p = 0.07960 (rank #16/201)` | `0.21227` |
| `PDGF_CAF` (`PDGFA,PDGFB` → `PDGFRB,PDGFRA` → `FAP,POSTN,ACTA2`) | `+0.22422` | `+0.24907` | `+0.22772` | `+0.00349` | `-0.02136` | `+0.21267` (`0.01535`) | `p = 0.22886 (rank #46/201)` | `0.45771` |
| `SPP1_MMP` (`SPP1` → `CD44,ITGB1` → `MMP2,MMP9,MMP14`) | `+0.14224` | `+0.14997` | `+0.10349` | `-0.03875` | `-0.04648` | `+0.15572` (`0.02516`) | `p = 0.98507 (rank #198/201)` | `0.98507` |
| `THBS_Matrix` (`THBS1,THBS2` → `CD47,SDC1` → `COMP,SPARC,LOX`) | `+0.22892` | `+0.20172` | `+0.27991` | `+0.05099` | `+0.07818` | `+0.22143` (`0.02029`) | `p <= 1/201 (0.00498; B=200 sets the empirical floor)` | `0.03980` |
| `EGFfam_Epi` (`AREG,HBEGF` → `EGFR,ERBB2` → `CCND1,MYC,KRT19`) | `+0.14535` | `+0.19754` | `+0.17192` | `+0.02657` | `-0.02562` | `+0.14125` (`0.02260`) | `p = 0.06468 (rank #13/201)` | `0.21227` |
| `VEGFA_Endo` (`VEGFA` → `FLT1,KDR,NRP1` → `PECAM1,VWF,CDH5`) | `+0.19226` | `+0.20600` | `+0.15251` | `-0.03974` | `-0.05348` | `+0.17678` (`0.02526`) | `p = 0.86070 (rank #173/201)` | `0.98365` |
| `WNT_Stroma` (`WNT5A,WNT2` → `FZD1,FZD2,LRP6` → `SFRP2,SFRP4,CTNNB1`) | `+0.13314` | `+0.14054` | `+0.14079` | `+0.00765` | `+0.00025` | `+0.13549` (`0.02234`) | `p = 0.39303 (rank #79/201)` | `0.62886` |
| `MDK_Invasion` (`MDK` → `SDC4,LRP1,NCL` → `VIM,TAGLN,TIMP1`) | `+0.08582` | `+0.15506` | `+0.07480` | `-0.01102` | `-0.08026` | `+0.10642` (`0.04385`) | `p = 0.79104 (rank #159/201)` | `0.98365` |

### 4. Per-Patient Macro-8 `LOPO_5fold` Performance (`N = 5` Equal-Weight Patients) & Head-to-Head Contrasts (`m = 4` BH-FDR)

| Patient ID | Sections (`Total Spots`) | `M0_Autocrine` `ρ` | `M1_NbrReceptor` `ρ` | `M2_CognateLR` `ρ` | `M2 - M0` `Δρ` | `M2 - M1` `Δρ` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `PDAC-A` | `3` (`1032`) | `+0.25932` | `+0.27207` | `+0.25572` | `-0.00360` | `-0.01636` |
| `PDAC-B` | `3` (`787`) | `+0.14692` | `+0.16678` | `+0.15554` | `+0.00862` | `-0.01124` |
| `PDAC-D` | `1` (`429`) | `+0.16169` | `+0.18500` | `+0.17969` | `+0.01800` | `-0.00532` |
| `PDAC-E` | `1` (`359`) | `+0.12319` | `+0.12253` | `+0.10640` | `-0.01679` | `-0.01613` |
| `PDAC-G` | `1` (`288`) | `+0.13289` | `+0.16843` | `+0.13998` | `+0.00709` | `-0.02845` |

| Contrast ID (`Scope`) | Candidate vs Comparator | Mean Cand (Med) | Mean Comp (Med) | Mean `Δρ` (Med `Δρ`) | Wins Cand / Comp | Wilcoxon `p` (`q_BH`, `m=4`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M2_vs_M1_NbrReceptor_N8triplets` (`8_triplets`) | `M2_Paracrine_Cognate_LR_Hyperedge` vs `M1_Neighbor_Receptor_Smooth` | `+0.16747` (`+0.16222`) | `+0.18296` (`+0.18067`) | `-0.01550` (`-0.02349`) | `3/8` vs `5/8` | `0.38281` (`0.76562`) |
| `M2_vs_M0_Autocrine_N8triplets` (`8_triplets`) | `M2_Paracrine_Cognate_LR_Hyperedge` vs `M0_Autocrine_Spot_Only` | `+0.16747` (`+0.16222`) | `+0.16480` (`+0.15591`) | `+0.00266` (`+0.00557`) | `5/8` vs `3/8` | `0.84375` (`0.84375`) |
| `M2_vs_M1_NbrReceptor_N5patients` (`5_patients`) | `M2_Paracrine_Cognate_LR_Hyperedge` vs `M1_Neighbor_Receptor_Smooth` | `+0.16747` (`+0.15554`) | `+0.18296` (`+0.16843`) | `-0.01550` (`-0.01613`) | `0/5` vs `5/5` | `0.06250` (`0.25000`) |
| `M2_vs_M0_Autocrine_N5patients` (`5_patients`) | `M2_Paracrine_Cognate_LR_Hyperedge` vs `M0_Autocrine_Spot_Only` | `+0.16747` (`+0.15554`) | `+0.16480` (`+0.14692`) | `+0.00266` (`+0.00709`) | `3/5` vs `2/5` | `0.62500` (`0.83333`) |

### 5. Part B1 Falsifiable Checks (`8/8`) & Part B2 Independent SymPy/Z3 Specs (`8/8`, Separate Tally)

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | 100% fresh GSE111672 PDAC cohort verified with 0 prior hits across all >=500 ext_d* files on origin/main (scanned=503, prior_hits=0) | `PASS` |
| `F2` | Falsifiable (`counted`) | PDAC-F truncated after ETFA (5,757 complete genes) excluded; PDAC-D 31 identical duplicate spots deduplicated (max diff=0.0) (retained=9_sections/5_patients, excluded=1(last_complete=ETFA,n=5757), pdacD_dedup=31(diff=0.0)) | `PASS` |
| `F3` | Falsifiable (`counted`) | Zero overlap between ligand/receptor and target genes across all 8 triplets and disjoint background pool (triplets=8, unique_triplet_genes=56, bg_pool=5752) | `PASS` |
| `F4` | Falsifiable (`counted`) | Perturbing held-out PDAC-A test patient (*100 + 999) leaves training scaler & Ridge weights strictly invariant (max_pert=1313.1, fit_diff=0.00e+00) | `PASS` |
| `F5` | Falsifiable (`counted`) | 5-fold patient-grouped LOPO achieves patient_overlap == 0 across all folds (PDAC-A/B same-patient sections grouped) (lopo_overlap=0, loso_leaky_overlap=48) | `PASS` |
| `F6` | Falsifiable (`counted`) | Anti-duplicate PSV key check has 0 violations and all is_control values are lowercase true/false (checked=268, violations=0) | `PASS` |
| `F7` | Falsifiable (`counted`) | All 200 matched spatial null draws stored in PSV (is_control=true) and disk recomputation matches JSON within 1e-5 (nulls_in_psv=200, max_err=4.64e-07) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero library warnings captured, zero host paths in script, valid 64-hex script SHA-256 (warnings=0, host_hits=0) | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Paracrine_Hyperedge_Interaction_Zero_On_Absent_Ligand_Or_Receptor | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | RowNormalized_Neighbor_Preserves_Constant_Field | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | ZeroDiagonal_Excludes_SelfSpot_From_Neighbor_Ligand | `PASS` |
| `S4` | Z3 (`counted_in_falsifiable_tally=False`) | PatientGrouped_LOPO_Prevents_SamePatient_Leakage_30_2 | `PASS` |
| `S5` | SymPy (`counted_in_falsifiable_tally=False`) | PatientLevel_Aggregation_Invariant_To_SamePatient_Section_Count | `PASS` |
| `S6` | SymPy (`counted_in_falsifiable_tally=False`) | Ridge_Normal_Matrix_Strictly_Positive_For_Alpha_Gt_0 | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical_Null_Rank_Bounds_P_Above_One_Over_201_26_2 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | PerSection_ZScore_Preserves_Exact_Spearman_RankOrder | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). Leakage sentinel (`PDAC-A` perturbed `*100 + 999`, `max_pert = 1313.1`): `train_fit_max_abs_diff = 0.00e+00`. Embedded script SHA-256: `6f4ac38818d0b9507d829ad407380f5a5c85a536ca03fc5a08870e0cfca27c8c`.

## Opposite findings

1. **Spatial Smoothness vs Cognate Ligand Specificity (`18-1` / `19-3`):** At 100-µm legacy ST spot resolution (`GSE111672`), multicellular spots already mix tumor, CAF, and immune cells within a single capture spot (`M0_Autocrine` mean `ρ = +0.16480`), and simple spatial neighbor receptor smoothing (`M1_Neighbor_Receptor_Smooth`, mean `ρ = +0.18296`) captures local tissue architecture without requiring a cognate ligand. Comparing `M2_Paracrine_Cognate_LR_Hyperedge` (`+0.16747`) directly against `M1_Neighbor_Receptor_Smooth` (`mean Δρ = -0.01550`, `q_BH = 0.76562`) and against `B = 200` expression-matched random non-cognate spatial neighbor genes (`null mean = +0.16357`, `p = 0.31343 (rank #63/201)`) cleanly separates true cognate paracrine specificity from generic spatial smoothing.
2. **Small Independent Patient Count (`N = 5` Patients) & Truncated GEO File (`PDAC-F`):** After excluding `GSM4100727` (`PDAC-F_ST1`, truncated alphabetically after `ETFA` with partial `ETFB` row on NCBI GEO) and grouping `PDAC-A` (`3` sections) and `PDAC-B` (`3` sections) strictly at the patient level (`30-2`), only `N = 5` independent patients remain; two-sided patient-level Wilcoxon tests have a discrete minimum `p = 2/2^5 = 0.0625`, so larger multi-patient single-cell-resolution spatial cohorts (e.g., CosMx/Xenium/Visium HD) are needed for high-power single-cell paracrine tests.
3. **Empirical Null Floor (`26-2`):** With `B = 200` matched null draws, any triplet or pooled statistic beating all `200` draws sits at the empirical floor `p <= 1/201` (`0.00498`), which is bounded by `B = 200` rather than resolved to finer tail precision.

## Exploratory

- **Scope & Non-Claim Notice:** `D167` is a purely exploratory computational spatial-transcriptomics benchmark on public primary human PDAC tissue sections (`NCBI GEO GSE111672`, Moncada et al. 2020, *Nature Biotechnology*, `PMID 31932730`). Zero sheaf, FGW, or 2D-Möbius operators were added (`30-4`); zero clinical, diagnostic, therapeutic, or dosing claims are made; zero NHANES data were accessed.

## Corrections after review

*Round REV-2026-12-07-02, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** the section titles and `SAMN*` accessions of `GSM3036911`, `GSM4100721` and the excluded `GSM4100727` (`PDAC-F ST1`) match live GEO; the `200` null draws in the PSV give mean `0.16357`, SD `0.00936`, rank `63/201`, `p = 0.31343`, as stated; `GSE111672` has no earlier hit among the `ext_d*` files on `main`.
- **Reading:** the result is a null. The cognate ligand-receptor hyperedge `M2` (`+0.16747`) does not beat the neighbour-receptor smooth baseline `M1` (`+0.18296`, `Δρ = -0.0155`, wins `0/5` patients) nor the matched random-gene null. Only five patients; do not turn this into a claim about paracrine signalling.
- **Not re-run:** the model fits (`LOPO` folds) were not recomputed from the raw matrices; the check is from the delivered PSV.
