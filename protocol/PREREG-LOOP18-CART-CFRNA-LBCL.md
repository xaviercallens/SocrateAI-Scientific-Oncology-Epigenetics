# Pre-Registration — Loop 18: Pre-Treatment Plasma Cell-Free RNA Tumor Microenvironment Signatures in Anti-CD19 CAR-T Therapy for Large B-Cell Lymphoma (`GSE325315`, 3 Independent Cohorts)

- **Date locked**: `2026-12-22` (written **before** inspecting, downloading counts outcomes, or computing any gene-expression statistic on `GSE325315`)
- **Random seed**: `20261222`
- **Primary article replayed**: C. Loy\*, G. Agun\*, K. Maurer, A. Bosch-Vilaseca, D. Potapova, C. A. Jacobson, J. Ritz, I. De Vlaminck (Cornell University & Dana-Farber Cancer Institute / Harvard Medical School), *"Cell-free RNA signatures derived from the tumor microenvironment predict outcomes of CAR T therapy in large B cell lymphoma"*, ***Cell Reports Medicine***, 15 December 2026 (`103176`, `doi:10.1016/j.xcrm.2026.103176`, `PMID: 43051164`; companion medRxiv preprint `PMID: 41891043`, `PMC13015665`, `doi:10.64898/2026.03.16.26348550`).
- **Public dataset**: NCBI GEO **`GSE325315`** (`GSE325315_counts_raw_cart_paper.csv.gz` + `GSE325315_series_matrix.txt.gz`), `n = 91` pre-treatment EDTA plasma cell-free RNA (cfRNA) profiles from relapsed/refractory large B-cell lymphoma (`MONDO:0968974`; 74% de novo DLBCL `MONDO:0018905`) patients treated with anti-CD19 CAR-T therapy (`NCIT:C126102`) axicabtagene ciloleucel (`NCIT:C120309`; axi-cel) at DFCI across three independent sample cohorts (`Cohort 1`: `n = 28`, `17 R / 11 NR`; `Cohort 2`: `n = 28`, `22 R / 6 NR`; `Cohort 3`: `n = 35`, `25 R / 10 NR`; total `64 R` vs `27 NR` by 1-year `18F-FDG PET/CT` response).
- **Cross-loop scientific bridge (Loop 17 -> Loop 18)**: Loop 17 (`GSE309848`, NCI mCRPC) showed that bulk cellular peripheral blood (*buffy coat*) failed to recapitulate solid-tumor immunotherapy signatures (`H9` null). Loop 18 tests the next-generation liquid-biopsy hypothesis — **acellular blood plasma cfRNA (`UBERON:0001969`)** — auditing both the authors' solid-TME-to-plasma recapitulation claims (`LN_20` vs `FMAC_20`/`TEX_20`, `AUC = 0.73` ML, Cohort 1+2 -> Cohort 3 DE `r = 0.8`) and zero-refit transfer of surviving AureliaDB / OncoGraph panels (`TLS_CXCL13_6`, `LICENSE_4`, `CYT_8`, `ISG_IFN_12`, `MHCI_APM_6`).
- **Non-clinical scope**: Research audit of a public transcriptomic dataset only. No clinical, diagnostic, prognostic, or therapeutic recommendation follows from any outcome.

---

## 1. Pre-Analysis Forensic Observations (From Paper Methods & GEO Metadata Only)

1. **Cohort prevalence & batch structure (`GSE325315_series_matrix.txt.gz`)**:
   - `Cohort 1` (`n = 28`): `17 R (60.7%)`, `11 NR (39.3%)`
   - `Cohort 2` (`n = 28`): `22 R (78.6%)`, `6 NR (21.4%)`
   - `Cohort 3` (`n = 35`): `25 R (71.4%)`, `10 NR (28.6%)`
   - All `91` samples are `tissue: Plasma`, `response` strictly in `{"R", "NR"}`, `batch` strictly in `{"Cohort 1", "Cohort 2", "Cohort 3"}`.
2. **Methodological gap identified in published ML validation**:
   - Loy & Agun et al. evaluated `LN_20` (`median test AUC = 0.73`), `FMAC_20` (`0.65`), `all transcripts` (`0.6125`), and `TEX_20` (`0.525`) using **101-iteration random 70/30 stratified Monte Carlo splits** pooling all 3 cohorts together (mixing Cohorts 1, 2, 3 across train and test), and did **not** report **strict Leave-One-Cohort-Out (LOCO)** ML transfer (`Train on 2 cohorts -> Test frozen on held-out 3rd cohort`) or **plain technical cfRNA baselines** (library depth, detected-gene complexity, platelet/erythrocyte hemolysis contamination).
   - Loop 18 explicitly audits BOTH the authors' exact Monte Carlo CV and strict out-of-cohort LOCO transfer against plain technical baselines and single-gene comparators.
3. **Gene ID mapping & transcription reference**:
   - Raw count matrix uses versioned GENCODE v38 Ensembl IDs (`ENSG...`). Version suffixes are stripped (`ENSG00000223972.5 -> ENSG00000223972`), mapped to HGNC symbols via official Ensembl/GENCODE/NCBI gene annotation (cached locally with SHA-256 receipt), and counts sharing an HGNC symbol are summed prior to normalization. Exact mapping coverage and any missing panel genes will be logged verbatim.
   - Note on minor typo in preprint Methods text: `FMAC` lists `"CLEC14 CD36"` (missing `"A,"`); the official HGNC symbol **`CLEC14A`** is used alongside `CD36` (20 genes total).

---

## 2. Locked Gene Panels & Plain Baselines (Zero Post-Hoc Edits)

### Primary Normalization & Leakage Prevention
- **For descriptive / dual-null module tests (`H1–H4`, `H9`)**: exact edgeR-style TMM-scaled **`log2(TMM-CPM + 1)`** (matching the authors' TMM `log2(CPM)` pipeline), with cohort-demeaned difference `Δ_adj(R − NR)` (OLS slope of `score ~ I(R) + C(cohort)`) as the primary effect statistic so cohort-level batch offsets cannot inflate pooled group differences.
- **For predictive LOCO / CV benchmarks (`H6`, `H7`, `H8`)**: strictly per-sample **`log2(CPM + 1)`** (zero cross-sample TMM leakage!) with feature standardization (`mean`, `std`, `ddof=0`) and hyperparameter selection fit **strictly inside each training fold/cohorts**.
- **For sensitivity invariance (`H10`)**: plain `log2(CPM + 1)`, within-cohort z-standardized `log2(CPM + 1)`, and authors' Tirosh-style expression-bin background-subtracted scores.

### Locked Panels
- **Authors' 3 Li et al. TME Archetype Panels (verbatim from Methods, 20 genes each)**:
  - **`LN_20`** (Lymph Node-like archetype — primary positive target): `TNFRSF25, SELL, PIK3CD, IL16, BIRC3, CCL21, FOXP3, LY9, KLRB1, CD1C, LTB, CD40LG, LAMC2, SIGLEC5, MYBL1, ICOSLG, ATM, PDK1, C5, FCGR2B`
  - **`FMAC_20`** (Fibroblast/Macrophage/Endothelial archetype): `CLEC14A, CD36, STC1, ANGPTL4, JAG1, PALMD, TIE1, ROBO4, SNAI1, ITGB3, CDH5, BCL6B, MMRN2, SPRY4, KDR, DIPK2B, JAG2, APLNR, TPM1, PDGFB`
  - **`TEX_20`** (T-cell exhausted/cytotoxic archetype — authors' reported negative/null archetype in cfRNA): `IDO1, GZMB, TLR8, GZMH, CCL4, CD244, LAG3, GZMA, CXCR6, FASLG, NKG7, CCR5, PRF1, SLAMF7, GZMK, CD8A, C1QA, C1QB, GBP1, FCGR1A`
- **AureliaDB / OncoGraph Cross-Cohort Surviving Panels (verbatim from Loops 2–17)**:
  - **`TLS_CXCL13_6`** (Loop 17 TLS/B-cell module): `CXCL13, MS4A1, CD79A, LAMP3, CCR7, SELL`
  - **`LICENSE_4`** (Loops 8–17 CD4/CD40 helper-licensing module): `CD4, CD40, CD40LG, HLA-DRA`
  - **`CYT_8`** (Loops 2–17 CD8 cytotoxic module): `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG`
  - **`ISG_IFN_12`** (Loops 11–17 type-I/II interferon module): `IFIT1, IFIT2, IFIT3, ISG15, MX1, OAS1, RSAD2, IRF7, STAT1, STAT2, CXCL10, CCL5`
  - **`MHCI_APM_6`** (Loops 11–17 antigen presentation module): `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2`
- **Resistance & Paper-Highlighted Modules**:
  - **`MYELOID_SUPP_8`** (immunosuppressive myeloid/M2 resistance panel, `NR > R`): `STAB1, S100A8, S100A9, S100A12, CD14, CSF3R, FCGR3B, CXCL8`
  - **`PAPER_TOP_POS_6`** (authors' top positively associated transcripts in cfRNA, `R > NR`): `LTB, KLRB1, OSBPL10, IGHD, MS4A1, SPDYC`
- **Technical cfRNA Contamination / Quality Proxies (Plain Technical Baseline)**:
  - `log10_total_counts = log10(sum(raw_counts) + 1)`
  - `n_detected_genes = count(raw_counts > 0)`
  - `platelet_score`: mean `log2(CPM + 1)` of `PPBP, PF4, TUBB1, TREML1`
  - `erythrocyte_score`: mean `log2(CPM + 1)` of `HBA1, HBA2, HBB, ALAS2`
  - `mt_fraction`: sum of `MT-*` counts divided by total counts
- **Single-Gene Plain Baselines**: `LTB`, `MS4A1`, `IGHD`, `OSBPL10`, `SPDYC`, `STAB1`, `CD8A`.

---

## 3. Primary Statistical & Dual-Null Control Rules

- **Dual null controls** (mandatory for every multi-gene panel hypothesis):
  1. **Cohort-stratified label permutation null (`2,000` permutations)**: shuffles `R`/`NR` labels independently within `Cohort 1`, `Cohort 2`, and `Cohort 3` (preserving exact per-cohort response prevalence). One-sided `p_perm_1s = (1 + count(null >= obs)) / 2001` (or `<=` for negative-direction hypotheses).
  2. **Expression-decile-matched random gene-panel null (`2,000` random panels, Venet control)**: samples `2,000` random panels of identical gene count `k` from expressed mapped genes (`mean log2(TMM-CPM + 1) >= 0.5` AND detected in `>= 10%` of samples), matched gene-by-gene to the mean-expression deciles of the target panel. `p_panel_1s = (1 + count(null >= obs)) / 2001`.
- **Paired bootstrap AUROC comparisons**: `2,000` cohort-stratified patient bootstrap resamples (resampling with replacement within each cohort), reporting 95% percentile CI and one-sided paired `p_boot_1s`.
- **Pass rule**: A hypothesis is `CONFIRMED` **only** if all pre-registered thresholds pass. Any partial result is graded `NOT_CONFIRMED` (or `NULL`), with full diagnostics reported transparently.

---

## 4. Ten Pre-Registered Hypotheses (`H1–H10`)

| ID | Design / Cohort Scope | Hypothesis (Direction Locked) | Exact Confirmation Gate |
|---|---|---|---|
| **H1** | `GSE325315`, all `n = 91` (cohort-demeaned) | Replaying Loy & Agun 2026 primary claim: `LN_20` (lymph node-like TME archetype) is elevated in `R` vs `NR` pre-treatment plasma cfRNA. | Cohort-demeaned `Δ(R − NR) > 0`, `p_perm_1s <= 0.05` **AND** `p_panel_1s <= 0.05`. |
| **H2** | `GSE325315`, all `n = 91` (cohort-demeaned) | Zero-refit AureliaDB / Loop 17 transfer into plasma cfRNA: both `TLS_CXCL13_6` and `LICENSE_4` are elevated in `R` vs `NR`. | **Both** `TLS_CXCL13_6` and `LICENSE_4` achieve `Δ(R − NR) > 0`, `p_perm_1s <= 0.05`, **AND** `p_panel_1s <= 0.05`. |
| **H3** | `GSE325315`, all `n = 91` (archetype specificity + AureliaDB `CYT_8`/`ISG`/`MHCI`) | Testing authors' TME-archetype dissociation: `LN_20` outperforms `TEX_20` (`AUROC(LN_20) > AUROC(TEX_20)`) while `TEX_20` fails the positive dual null (`CYT_8`, `ISG_IFN_12`, `MHCI_APM_6`, `FMAC_20` also audited). | Cohort-stratified paired bootstrap `AUROC(LN_20) > AUROC(TEX_20)` with `p_boot_1s <= 0.05` **AND** `TEX_20` fails positive dual null (`p_perm_1s > 0.05` OR `p_panel_1s > 0.05`). |
| **H4** | `GSE325315`, all `n = 91` (resistance + single-gene baselines) | Myeloid immunosuppression resistance in plasma cfRNA: both `STAB1` (authors' M2 marker) and locked `MYELOID_SUPP_8` are elevated in `NR` > `R` (with `PAPER_TOP_POS_6` and single-gene `LTB`/`MS4A1`/`IGHD` comparators reported alongside). | `STAB1` cohort-demeaned `Δ(NR − R) > 0` (`p_perm_1s <= 0.025`) **AND** `MYELOID_SUPP_8` passes dual null (`Δ(NR − R) > 0`, `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025`, Bonferroni for 2 tests). |
| **H5** | `GSE325315`, `Discovery = C1+C2 (n=56)` -> `Validation = C3 (n=35)` | Replaying authors' differential abundance split (`r = 0.80`): BH-FDR `< 0.10` DE genes discovered in Cohorts 1+2 correlate positively in `log2FC` on independent Cohort 3 beyond Cohort-3 label-permutation null. | `>= 20` genes at BH-FDR `< 0.10` in C1+C2, out-of-cohort Pearson `r >= 0.40` on Cohort 3, **AND** Cohort-3 label-permutation `p_perm_1s <= 0.05`. |
| **H6** | `GSE325315`, all `n = 91` (technical cfRNA confounding forensic audit) | `LN_20` association with CAR-T response survives simultaneous multivariable logistic adjustment for `cohort + log10_total_counts + n_detected_genes + platelet_score + erythrocyte_score + mt_fraction`, and is not driven by technical cfRNA depth/hemolysis. | `LN_20` multivariable logistic `beta > 0` with `p_wald_2s <= 0.05` **AND** (`Plain Technical Baseline` LOCO `AUROC < 0.60` OR `LN_20` LOCO beats technical baseline at `p_boot_1s <= 0.05`). |
| **H7** | `GSE325315`, strict zero-refit **Leave-One-Cohort-Out (LOCO)** (`C1`, `C2`, `C3`) | Strict out-of-cohort generalization of `LN_20` (primary: in-fold standardized `L2-Ridge` on per-sample `log2(CPM+1)`; also reporting `L1-LASSO`, unweighted mean, `AureliaDB_4panel`, `Plain Technical Baseline`, and authors' 101-iter random 70/30 MC-CV to quantify optimism gap). | Primary `LN_20` L2-Ridge LOCO mean `AUROC >= 0.68`, all 3 held-out cohorts `> 0.55`, **AND** paired bootstrap `p_boot_1s <= 0.05` vs `Plain Technical Baseline`. |
| **H8** | `GSE325315`, strict nested **LOCO** unbiased transcriptome-wide model | Testing authors' biopsy-naive transcriptome claim (`AUC = 0.6125`) without cohort mixing: top-`50` DE genes selected strictly inside the 2 training cohorts predict the held-out 3rd cohort (L2-Ridge; L1-LASSO reported side-by-side). | Mean nested LOCO `AUROC >= 0.65`, all 3 held-out cohorts `> 0.55`, **AND** paired bootstrap `p_boot_1s <= 0.05` vs `Plain Technical Baseline`. |
| **H9** | `GSE325315`, per-cohort replication (`C1`, `C2`, `C3`) & meta-analysis | `LN_20` replicates consistently in **all 3 cohorts (`3/3`)** with low between-cohort heterogeneity (`I^2`) under random-effects meta-analysis (`TLS_CXCL13_6`, `LICENSE_4`, `MYELOID_SUPP_8` also reported). | `LN_20` has `Δ(R − NR) > 0` and `AUROC > 0.55` in **`3/3` cohorts**, DerSimonian-Laird pooled `p_1s <= 0.05`, **AND** `I^2 < 50%`. |
| **H10** | `GSE325315`, normalization & compositional invariance | Confirmed primary panel signals among `{H1, H2, H4}` retain identical sign and dual-null significance (`p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05`) under both plain `log2(CPM + 1)` AND within-cohort z-standardized `log2(CPM + 1)` (with Tirosh background-subtracted scores also reported). | All confirmed hypotheses among `{H1, H2, H4}` remain confirmed under both alternative normalizations (if none confirmed, `NOT_APPLICABLE / NULL`). |
