# Loop D176 Facts — Fresh Human CPTAC MS Phosphoproteome vs Total MS Protein vs mRNA Multimodal Ablation (`brca_cptac_2020`, `n = 122` & `gbm_cptac_2021`, `n = 99`) vs `B = 200` Random Same-Size 3-Layer Gene-Set Nulls (`ext/D176`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d176_fresh_cptac_phosphoproteome_multimodal_ablation_summary.psv` holds `4055` rows with lowercase boolean `is_control` (`true`/`false`): `55` observed rows (`is_control == false`: `7` `observed_pooled_model`, `4` `observed_pooled_contrast`, `28` `observed_task_model`, `16` `observed_task_contrast`) and `4000` random-gene null rows (`is_control == true`: `800` `pooled_contrast_null_draw` [`4` contrasts × `200` draws] and `3200` `task_contrast_null_draw` [`4` tasks × `4` contrasts × `200` draws]; `0` duplicate key rows per `24-1`); filter `is_control == false` (and `record_type` by table) before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-03 (carried forward by REV-2026-12-07-04 / 04-1) — changed: **`03-4`** (placed the `B = 200` random same-size 3-layer gene-set null directly in the VERY FIRST headline sentence of Section 1 alongside the curated `32`-gene kinase/signaling panel's reverse and forward ablation deltas, explicitly distinguishing global modality lift from named-panel specificity); not changed: **`03-1`** (close or power the `CCLE` mutation-plus-RNA drug family — `D176` evaluates fresh human CPTAC MS phosphoproteome/protein/mRNA cohorts and touches zero `CCLE` drug-response profiles), **`03-2`** (put "recovery" in the headline of a reused-cohort result — both `brca_cptac_2020` and `gbm_cptac_2021` have `0` prior mentions across all `ext_d*` files on `origin/main`, so neither is a reused cohort), **`03-3`** (tie the next Lean module to a merged-package number — `D176` is an empirical CPTAC multi-omics package containing zero `.lean` files).

## Rule commit seen

Rule commit seen: `8ccb6612fed560edad6372bd96ca6abb5ec6546c`

## Files opened

- `results/review-feedback/FEEDBACK-REV-2026-12-07-03.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-07-04.md`
- `results/ext_d172_cptac_proteogenomic_cna_buffering_oos_facts.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Executive Headline — `03-4` Random-Gene Null FIRST, Strongest Single Modality (`18-1`) & Reverse Ablation (`02-1`)

- **Headline (`03-4` / `LL-16`):** Across two 100% fresh human CPTAC cohorts (`brca_cptac_2020`, `n = 122`; `gbm_cptac_2021`, `n = 99`; `4` MS-protein pathway tasks), the curated `32`-gene kinase/signaling panel's reverse ablation `+TotalProt over Phospho` (`M3 - M2`: `mean Δρ = +0.06786`, `4/4` tasks) does not beat the B=200 random same-size 3-layer gene-set null at alpha=0.05 (random `32`-gene null `mean = +0.06221`, `SD = 0.02406`, `p = 0.37313 (rank #75/201)`, `q_4 = 0.49751`), and its forward `+Phospho over TotalProt` gain (`M3 - M1`: `mean Δρ = +0.02415`, `3/4` tasks) does not beat the B=200 random same-size 3-layer gene-set null at alpha=0.05 (random `32`-gene null `mean = +0.00422`, `SD = 0.01414`, `p = 0.09950 (rank #20/201)`, `q_4 = 0.39801`), while adding MS phosphoproteome onto `RNA + TotalProt` (`M5_All3_DualAlpha - M4_RNA_Plus_Prot_Iso`: observed `mean Δρ = +0.00689`, `2/4` tasks vs random `32`-gene null `mean = -0.00345`, `p = 0.19900 (rank #40/201)`, `q_4 = 0.39801`) shows near-zero or negative net gain globally and on the named kinase panel.
- **Declared Primary Metric (`30-1`):** `5`-fold patient-level held-out CV Spearman **`Δρ`** across **`4` tasks** (`brca_cptac_2020` `n = 122` and `gbm_cptac_2021` `n = 99` × strictly disjoint `CellCycle_MS_6p` and `ECM_Stroma_MS_6p` MS-protein pathway targets; secondary metric: held-out `R²`). Both all `3` feature blocks (`mRNA`, `TotalProt`, `Phospho`) and the `6`-gene target score are standardized strictly inside `tr_idx` via ONE shared top-level leak-free `fit_predict_single_fold(...)`.
- **Strongest Single-Modality Comparator (`18-1`, named FIRST):** **`M1_TotalProt_Only`** achieves pooled `4`-task held-out Spearman **`mean ρ = +0.7378`** (`median = +0.7520`, `SD = 0.0724`, secondary `mean R² = +0.5630`; vs `B = 200` random `32`-gene sets: null `mean ρ = +0.7731`, `p = 0.86567 (rank #174/201)`).
- **All `7` Models Pooled (`4` Tasks, Observed `32`-Gene Kinase/Signaling Panel vs `B = 200` Random Same-Size `32`-Gene Sets from `539` Complete 3-Layer Background Genes):**

| Model | Obs `mean ρ` | Obs `median ρ` | Obs `SD` | Obs `mean R²` | Random `32`-Gene Null `mean ρ` (`SD`) | Empirical `p` (`B = 200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `M0_mRNA_Only` | `+0.6378` | `+0.6244` | `0.0457` | `+0.3813` | `+0.6708` (`SD=0.0470`) | `p = 0.77612 (rank #156/201)` |
| `M1_TotalProt_Only` **(strongest single)** | `+0.7378` | `+0.7520` | `0.0724` | `+0.5630` | `+0.7731` (`SD=0.0322`) | `p = 0.86567 (rank #174/201)` |
| `M2_Phospho_Only` | `+0.6941` | `+0.7211` | `0.1054` | `+0.5017` | `+0.7151` (`SD=0.0451`) | `p = 0.67164 (rank #135/201)` |
| `M3_Prot_Plus_Phospho_Iso` | `+0.7619` | `+0.7809` | `0.0935` | `+0.5962` | `+0.7774` (`SD=0.0320`) | `p = 0.68657 (rank #138/201)` |
| `M3b_Prot_Plus_Phospho_DualAlpha` | `+0.7546` | `+0.7782` | `0.0921` | `+0.5845` | `+0.7752` (`SD=0.0325`) | `p = 0.73632 (rank #148/201)` |
| `M4_RNA_Plus_Prot_Iso` | `+0.7581` | `+0.7784` | `0.0833` | `+0.5824` | `+0.7832` (`SD=0.0298`) | `p = 0.79104 (rank #159/201)` |
| `M5_All3_DualAlpha` | `+0.7650` | `+0.7904` | `0.0925` | `+0.6043` | `+0.7798` (`SD=0.0319`) | `p = 0.64677 (rank #130/201)` |

### 2. Pooled `4`-Contrast Ablation Summary (`4`-Test BH-FDR Family `q_4`; Reverse Ablation FIRST per `02-1`)

| Contrast (`4`-test BH-FDR family) | Obs `mean Δρ` | Obs `median Δρ` | Obs `SD` | Wins (`>0`) | Random `32`-Gene Null `mean Δρ` (`SD`, `max`) | Empirical `p` (`B = 200`) | `q_BH` (`m = 4`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| `C1_Rev_Prot_over_Phospho` (+TotalProt over Phospho (reverse)) | `+0.06786` | `+0.07132` | `0.01876` | `4/4` | `+0.06221` (`SD=0.02406`, max `+0.14275`) | `p = 0.37313 (rank #75/201)` | `0.49751` |
| `C2_Fwd_Phospho_over_Prot` (+Phospho over TotalProt (forward)) | `+0.02415` | `+0.02889` | `0.02296` | `3/4` | `+0.00422` (`SD=0.01414`, max `+0.04458`) | `p = 0.09950 (rank #20/201)` | `0.39801` |
| `C3_DualAlpha_over_Iso_PP` (DualAlpha over Iso (Prot+Phospho)) | `-0.00732` | `-0.00734` | `0.00614` | `0/4` | `-0.00211` (`SD=0.00930`, max `+0.04686`) | `p = 0.71642 (rank #144/201)` | `0.71642` |
| `C4_All3_Dual_over_RNA_Prot` (+Phospho (DualAlpha) over RNA+Prot) | `+0.00689` | `+0.00798` | `0.01765` | `2/4` | `-0.00345` (`SD=0.01250`, max `+0.03194`) | `p = 0.19900 (rank #40/201)` | `0.39801` |

### 3. Per-Task Breakdown (`4` Tasks × `4` Contrasts = `16`-Test BH-FDR Family `q_16`; Strongest Single Modality `M1_TotalProt_Only` & Reverse `C1` First)

| Cohort (`n`) | Target | `M1_TotalProt_Only` | `M0_mRNA_Only` | `M2_Phospho_Only` | `M3_PP_Iso` | `M3b_PP_Dual` | `M4_RP_Iso` | `M5_All3_Dual` | `C1 (M3-M2)` | `C2 (M3-M1)` | `C3 (M3b-M3)` | `C4 (M5-M4)` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- |
| `brca_cptac_2020` (`122`) | `CellCycle_MS_6p` | `+0.7105` | `+0.6120` | `+0.6728` | `+0.7389` | `+0.7389` | `+0.7344` | `+0.7597` | `+0.0661` (`p=0.4378`, `q=0.6994`) | `+0.0284` (`p=0.1542`, `q=0.6994`) | `+0.0000` (`p=0.4776`, `q=0.6994`) | `+0.0252` (`p=0.0647`, `q=0.5174`) |
| `brca_cptac_2020` (`122`) | `ECM_Stroma_MS_6p` | `+0.7992` | `+0.6367` | `+0.7694` | `+0.8460` | `+0.8314` | `+0.8224` | `+0.8210` | `+0.0765` (`p=0.3333`, `q=0.6994`) | `+0.0467` (`p=0.0249`, `q=0.3980`) | `-0.0146` (`p=0.9303`, `q=0.9303`) | `-0.0013` (`p=0.5871`, `q=0.6994`) |
| `gbm_cptac_2021` (`99`) | `CellCycle_MS_6p` | `+0.7936` | `+0.7024` | `+0.7805` | `+0.8230` | `+0.8175` | `+0.8253` | `+0.8426` | `+0.0426` (`p=0.5871`, `q=0.6994`) | `+0.0294` (`p=0.3284`, `q=0.6994`) | `-0.0055` (`p=0.5323`, `q=0.6994`) | `+0.0173` (`p=0.2090`, `q=0.6994`) |
| `gbm_cptac_2021` (`99`) | `ECM_Stroma_MS_6p` | `+0.6478` | `+0.6001` | `+0.5536` | `+0.6399` | `+0.6307` | `+0.6503` | `+0.6366` | `+0.0862` (`p=0.2388`, `q=0.6994`) | `-0.0079` (`p=0.5522`, `q=0.6994`) | `-0.0091` (`p=0.6119`, `q=0.6994`) | `-0.0137` (`p=0.6617`, `q=0.7058`) |

### 4. Live cBioPortal Provenance (`15-3`, `26-3`), Phospho Aggregation & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Fresh Cohort Provenance (`0` prior mentions on `origin/main` across all `ext_d*` files; live cBioPortal `User-Agent: Python-urllib/3.11`, `pageSize = 10000`, `truncated = False`, `seed = 176202612`):**
  - **`brca_cptac_2020`** (`CPTAC-BRCA`): `clinicalDataType = PATIENT` returned `2849` rows across `1` page (`truncated = False`); `clinicalDataType = SAMPLE` returned `1432` rows across `1` page (`truncated = False`); 3-way complete intersection `mRNA ∩ TotalProt ∩ Phospho` = **`122` samples (`122` unique patients)**; phosphoproteome metadata holds `38751` phosphosites across `7122` genes (`mean = 4.16` 100%-complete phosphosites aggregated per panel gene).
  - **`gbm_cptac_2021`** (`CPTAC-GBM`): `clinicalDataType = PATIENT` returned `1900` rows across `1` page (`truncated = False`); `clinicalDataType = SAMPLE` returned `947` rows across `1` page (`truncated = False`); 3-way complete intersection `mRNA ∩ TotalProt ∩ Phospho` = **`99` samples (`99` unique patients)**; phosphoproteome metadata holds `70330` phosphosites across `7522` genes (`mean = 3.94` 100%-complete phosphosites aggregated per panel gene).
- **Gene-Level Phosphoproteome Aggregation & Target Completeness:** For every gene in the `32`-gene kinase/signaling panel and `539`-gene complete 3-layer background universe (strictly disjoint from the `12` target genes), each tumor's gene-level phospho feature is the deterministic unweighted arithmetic mean across all `100%`-complete phosphosites of that gene in that cohort (pure row-wise aggregation, zero target dependence, zero cross-sample scaling prior to fold split, zero imputation). In `CellCycle_MS_6p`, `MCM6` replaces `CCNB1` (`90/99` in `gbm_cptac_2021`) so all `12/12` target MS proteins are `100%` complete in both cohorts.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (counted) | Live cBioPortal paginated clinical-data (PATIENT & SAMPLE, truncated=False, 15-3) and 3-way sample intersections (BRCA n=122, GBM n=99, 0 prior ext_d mentions) | `PASS` |
| `F2` | Falsifiable (counted) | Strict gene-set disjointness (32 kinase/signaling inputs, 12 target proteins, complete 3-layer background >= 400 genes in both fresh cohorts) | `PASS` |
| `F3` | Falsifiable (counted) | Zero missing/NaN values across all 3 layers (mRNA, TotalProt, Phospho) and all 12 target MS proteins in both cohorts (0 imputation) | `PASS` |
| `F4` | Falsifiable (counted) | Real test-fold perturbation leakage sentinel (+1000-sigma X_te and Y_te_raw perturbation through shared fit_predict_single_fold yields 0.0 train-param diff across all 7 models and 20 folds) | `PASS` |
| `F5` | Falsifiable (counted) | Exact parity between SVD LOO-GCV Ridge and sklearn.linear_model.RidgeCV (<1e-13, 100/100 alphas) plus Dual-Alpha LOO <= Iso LOO (40/40 folds) and normal-equation parity (<1e-12) | `PASS` |
| `F6` | Falsifiable (counted) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (counted) | Independent PSV-to-JSON recomputation across ALL 4 pooled contrasts (800 null draws, q_4) and ALL 16 per-task contrasts (3200 null draws, q_16) with max abs(delta) < 1e-5 and 0 rank mismatches | `PASS` |
| `F8` | Falsifiable (counted) | Zero host paths or identity tokens in embedded script and valid 64-hex SHA-256 self-digest | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Dual-alpha 2-block Ridge objective equals rescaled isotropic Ridge on [X1, X2/sqrt(gamma)] | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Centered Ridge LOO leverage satisfies 1 - h == (1 - 1/n)*lam/(s^2 + lam) | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) for B=200 and 1 <= r <= 201 satisfies 1/201 <= p <= 1 | `PASS` |
| `S4` | Z3 (`counted_in_falsifiable_tally=False`) | Reverse minus forward ablation satisfies (M3 - M2) - (M3 - M1) == M1 - M2 | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Incremental ablation contrasts telescope: (M3b - M1) == (M3 - M1) + (M3b - M3) | `PASS` |
| `S6` | SymPy (`counted_in_falsifiable_tally=False`) | 2-block Ridge normal matrix determinant (g1 + a1)*(g2 + a2) is strictly positive | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR capped adjustment satisfies p <= min(1, m*p/r) <= 1 for 1 <= r <= m | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Bounded Spearman correlations in [-1, 1] imply paired Delta-rho in [-2, 2] | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Real test-fold perturbation leakage sentinel (`F4`, perturbing `X_rna`, `X_prot`, `X_phospho`, AND `Y_raw_6g` by `+1000-sigma` across all `20` folds and `7` models): `max_train_param_diff = 0.00e+00`. `sklearn.linear_model.RidgeCV` parity (`F5`): `max |diff| = 1.69e-14`, `100/100` identical alphas; Dual-Alpha `LOO <= Iso LOO` on `40/40` folds (`max normal-eq diff = 1.39e-15`). Full PSV-to-JSON recomputation parity (`F7`, including all `800` pooled + `3200` per-task null draws): `max |delta| = 4.88e-09`, `rank_mismatches = 0`. Embedded script SHA-256: `4014720cdc969c5b1fa974a71eed8c74f9fc83afa732cccdf4f438d7f2a04df6`.

## Opposite findings

1. **Named `32`-Gene Kinase/Signaling Panel vs `B = 200` Random Same-Size 3-Layer Gene Sets (`03-4`, `LL-16`):** Across the `539`-gene complete 3-layer background universe, random `32`-gene sets achieve `M2_Phospho_Only` `mean ρ = +0.7151` vs observed `+0.6941` (`p = 0.67164 (rank #135/201)`), `M3_Prot_Plus_Phospho_Iso` `mean ρ = +0.7774` vs observed `+0.7619` (`p = 0.68657 (rank #138/201)`), and `M5_All3_DualAlpha` `mean ρ = +0.7798` vs observed `+0.7650` (`p = 0.64677 (rank #130/201)`). For `+Phospho over TotalProt` (`C2`), random `32`-gene sets average `Δρ = +0.00422` vs observed `+0.02415` (`p = 0.09950 (rank #20/201)`, `q_4 = 0.39801`); for `+Phospho (DualAlpha) over RNA+Prot` (`C4`), random `32`-gene sets average `Δρ = -0.00345` vs observed `+0.00689` (`p = 0.19900 (rank #40/201)`, `q_4 = 0.39801`). Thus, any incremental MS phosphoproteome signal must be evaluated strictly against genome-wide multi-layer co-variation rather than attributed specifically to the curated kinase panel.
2. **Dual-Alpha Block-Ridge (`M3b`) vs Isotropic Ridge (`M3`) at Moderate Bulk CPTAC `n = 99..122`:** Although Dual-Alpha LOO MSE is strictly `<=` isotropic LOO MSE on `40/40` training folds (`F5`), held-out Spearman `Δρ(M3b - M3)` is `-0.00732` (`median = -0.00734`, `0/4` tasks positive; random `32`-gene null `mean = -0.00211`, `p = 0.71642 (rank #144/201)`, `q_4 = 0.71642`), showing that extra block-penalty tuning variance at `n ~ 100` can offset inner-fold LOO gains out-of-sample.
3. **Target Platform Coupling & Phosphosite Aggregation Limitation:** Both targets (`CellCycle_MS_6p`, `ECM_Stroma_MS_6p`) are MS total-protein pathway scores measured on the same LC-MS proteomics platform as `M1_TotalProt_Only`, which can favor `TotalProt` over `mRNA` and `Phospho` independently of upstream signaling causality. Furthermore, averaging complete phosphosites per gene preserves zero-imputation leak-free comparability across matched gene sets but compresses site-specific activating vs inhibitory phosphorylation dynamics into a single gene-level scalar.

## Exploratory

- **Scope & Research-Only Notice:** `D176` is a `not human-checked`, strictly exploratory computational research package analyzing live public human `CPTAC-BRCA` (`brca_cptac_2020`, `n = 122`) and `CPTAC-GBM` (`gbm_cptac_2021`, `n = 99`) 3-layer (`mRNA`, `Total MS Protein`, `MS Phosphoproteome`) profiles. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `220.10s`.

## Corrections after review

*Round REV-2026-12-07-05, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** the pooled contrasts recompute from the PSV (`C1` `+0.06786`, `4/4`, rank `75/201`, `p = 0.373`; `C2` `+0.02415`, `3/4`, rank `20/201`; `C3` `-0.00732`, `0/4`; `C4` `+0.00689`, `2/4`, rank `40/201`) and the `200` pooled null draws are in the PSV; the cohort sizes `122` (`brca_cptac_2020`) and `99` (`gbm_cptac_2021`) match cBioPortal; neither cohort appears in an `ext_d*` file on `main`.
- **Reading:** nothing beats the random `32`-gene sets; the strongest single modality (total protein, `ρ = +0.738`) is below its own random-gene null (`+0.773`). Phosphoproteome adds little over protein. A null on four tasks and two cohorts.
- **Gene availability:** `n` is the cohort size. Per-gene availability is smaller (for `EGFR`, protein is present in `115` of `122` `brca` samples and phospho in `94` of `99` `gbm`); the package restricts to genes complete in all three layers, and I did not recompute that restriction.
- **Not re-run:** the ridge fits from the raw matrices.
