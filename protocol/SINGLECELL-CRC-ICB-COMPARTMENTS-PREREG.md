# Loop 9 Pre-Registration: Single-Cell Compartment Dissection of Surviving AureliaDB/OncoGraph Signals in Human Colorectal Cancer & ICB-Treated Melanoma (2026-12-16)

*Written 2026-12-16 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Motivation (Direction 2 — Moving Beyond Bulk Tissue Mixing to Single-Cell Compartments)
Loops 5–8 analyzed bulk microarray, bulk RNA-seq, and bulk proteomics where malignant epithelial, T-cell, myeloid, and CAF/stromal transcripts are physically mixed in one tube. Bulk mixing creates three major mechanistic ambiguities that can only be resolved at single-cell compartment resolution:
1. **Compartment localization (`SC1`)**: Do our surviving programs truly originate from their hypothesized biological compartments (`WNT_9` in malignant epithelial cells and upregulated vs matched normal epithelium; `CYT_8` in `CD8+` T cells; `STROMA_6` in fibroblasts/stromal cells; `LICENSE_4` across `CD4+` T helper [`CD4`, `CD40LG`] and myeloid/B APC [`CD40`, `HLA-DRA`] compartments)?
2. **Bulk masking of `BRD9 → CDK4 (+) / CDKN1B (−)` (`SC2`)**: Loop 1 (Qian *et al.* 2026) nominated `BRD9 → CDK4/CDKN1B`, which failed in bulk CRC microarray (Loop 5 `H5`) and bulk RNA-seq/proteomics (Loop 7 `X4`). Does removing stromal/immune tissue mixing reveal an epithelial-intrinsic `BRD9 → CDK4 (+) / CDKN1B (−)` axis inside **pure malignant epithelial cells**?
3. **Epithelial `B2M` vs bulk immune abundance artifact (`SC3`)**: In bulk CRC (Loops 5 & 7), `B2M` correlated strongly with `CYT_8` (`rho = +0.58` to `+0.74`). Is that true interferon-driven epithelial MHC-I induction, or simply a bulk mixing artifact because infiltrating T cells express both `B2M` and `CYT_8`?
4. **Intrinsic immune-cell activation vs bulk infiltration under human ICB (`SC4`)**: In Loop 8 (`GSE91061`), bulk On-treatment `CYT_8 + LICENSE_4` achieved `AUROC = 0.716` (`I2b CONFIRMED`). Inside **sorted `CD45+` single immune cells** from human ICB-treated melanoma biopsies (`GSE120575`, zero tumor/stromal cells), does intrinsic immune-cell `CYT_8 + LICENSE_4` still separate Responders from Non-Responders — or was Loop 8's bulk On-treatment signal primarily driven by total immune infiltration?

### Fixed Gene Programs (Zero Post-Hoc Selection)
- **`WNT_9`**: `MYC, AXIN2, LGR5, ASCL2, NKD1, NOTUM, APCDD1, RNF43, ZNRF3` (Loops 4, 5, 6, 7)
- **`CYT_8`**: `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG` (Loops 2, 4, 5, 6, 7, 8)
- **`LICENSE_4`**: `CD4, CD40, CD40LG, HLA-DRA` (Loops 4, 8)
- **`STROMA_6`**: `POSTN, FAP, COL1A1, COL3A1, FN1, VIM` (Loops 3, 6, 7, 8)
- **`BRD9` axis**: `BRD9`, `CDK4`, `CDKN1B` (Loops 1, 5, 7)
- **`B2M`**: `NCBIGene:567` (Loops 4, 5, 7, 8)
- **Strict unit of analysis**: **Patient-level or biopsy-level compartment pseudobulk** (mean log-normalized expression across cells in compartment `c` for patient/biopsy `p`, requiring `>= 20` epithelial cells or `>= 10` non-epithelial cells). **Zero cell-level pseudoreplication** in any inferential test.

## Three Independent Public Single-Cell RNA-seq Datasets (`107,394` Cells, Pinned by SHA-256)
1. **Dataset 1 — Human CRC `GSE132465` (SMC Korea, Lee *et al.* *Nat Genet* 2020, `PMID:32451460`, DOI `10.1038/s41588-020-0636-z`)**:
   - `GSE132465_ann.txt.gz` (`4bf2ebdadc88da53b0c46e654a6576e841925addc25c981d7cdbc0d988b4677c`) & `GSE132465_tpm.txt.gz` (`96418047aa62272792668d5ee7bb95d5585f2b4d2d2b35899fcfba51403f90f0`).
   - `63,689` cells × `33,694` genes (`100%` exact cell-order alignment; already log-normalized; `32/32` target genes present). `23` CRC tumor patients (`22` with `>= 20` Tumor Epithelial cells; `23` CD8+ T, `23` CD4+ T, `21` Stromal, `23` Myeloid, `23` B cells at `>= 10` cells) and `8` paired `Tumor + Normal` Epithelial patients (`>= 20` cells each).
2. **Dataset 2 — Human CRC `GSE144735` (KUL3 Belgium, Lee *et al.* *Nat Genet* 2020, `PMID:32451460`)**:
   - `GSE144735_ann.txt.gz` (`4eb9da239bef95b9003c0f6d0eeb41c6598ecc794cd25f57ad06d9bad81e881b`) & `GSE144735_tpm.txt.gz` (`390c1982bc517512e53bee9ea1323eae85ad40c29623fc2f9afc48cafe35214a`).
   - `27,414` cells × `33,694` genes (`100%` exact cell-order alignment; already log-normalized; `32/32` target genes present). `6` CRC patients — ALL `6` have paired `Tumor + Border + Normal` Epithelial cells (`>= 20` cells each), giving **`28` pure malignant epithelial tumor patients** and **`14` paired Tumor-vs-Normal Epithelial patients** across 2 countries (Korea + Belgium).
3. **Dataset 3 — Human Melanoma ICB `CD45+` Immune Single-Cell `GSE120575` (Sade-Feldman *et al.* *Cell* 2018, `PMID:30388456`, DOI `10.1016/j.cell.2018.10.038`)**:
   - `GSE120575_meta.txt.gz` (`6a228029df713006fb465f02cc3e1e17540b0ddaf4b69374b116aeb135cdf73f`) & `GSE120575_tpm.txt.gz` (`43fa3d50acd151be89aa8e94ac83cc730dbbf7623473339c5534b77c16d48e3f`).
   - `16,291` `CD45+` single immune cells × `55,737` genes (`log2(TPM+1)`, `32/32` target genes present; trailing empty tab column on gene rows caught by `IM-07` and stripped cleanly; biopsy IDs mapped `100%` via `GSE120575_meta.txt.gz` to avoid the `991` `_T_enriched`/`_myeloid_enriched` row-1 suffixes). `48` melanoma ICB biopsies (`19 Pre`: `9 R, 10 NR`; `29 Post`: `8 R, 21 NR`; `11` paired `Pre→Post` patients).

## What Was Looked At Before This Lock (`IM-07`)
Only file integrity, row/column dimensions, trailing-tab column count (`GSE120575` gene rows `16,293` vs header `16,292`), `991` sorting-suffix differences in `GSE120575` row 1, `100%` exact cell-ID alignment in `GSE132465`/`GSE144735`, overall numeric scale on the first 30–50 non-target rows, target gene presence (`32/32`), and patient×compartment cell counts. **Zero target-gene expression values, compartment contrasts, `BRD9` correlations, `B2M` crosstalk statistics, or `GSE120575` response AUROCs were computed or inspected before this commit.**

## Pre-Registered Hypotheses (`SC1`–`SC4`) & Dual-Null Decision Rules
All inferential tests run at the **patient/biopsy level** with `seed = 20261216`, `B_perm = B_panel = B_boot = 2,000` (`p_floor = 0.000500`), and `200` expression-matched non-target background genes per target gene (matched on mean pseudobulk expression across the analyzed patients/compartments):

- **`SC1` (Single-Cell Compartment Localization of Surviving Programs in Human CRC)**:
  - **`SC1a` (`WNT_9` Malignant Epithelial Specificity & Tumor-vs-Normal Induction)**:
    - Passes if BOTH: (i) in `GSE132465` (`n = 22` Tumor pts), paired within-patient `WNT_9(Tumor_Epi) − WNT_9(Tumor_NonEpi) >= +0.15` (`p_perm < 0.05`, `p_panel < 0.05`), AND (ii) across paired Tumor-vs-Normal Epithelial patients (`n = 14` pooled: `8` SMC + `6` KUL3), paired within-patient `WNT_9(Tumor_Epi) − WNT_9(Normal_Epi) >= +0.15` (`p_perm < 0.05`, `p_panel < 0.05`, with SMC and KUL3 also reported separately).
  - **`SC1b` (Immune & Stromal Niche Localization in `GSE132465` Tumor Compartments, `n = 21–23` pts)**:
    - Passes if ALL THREE hold (each paired within-patient vs all other tumor cells or Tumor Epithelial, with paired sign-flip `p_perm < 0.05` AND `2,000` matched-panel `p_panel < 0.05`):
      1. `CYT_8(Tumor_CD8) − CYT_8(Tumor_NonCD8) >= +0.25`
      2. `STROMA_6(Tumor_Stromal) − STROMA_6(Tumor_NonStromal) >= +0.40`
      3. `LICENSE_4(Tumor_CD4_Myeloid_B) − LICENSE_4(Tumor_Epi) >= +0.20` (with per-gene breakdown across `CD4+ T`, `CD8+ T`, `Myeloid`, `B`, `Stromal`, and `Epithelial` compartments reported).
  - Overall `SC1`: `CONFIRMED` if BOTH `SC1a` and `SC1b` pass; `REFUTED` if all contrasts `<= 0.0`; else `NOT CONFIRMED`.
- **`SC2` (Testing Bulk Masking of Loop 1 `BRD9 → CDK4 (+) / CDKN1B (−)` Inside Pure Malignant Epithelial Cells)**:
  - **`SC2a` (Pure Malignant Epithelial Co-Expression, `n = 28` CRC Tumors: `22` SMC + `6` KUL3)**:
    - Within each cohort (`SMC`, `KUL3`), `z`-score each gene across patients inside `Tumor_Epi` pseudobulk (eliminating SMC-vs-KUL3 cohort shift), then compute `D_BRD9 = spearman(BRD9, CDK4) − spearman(BRD9, CDKN1B)`. Passes if pooled `D_BRD9 >= +0.30` AND permutation `p_perm < 0.05` AND `2,000` expression-matched random `(G0, G+, G-)` triplet `p_panel < 0.05`. (SMC `n=22`, KUL3 `n=6`, AND matched whole-tumor pseudobulk of the exact same `28` patients are reported alongside.)
  - **`SC2b` (Paired Tumor-vs-Normal Pure Epithelial Shift, `n = 14` Paired Patients)**:
    - Composite directional shift `D_shift = mean(ΔBRD9 + ΔCDK4 − ΔCDKN1B) / 3` inside paired `Tumor_Epi − Normal_Epi`. Passes if `D_shift >= +0.10` AND paired sign-flip `p_perm < 0.05` AND `2,000` matched-triplet `p_panel < 0.05` (per-gene deltas reported).
  - Overall `SC2`: `CONFIRMED` if BOTH `SC2a` and `SC2b` pass; `REFUTED` if `SC2a <= 0.0` AND `SC2b <= 0.0`; else `NOT CONFIRMED`.
- **`SC3` (Deconvolving Bulk Immune Mixing: Pure Malignant Epithelial `B2M` vs Pure `CD8+` T-Cell `CYT_8` Crosstalk in `GSE132465`, `n = 22` Tumor Patients)**:
  - Primary test: `rho_cross = spearman(Tumor_Epi[B2M], Tumor_CD8[CYT_8])` across `n = 22` matched SMC CRC tumors. Passes if `rho_cross >= +0.35` AND permutation `p_perm < 0.05` AND `2,000` expression-matched epithelial-gene `p_panel < 0.05`.
  - Overall `SC3`: `CONFIRMED` if primary passes; `REFUTED` if `rho_cross <= 0.0`; else `NOT CONFIRMED`.
  - Descriptive diagnostic contrasts reported beside it: `spearman(Tumor_Epi[B2M], frac_CD8_in_tumor)`, `spearman(Tumor_Epi[B2M], Tumor_CD4_Myeloid_B[LICENSE_4])`, and `spearman(WholeTumor_Pseudobulk[B2M], WholeTumor_Pseudobulk[CYT_8])` on the exact same `22` patients!
- **`SC4` (Single-Immune-Cell `CD45+` ICB Response in Human Melanoma, `GSE120575`, `48` Biopsies: `19 Pre`, `29 Post`)**:
  - **`SC4a` (Post-Treatment `CD45+` Biopsy Pseudobulk, `n = 29` [`8 R, 21 NR`])**: passes if `AUROC(z(CYT_8) + z(LICENSE_4), R) >= 0.70` AND label-permutation `p_perm < 0.05` AND `2,000` matched-panel `p_panel < 0.05`.
  - **`SC4b` (Pre-Treatment `CD45+` Biopsy Pseudobulk, `n = 19` [`9 R, 10 NR`])**: passes if `AUROC(z(CYT_8) + z(LICENSE_4), R) >= 0.65` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall `SC4`: `CONFIRMED` if `SC4a` (Post-treatment `CD45+` biopsy pseudobulk, direct single-cell test of Loop 8 `I2b`) passes; `REFUTED` if BOTH `SC4a <= 0.50` AND `SC4b <= 0.50`; else `NOT CONFIRMED`. (`SC4b` Pre-treatment pass/fail is evaluated and reported explicitly alongside.)
  - Descriptive diagnostics: individual `CYT_8` & `LICENSE_4` AUROCs, `48`-biopsy pooled AUROC, sorting-sensitivity excluding the `9` `_T_enriched`/`_myeloid_enriched` Post biopsies (`n = 20` unsorted Post), **marker-gated pure `CD8+` T-cell (`CD3E>0 & CD8A>0 & CD4==0`)** and **`CD4+/APC`-gated** biopsy pseudobulks, and the `11` paired `Pre→Post` patients!

## Reading written in advance
`SC1` verifies whether bulk-nominated programs localize to their biological cell types. `SC2` definitively tests whether single-cell epithelial purification rescues `BRD9 → CDK4/CDKN1B` from bulk stromal/immune dilution (if still null in pure malignant epithelial cells, bulk masking is ruled out in human CRC). `SC3` distinguishes true epithelial MHC-I / T-cell crosstalk from bulk immune-abundance confounding. `SC4` distinguishes intrinsic per-immune-cell activation from total immune infiltration as the driver of Loop 8's On-treatment ICB signal. Research only; zero clinical claims.

## Command
`uv run --project aureliadb python -I -B sim/singlecell_crc_icb_compartments.py --sc-dir SC_DIR --out results/singlecell_crc_icb_compartments_20261216_result.json`
