# Pre-Registration — Loop 20: Multi-Modal Audit of Plasma Epigenomics (`cfChIP-seq`/APEX), Mouse Escape RNA-seq, and Single-Cell Metastasis in Tarlatamab-Treated SCLC (`GSE324850`)

- **Date**: `2026-12-25`
- **Status**: Locked BEFORE computing any patient expression statistic or hypothesis test (`IM-01`..`IM-07` compliant).
- **Scope**: Strictly non-clinical computational audit of public NCBI GEO datasets. Zero diagnostic, prognostic, or therapeutic claims.
- **Target Publication**: D. Vasseur\*, S. Saito\*, G. S. Gulati\*, ..., M. G. Oser, S. C. Baca, M. L. Freedman, *"Transcription factor subtype governs response and resistance to DLL3-directed T cell engagement in small cell lung cancer"*, ***Cancer Cell***, 23 Nov 2026 (`PMID: 43072366`, `doi: 10.1016/j.ccell.2026.10.015`; NIH-PMC preprint `PMC13082099` / `PMID: 41993528`; companion APEX plasma epigenomics paper `PMC13692620` / `PMID: 42926946`).
- **Prior Runs on `origin/main`**: `0` hits for `GSE324850`, `GSE324733`, `GSE324848`, `GSE324849` (verified fresh in AureliaDB and OncoGraph).

## 1. Pinned Input Datasets & SHA-256 Provenance (`7` GEO Files across `3` SubSeries of `GSE324850`)

1. **`GSE324733`** (Human plasma `cfEpigenome` + `APEX` inferred gene expression + `LPWGS` tumor fraction `TFx`, `177` samples = `10` Healthy + `167` longitudinal draws across `46` DFCI patients: `40` `de novo SCLC`, `2` `transformation SCLC`, `3` `NEC`, `1` `carcinoid`; `38` Baseline `C1D1`, `32` paired `C1D1 -> C1D15`, `30` detectable `C1D1 TFx >= 0.02` pairs):
   - `GSE324733_series_matrix.txt.gz`: `56,251` bytes, SHA-256 `d55e8db7a29828df5ecca4687b36704841602616da02481bcd1c99715623b0a4`
   - `GSE324733_APEXinferredGEXP_tarlatamab.txt.gz`: `25,991,237` bytes, SHA-256 `62163a8e5cc580d66afa1430cc093863c20f25ab04be6320550355c9808767f4` (`18,493` genes × `177` columns; `15` genes with any `NA` dropped cleanly -> `18,478` complete zero-NA genes; `0` NAs in any target panel gene).
2. **`GSE324848`** (Humanized `CD3` mouse `1014P2` SCLC tarlatamab-escape bulk RNA-seq, `7` samples: `2` parental `1014P2`, `2` resistant `Tarlaesc2`, `2` in vivo `PBS` grafts, `1` in vivo resistant `Tarla03_1` graft):
   - `GSE324848_series_matrix.txt.gz`: `3,589` bytes, SHA-256 `497d86e54d6198cbce8908f834c39b060c33ba350b9dea4cda45bd0ea7a13952`
   - `GSE324848_gene_count.txt.gz`: `2,318,413` bytes, SHA-256 `a3da315e0cc0b47d510c6c36df94d58b25f36d018f8b5f3494773ed9194ecc44`
3. **`GSE324849`** (Human tarlatamab-resistant adrenal metastasis 10x single-cell RNA-seq from Patient `7373`, `1,957` barcodes × `36,601` features, CellRanger 8.0.1):
   - `GSE324849_barcodes.tsv.gz`: `11,061` bytes, SHA-256 `9fba653d5fe50043733cced53233f300d43de8e86c64f7b91cd62fd2d802b627`
   - `GSE324849_features.tsv.gz`: `333,437` bytes, SHA-256 `d7d397fcd6fd2d70d973370aba5d3b8a0aca96e168aaa68be0b766e44e2df554`
   - `GSE324849_matrix.mtx.gz`: `19,979,950` bytes, SHA-256 `22adfaee139dcc133a83bd116b429a80fc89d52450d2850478f616adcdd0233c`

## 2. Control-Only Preflight (`IM-01` & `IM-02`, Healthy_1..10 Only)

- Executed strictly on `Healthy_1..10` (`18,482` non-NA rows in Healthy, zero patient expression values touched):
  - **`IM-02` matched-panel-only null inflation**: `0.13` at nominal `alpha = 0.05` (demonstrating inter-gene correlation in plasma epigenomes and mandating strict **Dual-Null Conjunction**: BOTH `p_perm` AND `p_panel` must pass).
  - **`IM-01` planted `+0.8 SD` feasibility**: power = `0.96` (`>= 0.80` bar passed).

## 3. Locked Gene Panels (Verified 100% Present Before Run)

- **`SCLC_NE_6`**: `ASCL1, INSM1, DLL3, CHGA, SEZ6, NEUROD1` (`6/6` in APEX, Mouse, scRNA)
- **`NEUROD1_PROG_4`**: `NEUROD1, NEUROD4, TCF15, NHLH1` (`4/4` in APEX, Mouse, scRNA — authors' Fig. 3B NEUROD1 program)
- **`PROLIF_10`**: `MKI67, TOP2A, CDK1, CCNB1, CCNB2, BIRC5, AURKA, AURKB, PCNA, UBE2C` (`10/10` AureliaDB locked)
- **`CYT_8`**: `CD8A, CD8B, PRF1, GZMA, GZMB, IFNG, CD3E, CD247` (`8/8` AureliaDB locked)
- **`ISG_IFN_12`**: `IFIT1, IFIT2, IFIT3, ISG15, MX1, MX2, OAS1, OAS2, STAT1, IRF7, CXCL10, DDX58` (`12/12` AureliaDB locked)
- **`TREG_EXH_7`** (APEX human, `FOXP3` absent in APEX): `IL2RA, CTLA4, PDCD1, LAG3, HAVCR2, TIGIT, TOX` (`7/7`); **`TREG_EXH_8`** (Mouse & scRNA): `TREG_EXH_7 + FOXP3` (`8/8`)
- **`STROMA_6`**: `COL1A1, COL1A2, FAP, FN1, POSTN, ACTA2` (`6/6` AureliaDB locked)
- **`WNT_9`**: `AXIN2, LGR5, ASCL2, NKD1, MYC, CCND1, TCF7, LEF1, CTNNB1` (`9/9` AureliaDB locked)
- **`TLS_5`** (APEX human, `CD79A` absent): `CXCL13, MS4A1, CCR7, LAMP3, CCL19` (`5/5`); **`TLS_CXCL13_6`** (Mouse & scRNA): `TLS_5 + CD79A` (`6/6`)
- **`MHCI_APM_6`** (scRNA): `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2` (`6/6`); **`MHCI_APM_5_MM`** (Mouse orthologs): `H2-K1, H2-D1, B2m, Tap1, Tap2` (`5/5`)
- **`LICENSE_4`** (scRNA): `CD4, CD40, CD40LG, HLA-DRA` (`4/4`); **`LICENSE_4_MM`** (Mouse orthologs): `Cd4, Cd40, Cd40lg, H2-Aa` (`4/4`)

## 4. Statistical Engine & Global Rules

- **Seed**: `20261225` | **Permutations (`B_perm`)**: `2,000` (`p_floor = 1/2001 = 0.000500`) | **Expression-decile-matched random panels (`B_panel`)**: `2,000` (without-replacement within each decile from the active non-target pool) | **Paired/patient bootstrap (`B_boot`)**: `2,000`.
- **Panel scoring**: Per-gene standardized z-score across the analysis cohort (or log2 difference for paired/two-group contrasts; sensitivity check in `H10`), averaged across panel members.
- **Four-word verdicts (`IM-03`)**: `CONFIRMED`, `NOT_CONFIRMED`, `REFUTED`, `INCONCLUSIVE`. `REFUTED` applies when a directional primary effect is significantly in the *opposite* direction (`p_perm_opp <= alpha` AND `p_panel_opp <= alpha`) or fails a pre-locked contradiction gate.

## 5. Ten Pre-Registered Hypotheses (`H1–H10`)

| ID | Modality & Unit | Primary Pre-Registered Test & Plain Baseline | Confirmation Bar (`CONFIRMED`) |
|---|---|---|---|
| **H1** | `GSE324733` Baseline `C1D1` (`n=38`) vs `Healthy` (`n=10`) | `SCLC_NE_6` and `PROLIF_10` elevation in SCLC plasma (`Δ > 0`, `AUROC`). Secondary diagnostic: `TFx < 0.05` vs `TFx >= 0.05`. | BOTH panels achieve `Δ > 0`, `AUROC >= 0.80`, `p_perm_1s <= 0.025`, AND `p_panel_1s <= 0.025` (Bonferroni `0.05/2`). |
| **H2** | `GSE324733` Baseline `C1D1` (`n=38`) | Lineage specificity of `ASCL1 -> DLL3` **AFTER partialling out `LPWGS TFx`** (Freedman–Lane OLS residuals) vs `NEUROD1 -> DLL3 | TFx` and `2,000` decile-matched random genes. | `r_part(ASCL1, DLL3 | TFx) > 0`, `p_perm_1s <= 0.025`, `p_panel_1s <= 0.025`, AND `Δr = r(ASCL1,DLL3|TFx) - r(NEUROD1,DLL3|TFx) > 0` (`p_boot_1s <= 0.025`). |
| **H3** | `GSE324733` Paired `C1D1 -> C1D15` (`n=32` all; `n=30` with `TFx_C1D1 >= 0.02`) | Baseline `ASCL1` & `DLL3` predicting early molecular clearance `Y = -log2((TFx_C1D15 + 0.005)/(TFx_C1D1 + 0.005))` **adjusted for Baseline `TFx`**, AND `AUROC(drop>=50%)` vs plain Baseline `TFx` (`max(0.50, AUROC_TFx)`). | At least `1/2` (`ASCL1` or `DLL3`) passes Bonferroni `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025` on `TFx`-adjusted clearance (`r_part > 0`) AND numerically beats plain `TFx` on `drop>=50%` (`ΔAUROC > 0`). |
| **H4** | `GSE324733` Paired `C1D1 -> C1D15` (`n=32` pairs) | Longitudinal tumor-program drop `Δ(C1D15 - C1D1) < 0` for `SCLC_NE_6` and `PROLIF_10` (paired sign-flip + matched panels) AND `TFx`-coupled vs `ΔTFx = 0` intercept OLS decomposition (`r(Δpanel, ΔTFx)`). | BOTH `SCLC_NE_6` and `PROLIF_10` show `Δ < 0` with `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025`, AND `r(ΔSCLC_NE_6, ΔTFx) > 0` (`p_perm_1s <= 0.025`). |
| **H5** | `GSE324733` All `167` draws (`46` patients) + `32` `C1D1->C1D15` pairs | **Forensic `1 - TFx` leukocyte-dilution audit**: test whether immune/exhaustion panels (`CYT_8`, `TREG_EXH_7`, `ISG_IFN_12`, `TLS_5`) are **negatively correlated with `TFx`** (`r < 0`, patient-block permutation + matched panels, Bonf `0.0125`), and report `Δ(C1D15 - C1D1)` at `ΔTFx = 0` (OLS intercept). | At least `2/4` immune panels show significant negative `TFx` correlation (`r < 0`, `p_perm_1s <= 0.0125` AND `p_panel_1s <= 0.0125`), confirming compositional `1 - TFx` leukocyte-dilution confounding in plasma epigenomes. |
| **H6** | `GSE324733` Index patients `6527` (`C9D1 vs C1D4`, `TFx 0.574 vs 0.414`) & `5685` (`C14D15 vs C1D1`, `TFx 0.596 vs 0.578`) | Quantitative single-patient verification of published acquired resistance shifts vs `2,000` expression-matched random panels (`N = 2` forensic check, NOT population inference): `6527` `NEUROD1_PROG_4`↑ + `DLL3`↓; `5685` isolated `DLL3`↓ with muted `|ΔASCL1|` and `|ΔNEUROD1|`. | In `6527`: `NEUROD1_PROG_4` `p_panel_1s <= 0.025` AND `DLL3` decile rank `<= 0.05` (drop); AND in `5685`: `DLL3` decile rank `<= 0.05` (drop) with `|z_ASCL1| < 1.5` and `|z_NEUROD1| < 1.5`. |
| **H7** | `GSE324848` Humanized `CD3` mouse SCLC RNA-seq (`7` samples) | Tarlatamab escape line `Tarlaesc2` (`n=2`) vs parental `1014P2` (`n=2`) on `log2(CPM+1)`: `NEUROD1_PROG_4`↑ AND `ASCL1+DLL3`↓ vs `2,000` matched mouse random panels (`p_panel_1s <= 0.025` each), plus in vivo `Tarla03_1` vs `PBS` (`n=2`) concordance & immune (`CYT_8`, `LICENSE_4_MM`, `MHCI_APM_5_MM`, `TREG_EXH_8`) diagnostics. | BOTH `NEUROD1_PROG_4`↑ (`p_panel_1s <= 0.025`) AND `Ascl1+Dll3`↓ (`p_panel_1s <= 0.025`) in `Tarlaesc2 vs 1014P2` AND matching sign in vivo (`Tarla03_1 vs PBS`). |
| **H8** | `GSE324849` Human scRNA-seq (`1,957` barcodes, Patient `7373` adrenal metastasis, `N = 1` patient explicitly disclosed) | Strict QC (`UMI>=500`, `genes>=200`, `MT%<20%`), mutually exclusive compartment classification (`Malignant_SCLC`, `T_cell`, `Myeloid`, `B_cell`, `Stromal`). Test: (a) `MHCI_APM_6` suppressed in pure `Malignant_SCLC` vs `Immune` (`Δ < 0`, `p_panel_1s <= 0.025`), (b) `TREG_EXH_8` enriched in pure `T_cell` vs non-T (`Δ > 0`, `p_panel_1s <= 0.025`), plus exact `% DLL3+`, `% ASCL1+`, `% NEUROD1+`, `% EZH2+`, `% FOXP3+`, and `LICENSE_4` diagnostics. | BOTH `H8a` (`MHCI_APM_6` lower in `Malignant_SCLC` vs `Immune`, `p_panel_1s <= 0.025`) AND `H8b` (`TREG_EXH_8` higher in `T_cell` vs non-T, `p_panel_1s <= 0.025`), with `>= 100` QC-pass cells in both `Malignant_SCLC` and `T_cell`. |
| **H9** | `GSE324733` `de novo SCLC` only (`n=40` patients; `33` `C1D1`, `27` paired `C1D1->C1D15`) + AureliaDB `TFx` polarity map | Sensitivity test excluding `NEC`, `carcinoid`, and `EGFR-transformed SCLC` across `H1–H4`, PLUS full `TFx` polarity map (`r(panel, TFx)`) across `PROLIF_10, WNT_9, CYT_8, ISG_IFN_12, STROMA_6, TREG_EXH_7`. | `100%` verdict preservation on `H1–H4` in `de novo SCLC` only (`de_novo_matches_all == True`) AND `PROLIF_10` positively tracks `TFx` (`r > 0`, `p_perm_1s <= 0.025`, `p_panel_1s <= 0.025`). |
| **H10** | Full multi-modal provenance, `IM-07`, control calibration, & normalization invariance | Exact SHA-256 match on all `7` files, `0` bad rows, `167/167` exact metadata match, `0` duplicate `(patient, timepoint)` entries, `IM-01` Healthy power `>= 0.80`, AND invariance of primary `H1`/`H2`/`H4` sign + significance under within-sample rank/z-normalization (`sample-z` sensitivity). | All mechanical integrity checks pass `100%` AND `H1`/`H2`/`H4` verdicts remain invariant under sample-z normalization. |


---

## 6. Transparent Goldfish-Audit Amendments (v1.1.0, 2026-12-25)

Following zero-context independent Goldfish review (`d4fede51`, 7 blocking + 4 non-blocking findings), the following mechanical/statistical fixes are logged transparently without altering any primary biological hypothesis:
1. **Metadata count erratum (`H9`)**: Actual `de novo SCLC` sample counts in `GSE324733` are `32` Baseline `C1D1` and `26` paired `C1D1 -> C1D15` (corrected from `33` / `27` in Section 5 above).
2. **Monte Carlo precision & zero duplicate RNG rolls (`H1–H5`, `H9`, `H10`)**: Raised `B_perm = B_boot = 10,000` (`p_floor = 1/10001 ≈ 0.000100`) to eliminate borderline `0.025` MC seed flips; replaced with-replacement single-gene sampling (`H2`, `H3`) and target-inclusive rank (`H6`) with **exact decile enumeration** strictly excluding target genes; `H9` reuses `H5`'s exact patient-level results (zero duplicate MC rolls) and rebuilds `de novo`-only expression deciles cleanly.
3. **`H5` patient-block cluster reconciliation**: Report BOTH `n=46` patient-averaged correlation AND `167`-draw patient-block-clustered bootstrap (`46` patient clusters, `B=10,000`) plus per-gene z-score sensitivity.
4. **Control-only calibration (`IM-01`/`IM-02`)**: Computed on Healthy-only non-NA rows (`18,482`, strictly before inspecting patient NA masks) across all `C(10,5)/2 = 126` balanced 5-vs-5 splits deterministically, evaluating `IM-01` against the dual-null bar.
5. **`H7` mouse active-gene alignment & `TLS_CXCL13_6`**: Evaluate `TLS_CXCL13_6` in `H7`/`H8`; disclose structurally zero murine `Cd3e` in `genO-panhCD3` humanized mice and ultra-low targets (`Tcf15`, `Nhlh1`), reporting both full-panel and expressed-subset (`mean log2(CPM+1) >= 1.0`) matched-decile nulls alongside CPM/FPKM consistency for `Dll3`.
6. **`H8` scRNA circularity removal**: Drop gate gene `CD3E` from `CYT` (`CYT_7_no_CD3E`), report `T_cell_clean` excluding `ASCL1+/EPCAM+` putative doublets (`54` cells), report `DLL3/NEUROD1/POU2F3` across all QC cells and `EPCAM+` cells, and frame `H8b` strictly as T-cell compartment localization.
7. **Consistent 4-word verdict classifier (`IM-03`)**: Add explicit `REFUTED` branches across directional hypotheses (requiring significant opposite-direction effects on primary arms) and test all 4 verdict outcomes on synthetic data in `--selftest`.
