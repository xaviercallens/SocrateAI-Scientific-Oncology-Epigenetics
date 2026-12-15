# Loop 6 Pre-Registration: Prognostic Value of Surviving AureliaDB/OncoGraph Signals (`CYT_8`, `WNT_9`, `S_cross`, `STROMA_6`) Inside pMMR/MSS Colorectal Cancer Above TNM Stage (2026-12-15)

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Scientific Motivation (Open Question Beyond dMMR vs pMMR)
Loop 5 demonstrated that surviving AureliaDB/OncoGraph gene programs (`WNT_9`, `CYT_8`, and `S_cross = z(CYT_8) − z(WNT_9)`) transfer across three European CRC cohorts with AUROC `0.861–0.916` for distinguishing dMMR/MSI from pMMR/MSS tumors. However, in clinical oncology ~85% of colorectal cancers are **pMMR/MSS**. A genuinely open translational question is whether these exact surviving programs carry **stage-independent prognostic signal for Relapse-Free / Progression-Free Survival (`RFS`/`PFS`) strictly inside pMMR/MSS colorectal cancer**, beating **AJCC/TNM stage alone** AND **2,000 expression-matched random gene panels**, AND whether adjusting for mesenchymal/CAF stroma (**`STROMA_6` = `POSTN, FAP, COL1A1, COL3A1, FN1, VIM`**, linking Loop 3's confirmed `Postn` marker) unmasks or explains cytotoxic immunity inside pMMR/MSS tumors.

### Fixed Gene Programs (Verbatim from AureliaDB / OncoGraph Loops 2, 3, 4, 5)
- **`CYT_8`**: `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG` (Loops 2 + 4 + 5)
- **`WNT_9`**: `AXIN2, LGR5, MYC, CCND1, LEF1, TCF7, ASCL2, NKD1, SP5` (Loops 4 + 5)
- **`S_cross`**: `z(CYT_8) − z(WNT_9)` (Loop 5, standardized to SD = 1 within each pMMR/MSS cohort)
- **`STROMA_6`**: `POSTN, FAP, COL1A1, COL3A1, FN1, VIM` (CAF / CMS4 mesenchymal stroma control linking Loop 3 `Postn`)

## Three Independent Cohorts (2 Platforms, Stage I–IV pMMR/MSS/Non-Hypermutated CRC)
All input files are pinned by SHA-256 inside `sim/pmmr_crc_rfs_prognostic.py`:
1. **Cohort 1 — France CIT Microarray (`GSE39582`, `GPL570`, Marisa *et al.* *PLoS Med* 2013, `PMID:23700391`)**: `GSE39582_series_matrix.txt.gz` (`5b88fa71...`) + `GPL570.annot.gz` (`d7cd4435...`). Strictly **pMMR** primary colon cancers (excluding all 19 normal mucosae and 3 Stage 0 in situ tumors) with valid `RFS` (`rfs.delay > 0` or `rfs.event == 1`) and `tnm.stage ∈ {1, 2, 3, 4}` (`n ≈ 431`, `~157` relapse events; `20,848` single-symbol genes).
2. **Cohort 2 — USA/International TCGA-COADREAD Bulk RNA-seq (`coadread_tcga_pan_can_atlas_2018`, `PMID:29625048`)**: tarball `coadread_tcga_pan_can_atlas_2018.tar.gz` (`0896a0ed...`), `log2(RSEM + 1)` restricted to the `17,507` complete 0-NA genes (`25/25` target genes have `0` NAs). Strictly **MSS** primary CRCs (`MSI_SCORE_MANTIS < 0.4`, or if MANTIS missing then `SUBTYPE ∈ {COAD_CIN, READ_CIN, COAD_GS, READ_GS, COAD_POLE, READ_POLE}`) with valid `PFS` and `AJCC_PATHOLOGIC_TUMOR_STAGE ∈ {I, II, III, IV}` (`n = 438`, `118` progression events).
3. **Cohort 3 — Netherlands Sidra-LUMC AC-ICAM Bulk RNA-seq (`coad_silu_2022`, Roelands *et al.* *Nat Med* 2023, `PMID:37198439`)**: tarball `coad_silu_2022.tar.gz` (`a397c3ed...`), `18,355 × 348` log2 RNA-seq (`0` bad/NA rows, `25/25` target genes). Strictly **non-CMS1 and non-hypermutated (`TMB_NONSYNONYMOUS < 10` when present)** Stage I–IV primary colon cancers with valid `PFS` (`n = 266`, `90` recurrence events).

## What Was Looked At Before This Lock (`IM-07`, `IM-01`, `IM-02`)
1. **`IM-07` completeness audit**: verified `0` bad/NA rows in `GSE39582` (`54,675 × 585`) and `coad_silu_2022` (`18,355 × 348`); caught `3,024` partial-NA rows in TCGA `data_mrna_seq_v2_rsem.txt` and confirmed `17,507` complete 0-NA rows covering `25/25` target genes (`0` target NAs).
2. Metadata-only counts verified (`n = 431`, `438`, `266` Stage I–IV non-MSI patients; total `1,135` patients and `~365` events).
3. **Zero gene-to-survival associations, hazard ratios, C-indices, or Kaplan-Meier curves were computed or inspected before this commit.**

## Pre-Registered Statistical Model & Decision Rules (`P1`–`P4`)
- **Primary survival model**: Breslow partial-likelihood Cox proportional hazards regression adjusted for numeric AJCC/TNM stage (`stage ∈ {1, 2, 3, 4}`), with each gene-panel score standardized to mean `0`, SD `1` within each pMMR/MSS cohort (so `HR = exp(beta)` is per +1 SD of score; protective `< 1.0`, adverse `> 1.0`).
- **Metrics reported per cohort & hypothesis**: exact Cox MLE `beta`, `HR` (95% CI), Wald `z`, LRT `p`, exact Rao Score `z`, Harrell's C-index (stage-only vs stage+score, `delta_c`), plus dual-null p-values (`seed = 20261215`, `B = 2,000`, `p_floor = 0.000500`):
  1. **Within-stage survival permutation (`p_perm`)**: permute `(time, event)` pairs strictly *within* each AJCC/TNM stage stratum `1..4` (`B = 2,000`), preserving exact stage-hazard confounding.
  2. **Expression-matched random panels (`p_panel`)**: `B = 2,000` random gene panels matched to the target genes' cohort mean expression (`200` nearest non-target genes per target gene), evaluated by the exact stage-adjusted Rao Score test.

### Hypotheses & Verdicts
- **`P1` (`CYT_8` stage-independent protective prognosis in pMMR/MSS CRC)**:
  - Per cohort passes if `HR <= 0.90` (protective, `beta < 0`) AND one-sided within-stage `p_perm < 0.05` AND one-sided matched-panel `p_panel < 0.05`.
  - Overall: `CONFIRMED` if `>= 2/3` cohorts pass AND `HR < 1.0` in all 3 cohorts; `REFUTED` if `HR >= 1.0` in all 3 cohorts; else `NOT CONFIRMED`.
- **`P2` (`WNT_9` stage-independent prognostic signal in pMMR/MSS CRC, two-sided)**:
  - Per cohort passes if `(|log(HR)| >= log(1.11))` (i.e. `HR <= 0.901` or `HR >= 1.11`) AND two-sided `p_perm < 0.05` AND two-sided `p_panel < 0.05`.
  - Overall: `CONFIRMED` if `>= 2/3` cohorts pass with the **same sign** (`sign(beta)`) across all 3 cohorts; `REFUTED` if `|log(HR)| < 0.05` in all 3 cohorts; else `NOT CONFIRMED`.
- **`P3` (`S_cross = z(CYT_8) − z(WNT_9)` stage-independent protective prognosis above TNM stage)**:
  - Per cohort passes if `HR <= 0.90` AND `delta_c > 0` AND one-sided `p_perm < 0.05` AND one-sided `p_panel < 0.05`.
  - Overall: `CONFIRMED` if `>= 2/3` cohorts pass AND `HR < 1.0` in all 3 cohorts; `REFUTED` if `HR >= 1.0` in all 3 cohorts; else `NOT CONFIRMED`.
- **`P4` (Stromal/CMS4 confounding & unmasking — `STROMA_6` adverse + `CYT_8` adjusted for `Stage + STROMA_6`)**:
  - **`P4a` (`STROMA_6` adverse prognosis above stage)**: per cohort passes if `HR >= 1.11` (`beta > 0`) AND one-sided adverse `p_perm < 0.05` AND `p_panel < 0.05`. Overall `CONFIRMED` if `>= 2/3` pass and `HR > 1.0` in all 3; `REFUTED` if `HR <= 1.0` in all 3; else `NOT CONFIRMED`.
  - **`P4b` (`CYT_8` protective after adjusting for BOTH `Stage` AND `STROMA_6`)**: per cohort passes if `HR_adj <= 0.90` AND one-sided `p_perm < 0.05` AND `p_panel < 0.05`. Overall `CONFIRMED` if `>= 2/3` pass and `HR_adj < 1.0` in all 3; `REFUTED` if `HR_adj >= 1.0` in all 3; else `NOT CONFIRMED`.
- **Descriptive secondary readouts (do not alter primary verdicts)**: Overall Survival (`OS`) in all 3 cohorts, `GSE39582` adjustment for `stage + location + adjuvant chemo`, and `coad_silu_2022` `CMS` distribution of top-quartile `S_cross` ("hot") pMMR tumors.

## Reading written in advance
`CONFIRMED` on `P1`, `P3`, or `P4b` demonstrates that cytotoxic T-cell programs surviving our 2026 replays predict relapse-free survival *inside pMMR/MSS colorectal cancer* beyond TNM stage and 2,000 matched random gene panels across microarray and bulk RNA-seq cohorts — and `P4a`/`P4b` directly quantifies whether CAF/stromal contamination (`POSTN/FAP/COL1A1`) confounds or masks bulk cytotoxic prognosis. `NOT CONFIRMED` or `REFUTED` honestly bounds the prognostic utility of these surviving programs in pMMR/MSS disease. Research only; zero clinical claims.

## Command
`uv run --project aureliadb python -I -B sim/pmmr_crc_rfs_prognostic.py --geo-dir GEO_DIR --cbio-dir CBIO_DIR --out results/pmmr_crc_rfs_prognostic_20261215_result.json`
