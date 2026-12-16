# Loop 7 Pre-Registration: Cross-Platform Transfer (Microarray `GPL570` → Bulk RNA-seq & Mass-Spec Proteomics) and Stromal/CMS4 Confounding Control (`STROMA_6`) in Human CRC (2026-12-15)

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Motivation (Answering Two Major Methodological Critiques of Loop 5)
Loop 5 established zero-refit cross-cohort transfer (`AUROC 0.861–0.916`) of our surviving AureliaDB/OncoGraph signals (`WNT_9` + `CYT_8`) across three European CRC cohorts — **all on the same Affymetrix `GPL570` microarray platform**. Loop 7 stress-tests two critical real-world failure modes:
1. **Cross-platform transfer**: Does the **exact same frozen microarray model** (L2 logistic regression fit ONLY on France `GSE39582` `GPL570`) and parameter-free `S_cross = z(CYT_8) − z(WNT_9)` transfer with **zero refitting** onto **Illumina Bulk RNA-seq** (`TCGA-COADREAD`, `CPTAC-COAD`, `Sidra-LUMC AC-ICAM`; `n = 1,010` RNA-seq tumors) and **Mass-Spec Proteomics** (`CPTAC-COAD`, `n = 95`)?
2. **Stromal / CAF confounding (CMS4 vs CMS1)**: In bulk tumor expression, high fibroblast/stromal infiltration (`STROMA_6 = [POSTN, FAP, COL1A1, COL3A1, FN1, VIM]`, linking Loop 3's confirmed `Postn` marker) defines mesenchymal **CMS4** tumors and can confound immune scores. Does `S_cross` retain high specificity after **unsupervised linear residualization on `STROMA_6`**, inside BOTH stroma-high and stroma-low strata, AND explicitly separate **true cytotoxic immunity (`CMS1`) from mesenchymal stroma (`CMS4`)** in Sidra-LUMC AC-ICAM?
3. **Resolving Loop 5's `H6` (`B2M`-low untreated MSI-H boundary)**: Test `B2M`-low bottom-quartile MSI-H vs MSS cytotoxic persistence on a third large independent RNA-seq cohort (`TCGA-COADREAD`, `n = 90` MSI-H → `22` `B2M`-low MSI-H vs `467` MSS).

## Pinned Inputs & `IM-07` Completeness Audit (Before Lock)
- **Frozen Microarray Source**: `GPL570.annot.gz` (`d7cd4435...`) + `GSE39582_series_matrix.txt.gz` (`5b88fa71...`, `519` labeled primary colon cancers: `75` dMMR, `444` pMMR; `0` bad rows).
- **Bulk RNA-seq Target 1 — TCGA-COADREAD (`coadread_tcga_pan_can_atlas_2018.tar.gz`, `0896a0ed...`)**: `log2(RSEM + 1)` restricted strictly to the `17,507` complete 0-NA genes (`25/25` target genes have `0` NAs); **`557` labeled primary CRCs (`90` MSI-H, `467` MSS)**.
- **Bulk RNA-seq + Mass-Spec Proteomics Target 2 — CPTAC-COAD (`coad_cptac_2019.tar.gz`, `65268993...`, Vasaikar *et al.* *Cell* 2019, `PMID:31031003`)**:
  - RNA-seq (`13,484 × 106`, `0` bad/NA rows, log2 scale): **`105` labeled primary colon cancers (`24` MSI-H, `81` MSS)**; `WNT_9` (`9/9`), `STROMA_6` (`6/6`), `MHCI_2` (`2/2`), and **`CYT_6` (`CD8A, CD8B, CD3E, CD247, PRF1, GZMB`; `IFNG` and `FASLG` are absent from the deposited 13,484-gene CPTAC RNA matrix — pre-specified before running!)**.
  - Mass-Spec Proteomics (`8,067 × 97`): **`95` MSI-labeled tumors (`22` MSI-H, `73` MSS)**; `IM-07` NA audit before lock revealed **`STROMA_6` (`6/6`) and `B2M` are `97/97` complete (`0` NAs)** across `6,025` proteins with `>= 70%` non-NA coverage, whereas low-abundance T-cell/MMR proteins have DDA detection-limit missingness (`CD8A` `48/97`, `CD3E` `29/97`, `MLH1` `38/97`, `GZMB` `6/97` excluded as too sparse).
- **Bulk RNA-seq Target 3 — Sidra-LUMC AC-ICAM (`coad_silu_2022.tar.gz`, `a397c3ed...`, Roelands *et al.* *Nat Med* 2023, `PMID:37202560`)**: `18,355 × 348` log2 RNA-seq (`0` bad/NA rows, `25/25` target genes); official CMS labels **`CMS1: 43`, `CMS2: 76`, `CMS3: 66`, `CMS4: 82`, `mixed: 81`**.
- **Zero RNA-seq or proteomics MSI/CMS contrasts, AUROCs, or protein correlations were computed or inspected before this commit.**

## Pre-Registered Hypotheses (`X1`–`X5`) & Decision Rules
Dual-null controls (`seed = 20261215`, `B_perm = B_panel = B_boot = 2,000`, `p_floor = 0.000500`, `200` expression-matched non-target genes per target gene).

- **`X1` (Cross-Platform Microarray → Bulk RNA-seq Zero-Refit Transfer)**:
  - Tested on **TCGA-COADREAD (`n = 557`, 17-gene model)** and **CPTAC-COAD (`n = 105`, 15-gene `CYT_6 + WNT_9` model)**.
  - Per cohort passes if `AUROC(S_cross, MSI-H) >= 0.80` AND `AUROC(frozen_GSE39582_L2, MSI-H) >= 0.80` AND `p_perm < 0.05` AND `p_panel < 0.05` (with matched-null AUROC share reported).
  - Overall: `CONFIRMED` if **2/2** cohorts pass; `REFUTED` if mean AUROC `<= 0.55`; else `NOT CONFIRMED`.
- **`X2` (Stroma-Residualized Purity/CAF Control in Bulk RNA-seq)**:
  - Within each cohort (`TCGA-COADREAD`, `CPTAC-COAD`), regress `S_cross` linearly on `z(STROMA_6)` (unsupervised OLS across all cohort tumors, zero labels used) to obtain **`S_cross_stroma_adj`**.
  - Per cohort passes if `AUROC(S_cross_stroma_adj, MSI-H) >= 0.80` AND `AUROC(S_cross_stroma_adj) >= AUROC(STROMA_6) + 0.15` AND `p_perm < 0.05` AND stroma-residualized matched-panel `p_panel < 0.05` AND `S_cross` achieves `AUROC >= 0.75` inside **BOTH** stroma-high (above median `STROMA_6`) AND stroma-low (below median `STROMA_6`) strata separately.
  - Overall: `CONFIRMED` if **2/2** cohorts pass; `REFUTED` if `AUROC(S_cross_stroma_adj) <= AUROC(STROMA_6)` in both; else `NOT CONFIRMED`.
- **`X3` (True Cytotoxic Immunity `CMS1` vs Canonical Wnt `CMS2` AND Mesenchymal Stroma `CMS4` in Sidra-LUMC AC-ICAM `n = 348`)**:
  - **`X3a` (`CMS1` `n=43` vs `CMS2` `n=76`)**: passes if `AUROC(S_cross_stroma_adj) >= 0.85` AND `AUROC(frozen_GSE39582_L2) >= 0.85` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - **`X3b` (`CMS1` `n=43` vs `CMS4` `n=82` — stroma vs immunity separation)**: passes if `AUROC(S_cross_stroma_adj) >= 0.75` AND `p_perm < 0.05` AND `p_panel < 0.05` AND `STROMA_6` is significantly higher in `CMS4` than `CMS1` (`mean_CMS4 - mean_CMS1 >= +0.50` in z-units, confirming `CMS4` is truly stroma-enriched!).
  - Overall `X3`: `CONFIRMED` if BOTH `X3a` and `X3b` pass; `REFUTED` if `AUROC(S_cross_stroma_adj, CMS1 vs CMS4) <= 0.55`; else `NOT CONFIRMED`.
- **`X4` (Cross-Modality Transfer to CPTAC-COAD Mass-Spec Proteomics `n = 95`)**:
  - Two pre-specified sub-checks on CPTAC MS proteomics:
    - **`X4a` (Complete `97/97` RNA-to-Protein concordance for `STROMA_6` + `B2M`)**: mean per-gene Spearman `rho(RNA, Protein)` across the 6 complete `STROMA_6` genes `>= +0.50` AND `p_panel < 0.05` vs `2,000` random 6-protein panels (from the `6,025` proteins with `>= 70%` non-NA overlap with RNA-seq).
    - **`X4b` (Detection-aware cytotoxic CD8 protein enrichment in MSI-H vs MSS)**: `CD8A` (`48/97`) and `CD3E` (`29/97`) combined detection-or-rank composite (assigning undetected DDA samples below the minimum observed intensity for exact Mann-Whitney AUROC, plus Fisher's exact detection-rate enrichment!) achieves `AUROC >= 0.70` AND `p_perm < 0.05` AND `p_panel < 0.05` vs `2,000` random 2-protein panels matched on detection rate (`±15%` non-NA rate). (`MLH1` protein loss in MSI-H reported as biological sanity check.)
  - Overall `X4`: `CONFIRMED` if BOTH `X4a` and `X4b` pass; `REFUTED` if `X4a` mean `rho <= 0.0` and `X4b` AUROC `<= 0.55`; else `NOT CONFIRMED`.
- **`X5` (RNA-seq Replication of Loop 5 `H6`: Untreated `B2M`-low MSI-H Cytotoxic Persistence in TCGA `n = 90` MSI-H)**:
  - Bottom quartile of `B2M` RNA inside TCGA MSI-H (`n = 22` `B2M`-low MSI-H) vs `467` MSS: passes if `C_CYT = mean(B2M-low MSI-H) - mean(MSS) >= +0.25` (log2 RSEM) AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall `X5`: `CONFIRMED` if passes; `REFUTED` if `C_CYT <= 0.0`; else `NOT CONFIRMED`.

## Reading written in advance
`CONFIRMED` on `X1`–`X4` demonstrates that surviving AureliaDB/OncoGraph signals trained strictly on French microarray data transfer with zero refitting across platforms (Affymetrix → Illumina RNA-seq → Mass-Spec Proteomics), survive stromal/CAF residualization (`POSTN/FAP/COL1A1`), and cleanly separate true cytotoxic immunity (`CMS1`) from mesenchymal stroma (`CMS4`). `X5` resolves whether untreated human `B2M`-low MSI-H tumors preserve or lose cytotoxic infiltration on independent RNA-seq. Research only; zero clinical claims.

## Command
`uv run --project aureliadb python -I -B sim/crc_rnaseq_crossplatform_stroma.py --geo-dir GEO_DIR --cbio-dir CBIO_DIR --out results/crc_rnaseq_crossplatform_stroma_20261215_result.json`
