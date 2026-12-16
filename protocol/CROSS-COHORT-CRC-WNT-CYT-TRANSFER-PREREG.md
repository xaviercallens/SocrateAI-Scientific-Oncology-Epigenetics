# Cross-Cohort Synthesis (Loop 5): Testing Surviving Multi-Study AureliaDB / OncoGraph Signals Across Three Independent European Human CRC Cohorts (2026-12-15)

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Motivation (Cross-Study AureliaDB + OncoGraph Exploitation)
Loops 1–4 audited four recent 2026 oncology/epigenetics papers individually and recorded surviving positive signals alongside null/refuted boundaries in **AureliaDB** (`342` experiments) and **OncoGraph** (`473` concepts, `45` claims). Rather than auditing a fifth paper in isolation, **Loop 5** takes the exact gene programs that *survived* strict dual-null filtering across Loops 1, 2, and 4 and tests whether they generalize out-of-species and out-of-cohort across **three completely independent, unseen European human colorectal cancer (CRC) cohorts** (`n = 744` labeled primary tumors + `19` normal colon mucosae), directly testing the cross-cohort generalization failure mode seen in Dama 2025 (`AUC 0.539` across centres) and the matched-random-panel baseline lesson (`R_RANDOM_PANEL_SHARE_SYNTHESIS`).

### Surviving source claims from AureliaDB & OncoGraph (verbatim gene programs, zero cherry-picking)
1. **`WNT_9`** (`AXIN2, LGR5, MYC, CCND1, LEF1, TCF7, ASCL2, NKD1, SP5`): verbatim from **Loop 4** (`R_MMRD_MHCI_CICB_CRC_REPLAY_20261214`, `own:mmrd_mhci_cicb_replay_pos` `R2a CONFIRMED`: murine MMRp vs MMRd intestinal polyps, `9/9` upregulated, `+2.3797`, exact `p = 0.0143`, matched panels `p = 0.000500`).
2. **`CYT_8`** (`CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG`): verbatim union of **Loop 4** `R3a CONFIRMED` (`CD8A, CD8B, GZMB, PRF1, IFNG, CD3E`, murine `B2m`-KO CT26 cICB surge `+2.3890`, exact `p = 0.0143`, panels `p = 0.000500`) and **Loop 2** `R1/R3a CONFIRMED` (`R_NSCLC_BLOOD_ICB_REPLAY_20261214`, `own:nsclc_blood_icb_replay_pos`: human NSCLC blood 1LIO ICB monotherapy surge, `10/10` up, adding top confirmed cytotoxic T-cell receptor/ligand effectors `CD247` and `FASLG`).
3. **`BRD9_3`** (`BRD9, CDK4, CDKN1B`): verbatim from **Loop 1** (`R_BRD9_CRC_DUAL_AXIS_REPLAY_20261214`, `own:brd9_crc_replay_pos` `R0/R5 CONFIRMED`: murine MC38 `Brd9`-KO specificity anchored by `Cdk4 -0.7121` and `Cdkn1b +0.8512`).
4. **`MHCI_2`** (`MLH1, B2M`): verbatim from **Loop 4** (`R0` *Mlh1* deletion check and `B2m`-KO MHC-I-independent CD8+ persistence).

## Three Independent Unseen Human CRC Cohorts (Zero Overlap)
All four files are Affymetrix HG-U133 Plus 2.0 (`GPL570`) public GEO matrices pinned by SHA-256 inside the script, never used in any prior OncoGraph or AureliaDB experiment:
- `GPL570.annot.gz`: sha256 `d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394` (`20,848` unique single-symbol human genes; `100%` coverage of all `22` target genes).
- **Cohort 1 — France (`GSE39582`, CIT / Ligue Nationale Contre le Cancer, Marisa et al. *PLoS Med* 2013, `PMID:23700391`)**: sha256 `5b88fa71c5268fa1a6ac52b062ee6e676def6c997ab4a09c36ea7acd90ef3968`, `54,675` probes × `585` samples (`459 pMMR`, `77 dMMR` = `536` labeled primary colon cancers; `49` `mmr.status: N/A` excluded from primary dMMR/pMMR contrasts; `19 Non Tumoral` normal colon mucosae used strictly for control-only pilot).
- **Cohort 2 — Denmark / Australia (`GSE13294`, Aarhus Univ. Hospital / Jorissen et al. *Clin Cancer Res* 2008, `PMID:19088021`)**: sha256 `80b213836353e3beec13a120772e829643f4eda149bd83afdeb6cf23778b658f`, `54,675` probes × `155` primary CRCs (`77 MSS`, `78 MSI`).
- **Cohort 3 — Germany (`GSE18088`, Charité-Universitätsmedizin Berlin, Gröne et al. *Int J Colorectal Dis* 2011, `PMID:21465190`)**: sha256 `e1888c1a8e495f7ee98ca9b376af3cd8beeecef3614a41af1f79fbf20a30699a`, `54,675` probes × `53` stage II colon cancers (`34 MSS`, `19 MSI-high`).

CPU-only (`numpy`, `scipy`), run time < 45 s.

## What was looked at before this rule (including `IM-07`, `IM-01`, `IM-02`)
1. **`IM-07` full-file non-empty numeric completeness preflight**: parsed all `54,675` rows across all columns of `GSE39582` (`585`), `GSE13294` (`155`), and `GSE18088` (`53`) with **`0` bad/truncated rows and `0` non-finite cells** across all three matrices.
2. Unlabeled column-1 quantile check confirmed all three matrices are on `log2` microarray intensity scale (`GSE39582` median `3.72`, `GSE13294` median `2.86`, `GSE18088` median `4.28`).
3. **`IM-01` & `IM-02` control-only feasibility and ceiling check** strictly on the `19` Non Tumoral normal colon mucosae of `GSE39582` (`200` random `9 vs 10` splits, zero tumor expression values read):
   - **`WNT_9` (`plant = 0.00`)**: `mean +0.004`, `SD 0.071`; `p_perm < 0.05 = 0.070`, **`p_panel < 0.05` alone = `0.165`** (co-expression inflation!), full conjunction (`>= +0.30` + both `p < 0.05`) = `0.000`; at `plant = 0.50`, conjunction power = **`1.000`**.
   - **`CYT_8` (`plant = 0.00`)**: `mean +0.002`, `SD 0.126`; `p_perm < 0.05 = 0.055`, **`p_panel < 0.05` alone = `0.255`** (25.5% lymphoid-infiltration co-expression inflation!), full conjunction (`>= +0.30` + both `p < 0.05`) = `0.010`; at `plant = 0.50`, conjunction power = **`0.950`**.
   - Because tumor arm sizes are much larger (`459 vs 77`, `77 vs 78`, `34 vs 19`), an RMA log2 effect threshold of **`>= +0.25`** gives > 0.99 power while maintaining tight null calibration under dual-null conjunction.
4. **No tumor expression value, gene-level fold change, correlation, or AUROC was read or computed before this commit.**

## Pre-Registered Hypotheses (`H1`–`H6`) & Fixed Decision Rules
Gene-level aggregation: mean across all single-symbol `GPL570` probes per gene (`20,848` unique genes). Dual-null controls (`seed = 20261215`, `B = 2,000`, `p_floor = 0.000500`): (1) sample-label permutation (`p_perm`), and (2) expression-matched random panels drawn from the `200` nearest non-target single-symbol genes per target gene by cohort-specific mean expression (`p_panel`).

- **`H1` (Cross-species + 3-cohort Wnt transfer from Loop 4)**:
  - Per cohort: `C_WNT = mean_pMMR/MSS(WNT_9) - mean_dMMR/MSI(WNT_9)`. Passes if `C_WNT >= +0.25` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall verdict: `CONFIRMED` if **3/3** cohorts pass; `REFUTED` if `C_WNT <= 0.0` in all 3 cohorts; else `NOT CONFIRMED`.
- **`H2` (Cross-study + 3-cohort Cytotoxic Effector transfer from Loops 2 & 4)**:
  - Per cohort: `C_CYT = mean_dMMR/MSI(CYT_8) - mean_pMMR/MSS(CYT_8)`. Passes if `C_CYT >= +0.25` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall verdict: `CONFIRMED` if **3/3** cohorts pass; `REFUTED` if `C_CYT <= 0.0` in all 3 cohorts; else `NOT CONFIRMED`.
- **`H3` (Cross-study Wnt–Cytotoxic Inverse Coupling)**:
  - Per cohort (all labeled primary tumors): gene-wise z-score across tumors, patient-level `z_WNT = mean(z(WNT_9))`, `z_CYT = mean(z(CYT_8))`, Spearman `rho = spearman(z_WNT, z_CYT)`. Passes if `rho <= -0.15` AND patient-shuffle `p_perm < 0.05` AND matched-random `(9, 8)` panel-pair `p_panel < 0.05`. (Within-pMMR/MSS and within-dMMR/MSI Spearman `rho` also reported descriptively.)
  - Overall verdict: `CONFIRMED` if **3/3** cohorts pass; `REFUTED` if `rho >= 0.0` in all 3 cohorts; else `NOT CONFIRMED`.
- **`H4` (Zero-Refit Out-of-Cohort Generalization vs Dama 2025 Failure & Matched-Random-Panel Share)**:
  - Parameter-free surviving composite `S_cross = z_CYT - z_WNT` (using strictly unsupervised within-cohort gene standardization, zero label leakage): per cohort passes if `AUROC(S_cross, dMMR/MSI) >= 0.80` AND label-permutation `p_perm < 0.05` AND `2,000` matched-random `(8, 9)` panel `p_panel < 0.05`. Also report **matched-null AUROC share** `(mean_null_auroc - 0.5) / (obs_auroc - 0.5)`.
  - Cross-cohort frozen L2 logistic regression (`lambda = 1.0`, fit on the 17 standardized genes `CYT_8 + WNT_9` in source cohort ONLY, evaluated frozen with zero refitting in unseen target cohorts): `GSE39582 → GSE13294`, `GSE39582 → GSE18088`, `GSE13294 → GSE39582`, `GSE13294 → GSE18088` (with 2,000-draw bootstrap 95% CI).
  - Overall verdict: `CONFIRMED` if **3/3** cohorts pass `S_cross` (`AUROC >= 0.80`, both `p < 0.05`) AND **4/4** frozen logistic out-of-cohort transfers achieve `AUROC >= 0.80`; `REFUTED` if mean `S_cross` AUROC `<= 0.55` OR mean frozen transfer AUROC `<= 0.55`; else `NOT CONFIRMED`.
- **`H5` (Loop 1 `BRD9 → CDK4 / CDKN1B` Boundary Transfer in Bulk Human CRC)**:
  - Per cohort: `D_BRD9 = spearman(BRD9, CDK4) - spearman(BRD9, CDKN1B)`. Passes if `D_BRD9 >= +0.15` AND `spearman(BRD9, CDK4) > 0` AND `spearman(BRD9, CDKN1B) < 0` AND `p_perm < 0.05` AND matched-random gene-pair `p_panel < 0.05`.
  - Overall verdict: `CONFIRMED` if **>= 2/3** cohorts pass and `D_BRD9 > 0` in all 3; `REFUTED` if `D_BRD9 <= 0.0` in all 3; else `NOT CONFIRMED`.
- **`H6` (Loop 4 `B2M`-low MHC-I Independence Boundary Check in Human dMMR/MSI CRC)**:
  - Tested in the two large cohorts (`GSE39582`: bottom quartile `n = 19` `B2M`-low dMMR vs `459` pMMR; `GSE13294`: bottom quartile `n = 19` `B2M`-low MSI vs `77` MSS; `GSE18088` bottom quartile `n = 5` reported descriptively only due to small $n$).
  - Per large cohort: passes if `C_CYT(B2M-low dMMR/MSI minus pMMR/MSS) >= +0.25` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall verdict: `CONFIRMED` if **2/2** large cohorts pass; `REFUTED` if `<= 0.0` in both large cohorts; else `NOT CONFIRMED`.
- **Descriptive sensitivity check (does not alter primary verdicts)**: `GSE39582` anatomical sidedness stratification (`proximal` vs `distal` colon) for `H1`–`H4`, plus `MLH1` expression drop (`dMMR - pMMR`) as a positive biological sanity readout in all 3 cohorts.

## Reading written in advance
`CONFIRMED` on `H1`–`H4` demonstrates that surviving multi-study signals harvested from AureliaDB and OncoGraph (murine CRC Wnt divergence + cross-species ICB cytotoxic CD8+ effectors) transfer out-of-species and out-of-cohort across 744 independent European human CRCs with zero refitting and clear separation over 2,000 expression-matched random panels — contrasting sharply with signatures that collapse across centres. `NOT CONFIRMED` or `REFUTED` on `H5` or `H6` honestly bounds which preclinical knockout/perturbation effects do or do not persist in bulk human tumor transcriptomes. Research only; zero clinical claims. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/cross_cohort_crc_wnt_cyt_transfer.py --run DATA_DIR --out results/cross_cohort_crc_wnt_cyt_transfer_20261215_result.json`
