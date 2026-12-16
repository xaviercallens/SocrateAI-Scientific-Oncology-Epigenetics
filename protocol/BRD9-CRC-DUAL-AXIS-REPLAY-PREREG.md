# Replay of a recent article: BRD9 dual MYC/cell-cycle and STAT1/IRF1/PD-L1 transcriptional programs in colorectal cancer (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-04.*

## Article and data
Qian C, Fu G, Fu Y, Li F, Shi X, et al., *Clinical and Translational Medicine* 2026 (Dec 2026), "BRD9 coordinates tumour-intrinsic proliferation and immune evasion through MYC- and STAT1-dependent transcriptional programs and promotes immunotherapy resistance in colorectal cancer". PMID `43159214`, `PMC13850867`, `doi:10.1002/ctm2.70944` (identifiers and full text read live via NCBI E-utilities PMC XML on 2026-12-14).

Data: GEO **GSE324386**, file `GSE324386_raw_count_matrix.csv.gz` (1.3 MB, 51,826 murine genes × 29 samples, all `batch1`, MC38 murine colorectal cancer cells):
- `BKO_1..BKO_4` (`n = 4`): `Brd9` CRISPR-Cas9 knockout
- `WT_1..WT_18` (`n = 18`): CRISPR-Cas9 wildtype control
- `LKO_1..LKO_4` (`n = 4`): `Limch1` CRISPR-Cas9 knockout (same cell line, same batch — biological specificity comparator)
- `RKO_1..RKO_3` (`n = 3`): `Rad51d` CRISPR-Cas9 knockout (same cell line, same batch — biological specificity comparator)

Pinned input SHA-256 inside the script: `142c712a7dabd2dacc64fe820efc9b2028373132c384bfac76053cc0c6658a5a`. CPU-only (`numpy`, `scipy`), run time < 30 s.

## What was looked at before this rule
Only GEO sample metadata (`GSE324386` GSM titles and characteristics), CSV header (`gene_id` + 29 sample column names), total row count (`51,826`), presence of the 14 gene symbols, and a **WT-only** (`WT_1..WT_18`) feasibility and control-ceiling pilot (expression mean/SD in WT and fake 4-vs-14 WT splits). **No count value from `BKO`, `LKO`, or `RKO` was read, and no knockout contrast was computed before this commit.** Known before the run from WT-only inspection: all 12 primary/reference genes (`Brd9`, `Myc`, `Ccnd1`, `Cdk4`, `Cdk6`, `Cdkn1a`, `Cdkn1b`, `Stat1`, `Irf1`, `Cd274`, `Jak1`, `Jak2`) plus `Rad51d` are expressed in WT (mean CPM ≥ 1.0; expressed universe = `12,087` genes), whereas `Limch1` has WT mean `log2(CPM + 1) = 0.040` (essentially unexpressed in WT).

## Claims (the paper's own words, with their place)
- **R0 (Manipulation check, Fig. 1D)**: `Brd9` mRNA is reduced in `Brd9`-knockout MC38 cells versus control.
- **R1 (Section 3.4, Fig. 3B–M, Fig. S15C)**: "BRD9 loss ... downregulated `Myc` (Figure S15C) ... confirmed decreased c-MYC alongside reduced Cyclin D1 [`Ccnd1`], CDK4 [`Cdk4`], CDK6 [`Cdk6`] ... together with elevated p21 [`Cdkn1a`] and p27 [`Cdkn1b`]." Tested as the pre-registered 6-gene directional composite (`-Myc, -Ccnd1, -Cdk4, -Cdk6, +Cdkn1a, +Cdkn1b`), excluding `Brd9` itself.
- **R2 (Sections 3.3 & 3.5, Fig. 2B, Fig. 4C/K, Fig. S20)**: "BRD9 loss reduced ... `pd-l1` [`Cd274`] mRNA ... BRD9 depletion reduced ... `Stat1` mRNA (Figure 4C) ... whereas `IRF1` protein and mRNA levels were decreased (Figure 4J,K)." Tested as the pre-registered 3-gene directional composite (`-Stat1, -Irf1, -Cd274`).
- **R3 (Combined dual-axis program, Abstract & Section 5)**: "BRD9 promotes CRC progression by sustaining two parallel transcriptional programs: an MYC-dependent cell-cycle program ... and a STAT1/IRF1/PD-L1 program." Tested as the 9-gene directional composite combining R1 and R2 (`7` down + `2` up, excluding `Brd9`).
- **R4 (Section 3.5, Fig. 4F/I)**: "By contrast, total and phosphorylated JAK1 and JAK2 were largely unchanged (Figure 4D–I; Figure S21B,C)." Tested on `Jak1` and `Jak2` mRNA against the paper's own DEG magnitude cutoff (`|log2FC| > 0.5`, Section 2.1).
- **R5 (Knockout specificity against batch-matched CRISPR-Cas9 controls in `GSE324386`)**: Tests whether the 9-gene dual-axis composite shift in `BKO` vs `WT` is strictly stronger than in `LKO` (`Limch1`-KO, `n = 4`) vs `WT` and `RKO` (`Rad51d`-KO, `n = 3`) vs `WT`, via direct exact permutation between `BKO` and each comparator KO (`C(8,4) = 70` for `BKO` vs `LKO`, `p_floor = 0.014286`; `C(7,4) = 35` for `BKO` vs `RKO`, `p_floor = 0.028571`).

Not replayed: Western blots, flow cytometry, ChIP-qPCR, luciferase assays, human TMA/TCGA-COAD analyses, CT26/HCT116 cell lines, PROTAC FHD-609 / AMX-883 pharmacology, and in vivo mouse/anti-PD-1 experiments (no matrices deposited in `GSE324386`).

## Definitions (fixed)
- Normalization: library-size CPM per sample (`counts / sum(counts) * 1e6`), transformed to `y = log2(CPM + 1)`.
- Expressed universe for matched random panels: genes with mean CPM ≥ 1.0 across `WT_1..WT_18` (`12,087` genes), excluding all 14 named study/control genes.
- Per-gene effect: `log2FC = mean(y_KO) - mean(y_WT)` with two-sided Welch t-test (`scipy.stats.ttest_ind(..., equal_var=False)`) and Benjamini-Hochberg FDR across the 9 primary target genes (reported per gene alongside composites; not the composite pass gate because WT-only preflight showed `all-9-BH` power is only `0.09` even at `log2FC = 1.0`).
- Directional composite for gene set `S` with pre-registered signs `s_g in {-1, +1}`:
  - Per-sample score: `score(j) = mean_{g in S} (s_g * y_{g,j})`
  - Contrast: `C(S) = mean(score_KO) - mean(score_WT) = mean_{g in S} (s_g * log2FC_g)` (positive = matches the paper's claimed direction).
- Two independent null controls (both required for R1–R3):
  1. **Exact sample-label permutation (`C(22, 4) = 7,315` exact subsets)**: computes `C(S)` across every possible 4-vs-18 partition of the 22 (`BKO + WT`) samples; exact one-sided `p_perm = #{perm >= obs} / 7315` (`p_floor = 1/7315 = 0.000137`). Preserves full gene-gene correlation structure.
  2. **Expression-matched random gene panels (`B = 2,000`, seed `20261214`)**: for each target gene `g`, draw uniformly from the 200 expressed non-target genes closest to `g` in WT mean `log2(CPM + 1)`, apply the same sign `s_g`, and compute `p_panel = (1 + #{rand >= obs}) / 2001` (`p_floor = 0.000500`).

## Decision rule (fixed before the run)
- **R0 (Brd9 knockdown)**: `CONFIRMED` if `log2FC(Brd9) <= -0.50` and exact one-sided `p_perm < 0.01`; `REFUTED` if `log2FC(Brd9) >= 0.0` (with planted power ≥ 0.80 at `-0.50`); else `NOT CONFIRMED`.
- **R1 (MYC/cell-cycle 6-gene axis)**, **R2 (STAT1/IRF1/PD-L1 3-gene axis)**, **R3 (combined 9-gene dual axis)**:
  - `CONFIRMED` if `C(S) >= +0.30` AND exact `p_perm < 0.05` AND matched-panel `p_panel < 0.05`.
  - `REFUTED` if `C(S) <= 0.0` AND WT-only planted power at `0.50` is ≥ 0.80 (if power < 0.80, `INCONCLUSIVE`).
  - `NOT CONFIRMED` if `C(S) > 0.0` but fails either the magnitude (`+0.30`) or one of the two null controls (`p_perm < 0.05`, `p_panel < 0.05`).
- **R4 (`Jak1` and `Jak2` unchanged)**:
  - `CONFIRMED` if both `|log2FC(Jak1)| < 0.50` and `|log2FC(Jak2)| < 0.50` AND neither has two-sided Welch `p < 0.05`.
  - `NOT CONFIRMED` if either gene has `|log2FC| >= 0.50` or two-sided Welch `p < 0.05` (with `REFUTED` if both have `|log2FC| >= 0.50` and `p < 0.05`).
- **R5 (Specificity vs `LKO` and `RKO`)**:
  - `CONFIRMED` if `C_BKO(R3) > C_LKO(R3)` with exact `BKO`-vs-`LKO` permutation `p < 0.05` (`C(8,4) = 70`, `p_floor = 0.0143`) AND `C_BKO(R3) > C_RKO(R3)` with exact `BKO`-vs-`RKO` permutation `p < 0.05` (`C(7,4) = 35`, `p_floor = 0.0286`).
  - `NOT CONFIRMED` if `C_BKO(R3)` exceeds only one comparator or fails `p < 0.05` against either.
  - `REFUTED` if `C_BKO(R3) <= min(C_LKO(R3), C_RKO(R3))` (while `R3` is positive); `INCONCLUSIVE` if `R3` itself is ≤ 0.

## Pre-run feasibility (`IM-01` / `LL-44`) and control ceiling (`IM-02` / `LL-45`)
Measured strictly on `WT_1..WT_18` (`300` fake 4-vs-14 splits, seed `20261214`, zero KO values read):
- **Null calibration (`plant = 0.0`)**:
  - `R1`: mean `+0.001` (SD `0.113`); `p_perm < 0.05` = `0.063`, `p_panel < 0.05` = `0.127`, conjunction `both` = `0.060`.
  - `R2`: mean `+0.004` (SD `0.114`); `p_perm < 0.05` = `0.043`, `p_panel < 0.05` = `0.017`, conjunction `both` = `0.017`.
  - `R3`: mean `+0.001` (SD `0.095`); `p_perm < 0.05` = `0.060`, `p_panel < 0.05` = `0.090`, conjunction `both` = `0.050`.
  - Disclosure: expression-matched random panels alone are slightly anti-conservative for co-regulated cell-cycle genes (`0.127` on R1), which is why the decision rule requires **conjunction** with exact sample-label permutation (calibrated at `0.017–0.060`).
- **Planted-signal power (`plant = 0.50`, paper's own DEG threshold)**:
  - `R1`: `both` power = `1.000`; `R2`: `both` power = `0.983`; `R3`: `both` power = `1.000`.
  - At `plant = 1.00`: `1.000` for all three axes.
- **Control ceiling check**: Under a planted `log2FC = 0.50` signal, the matched-panel null stays centred at `0.00` (cannot absorb the planted signal) and `p_panel` hits `<= 0.001` in >98% of draws; under null (`plant = 0.0`), conjunction false-positive rate stays ~`0.05`.

## Reading written in advance
`CONFIRMED` means that in the authors' deposited MC38 bulk RNA-seq counts (`GSE324386`), `Brd9` knockout shifts the named MYC/cell-cycle and/or STAT1/IRF1/PD-L1 transcripts in the paper's stated direction beyond both exact sample-label permutations and expression-matched random panels. It tests bulk mRNA in one murine cell line (`n = 4` vs `18`), not protein levels, ChIP occupancy, human clinical efficacy, or safety. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/brd9_crc_dual_axis_replay.py --run DATA_DIR --out results/brd9_crc_dual_axis_replay_20261214_result.json`
