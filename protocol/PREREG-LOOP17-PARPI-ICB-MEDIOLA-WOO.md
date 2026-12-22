# Pre-Registration — Loop 17: PARP-Inhibitor Priming & Anti-PD-L1 Immunotherapy Across Two Late-2026 Human Clinical Trials (`MEDIOLA-WOO` TNBC `GSE341672` & NCI mCRPC `GSE309848`)

- **Date locked**: `2026-12-22` (written **before** reading or computing any gene expression value or statistical outcome)
- **Random seed**: `20261222`
- **Primary article replayed**: J. Koh, K.-H. Lee, A. Min, ..., S.-A. Im (Seoul National University Hospital), *"Window of opportunity trial of olaparib and durvalumab before neoadjuvant chemotherapy in triple-negative or estrogen receptor-low breast cancer"* (`NCT03594396`, MEDIOLA-WOO; Nature portfolio Dec 2026; code Zenodo `10.5281/zenodo.22688092`, GitHub `jiwonkoh-snuh/MEDIOLA-WOO`; processed RNA-seq GEO `GSE341672`).
- **Independent cross-trial / cross-organ liquid biopsy cohort**: A. G. Sowalsky et al. (National Cancer Institute, Bethesda, MD), *"RNA-seq of buffy coat RNA from mCRPC patients treated with olaparib and durvalumab"* (`NCT02484404`; GEO `GSE309848`, released Nov 2026; `n = 93` longitudinal buffy coat samples across `34` patients under the identical PARP inhibitor + anti-PD-L1 regimen).
- **Non-clinical scope**: Research audit of public transcriptomic datasets only. No clinical, diagnostic, prognostic, or therapeutic recommendation follows from any outcome.

---

## 1. Pre-Analysis Forensic Finding (From GEO Metadata Only)

Inspection of the GEO series matrix header of `GSE341672` (`160` fresh-frozen core biopsies from `54` patients: `54` Baseline, `54` OT1 Day 14 olaparib-only, `52` OT2 Day 29 olaparib + single-dose durvalumab; `155` `qc status: pass`, `5` excluded PC1 outliers) revealed an exact sequencing-batch structure:
- `batch 1` (`n = 24`) + `batch 2` (`n = 30`) = **all `54` Baseline biopsies**;
- `batch 3` (`n = 106`) = **all `54` OT1 + `52` OT2 biopsies**.

Consequently:
1. Naive `OT1 − Baseline` comparisons are **100% confounded with sequencing batch (`batch 3` vs `batch 1+2`)** and MUST be evaluated against **2,000 expression-matched random gene panels** (Venet null) to detect global batch drift.
2. **Batch-free designs** exist natively inside `GSE341672`:
   - Paired **`OT2 − OT1`** (Day 29 minus Day 14, isolating the incremental effect of adding single-dose durvalumab on top of olaparib) lies **100% inside `batch 3`**.
   - Cross-sectional comparisons (`pCR`, `fHRD RAD51`, `gBRCA1/2`, `TLS`, `PD-L1 22C3`) **within `OT1`** and **within `OT2`** lie **100% inside `batch 3`**.
   - **Difference-in-differences (`Δ_OT1 = OT1 − Baseline` compared between `pCR` vs `non-pCR` or `fHRD+` vs `fHRD−`)** cancels any additive `batch 3 − batch 1/2` shift (with optional `batch 1` vs `batch 2` covariate check at baseline).

---

## 2. Locked Gene Panels & Plain Baselines (Zero Post-Hoc Edits)

Expression scale: `log2(TPM + 1)` computed directly from `GSE341672_MEDIOLA_gene_TPM.tsv.gz` and `GSE309848_merged.tpm.annotated.txt.gz`. Panel score = unweighted mean of `log2(TPM + 1)` across available panel genes (within-sample arithmetic mean; for within-timepoint cross-sectional comparisons, also cross-checked with within-timepoint z-mean).

- **`CYT_8`** (verbatim from AureliaDB Loops 2–10): `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG`
- **`LICENSE_4`** (verbatim from AureliaDB Loops 8–13): `CD4, CD40, CD40LG, HLA-DRA`
- **`ISG_IFN_12`** (verbatim from AureliaDB Loops 11 & 13): `IFIT1, IFIT2, IFIT3, ISG15, MX1, OAS1, RSAD2, IRF7, STAT1, STAT2, CXCL10, CCL5`
- **`MHCI_APM_6`** (verbatim from AureliaDB Loops 11 & 13): `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2`
- **`TLS_CXCL13_6`** (Koh/Im 2026 `CXCL13+` T-cell / TLS module): `CXCL13, MS4A1, CD79A, LAMP3, CCR7, SELL`
- **`PROLIF_10`** (Koh/Im 2026 proliferation / E2F-G2M-MYC module): `MKI67, TOP2A, CDK1, CCNB1, CCNB2, BIRC5, AURKA, AURKB, E2F1, MCM2`
- **`EMT_ANGIO_8`** (relapse / angiogenesis escape module): `VIM, FN1, SNAI1, ZEB1, TWIST1, VEGFA, KDR, PECAM1`
- **Plain baselines**: single genes (`CD8A`, `CD274`, `CXCL13`, `MKI67`) and clinical covariates (`fHRD RAD51`, `gBRCA1/2`, `PD-L1 22C3 IHC`, `histological TLS`, `stage`, `ER status`).

---

## 3. Primary Statistical & Null-Control Rules

- **Primary analysis set (`GSE341672`)**: `qc status == pass` (`n = 155` biopsies across `54` patients); all `160` biopsies audited in `H10` sensitivity.
- **Dual null controls** (mandatory for every gene-panel hypothesis):
  1. **Label/sign permutation null**: `2,000` permutations (within-patient sign flips for paired deltas; patient-level label shuffles for group comparisons), `p_perm_1s = (1 + count(null >= obs)) / 2001` (or `<=` for negative-direction hypotheses).
  2. **Matched random gene-panel null (Venet control)**: `2,000` random gene panels of identical size `k` sampled from expressed genes (`mean log2(TPM+1) >= 0.5`) matched in mean expression decile to the target panel (`p_panel_1s = (1 + count(null >= obs)) / 2001`).
- **Pass rule**: A hypothesis is `CONFIRMED` **only** if all specified pre-registered thresholds pass (`p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05`, plus effect-size/AUROC gates where stated). Otherwise `NOT_CONFIRMED` (or `NULL`).

---

## 4. Ten Pre-Registered Hypotheses (`H1–H10`)

| ID | Cohort / Design | Hypothesis (Direction Locked) | Exact Confirmation Gate |
|---|---|---|---|
| **H1** | `GSE341672`, paired `OT2 − OT1` (**100% batch 3**) | Adding single-dose durvalumab (Day 29 vs Day 14) increases both `CYT_8` and `ISG_IFN_12` above olaparib alone. | Paired mean delta `> 0`, `p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05` on **both** `CYT_8` and `ISG_IFN_12`. |
| **H2** | `GSE341672`, DiD `(OT1 − Baseline)` in `pCR` vs `non-pCR` (batch-canceling) | Replaying Koh/Im 2026: 2 weeks of olaparib alone suppresses `PROLIF_10` more strongly in `pCR` than `non-pCR`. | `DiD < 0`, `p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05`. |
| **H3** | `GSE341672`, DiD `(OT1 − Baseline)` in `fHRD+` vs `fHRD−` (batch-canceling) | Baseline functional HRD (`RAD51` foci) amplifies olaparib-only `PROLIF_10` suppression (`DiD < 0`) AND/OR `ISG_IFN_12` induction (`DiD > 0`). | Either `PROLIF_10` (`DiD < 0`) OR `ISG_IFN_12` (`DiD > 0`) passes BOTH `p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05` (with Bonferroni factor 2: both `<= 0.025`). |
| **H4** | `GSE341672`, cross-sectional at `OT1` (**100% batch 3**) | Replaying Koh/Im 2026 + AureliaDB `LICENSE_4` transfer: at Day 14 (olaparib only), `pCR` tumors exceed `non-pCR` on `TLS_CXCL13_6` AND `LICENSE_4`. | **Both** `TLS_CXCL13_6` and `LICENSE_4` have `pCR > non-pCR` with `p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05`. |
| **H5** | `GSE341672`, orthogonal pathology `TLS yes vs no` (Baseline, OT1, OT2) | Histological TLS presence is tracked by both `TLS_CXCL13_6` and AureliaDB `LICENSE_4` at Baseline (batch-adjusted) and OT1 (`batch 3`). | At OT1 (`batch 3`): both `TLS_CXCL13_6` and `LICENSE_4` achieve `AUROC >= 0.70`, `p_perm_1s <= 0.05`, `p_panel_1s <= 0.05`. |
| **H6** | `GSE341672`, patient-level 5-fold stratified CV for `pCR` (OT1 vs Baseline vs clinical plain baseline) | Testing Koh/Im 2026 ("OT1 is most reflective of pCR") & Loop 8 ("Baseline bulk fails"): frozen 4-panel L2 model (`CYT_8`, `LICENSE_4`, `ISG_IFN_12`, `PROLIF_10`) predicts `pCR` better at OT1 than at Baseline, and beats clinical plain baseline (`fHRD + gBRCA + PD-L1 IHC + TLS`). | `AUROC_OT1 >= 0.70` AND `AUROC_OT1 > AUROC_Baseline` (paired patient bootstrap `p_1s <= 0.05`). Also report comparison vs clinical plain baseline & single-gene `MKI67`/`CXCL13` honestly. |
| **H7** | `GSE341672`, batch-confounding forensic audit of naive `OT1 − Baseline` | Naive `OT1 − Baseline` shifts on `ISG_IFN_12`, `CYT_8`, `LICENSE_4`, `PROLIF_10` genuinely exceed the 2,000-random-panel batch-drift null distribution. | At least 2 of 4 target panels (`ISG_IFN_12`, `CYT_8`, `LICENSE_4` upward; `PROLIF_10` downward) beat `p_panel_1s <= 0.0125` (Bonferroni across 4) against 2,000 random panels crossing `batch 1/2 -> batch 3`. |
| **H8** | `GSE341672`, cross-sectional at `OT1` & `OT2` (**100% batch 3**) | `non-pCR` tumors show higher `EMT_ANGIO_8` resistance/escape signature than `pCR` at OT1 or OT2. | `non-pCR > pCR` with `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025` at OT1 or OT2. |
| **H9** | `GSE309848` (NCI mCRPC buffy coat, Olaparib + Durvalumab, `n = 93`) | Independent cross-trial/blood test: paired `Restaging − Baseline` induces blood `ISG_IFN_12` or `CYT_8` (each `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025`), AND report baseline `PR/SD` vs `PD` discrimination honestly. | Either `ISG_IFN_12` or `CYT_8` passes paired `Restaging − Baseline` (`delta > 0`, `p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025`). |
| **H10** | `GSE341672`, QC & clinical-covariate invariance | Primary `pCR` and `TLS` signals (`H1`, `H2`, `H4`, `H5`) retain sign and significance (`p <= 0.05`) both when including all `160` samples (5 PC1 outliers included) AND after multivariable logistic adjustment for `fHRD`, `gBRCA1/2`, `PD-L1 22C3`, `stage`, and `ER status`. | All confirmed hypotheses among `{H1, H2, H4, H5}` keep sign and `p <= 0.05` across sensitivity checks (if none of H1/H2/H4/H5 confirmed, `NOT_APPLICABLE / NULL`). |
