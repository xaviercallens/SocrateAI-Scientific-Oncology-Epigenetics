# Replay of a recent article (Loop 3): pharmacological MBD2 inhibition (KCC-07) versus genetic siMbd2 knockdown in breast cancer (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Article and data
Mahmood N, Dumas O, Arakelian A, Szyf M, Rabbani SA, *Translational Oncology* 2026 (Dec 2, 2026; 103137), "Pharmacological targeting of the epigenetic reader methyl-CpG-binding domain protein 2 with a small-molecule inhibitor, KCC-07, suppresses breast cancer growth in vitro and in vivo". PMID `43125741`, `PMC13852938`, `doi:10.1016/j.tranon.2026.103137` (identifiers and full text read live via NCBI E-utilities PMC XML on 2026-12-14).

Data: GEO **GSE317591**, file `GSE317591_Genes.RawCounts.csv.gz` (864 KB, sha256 `57f4ca726716c8eca9e2ccdf518b6474e33e16c2c0495bf84af57425576a90e1`, `55,335` Ensembl gene rows × `12` RNA-seq libraries in murine `PyMT-R221A` breast cancer cells):
- `C_1_PyMT_RNA`, `C_2_PyMT_RNA`, `C_4_PyMT_RNA` (`n = 3`): DMSO vehicle control
- `KCC_1_PyMT_RNA`, `KCC_2_PyMT_RNA`, `KCC_4_PyMT_RNA` (`n = 3`): 40 µM `KCC-07` (72 h)
- `siRNA_C_1_RNA`, `siRNA_C_2_RNA`, `siRNA_C_3_RNA` (`n = 3`): scramble siRNA control
- `siMBD2_1_RNA`, `siMBD2_2_RNA`, `siMBD2_3_RNA` (`n = 3`): `siMbd2` knockdown

CPU-only (`numpy`, `scipy`), run time < 15 s.

## What was looked at before this rule (including `IM-07` full-file completeness preflight)
1. **`IM-07` full-file non-empty numeric completeness check**: parsed all `55,335` rows × `12` numeric columns (`cols[2:]`) with **`0` bad/truncated/empty rows** before writing this rule.
2. Only GEO GSM metadata, CSV header, presence of the 11 named gene symbols, and a **control-only** (`C_1/2/4` + `siRNA_C_1/2/3`, 6 control libraries) feasibility & ceiling pilot. **No `KCC-07` or `siMBD2` count value or treatment contrast was read or computed before this commit.**
3. Known before the run from control-only inspection:
   - `12,710` genes are expressed in controls (mean CPM ≥ 1.0). All 11 named genes are present; `Mx2` has low baseline expression in controls (`mean log2(CPM+1) = 0.747`, below the 1.0 CPM cutoff — disclosed in advance).
   - Comparing the two untreated control arms (`DMSO` vs `siRNA_scramble`) alone yields `869` DEGs (`q < 0.05`, `|log2FC| > 0.5`), proving why `KCC-07` must be compared strictly against `DMSO` and `siMbd2` strictly against `siRNA_scramble` (never pooled controls).
   - With `n = 3` vs `3`, exact sample-label permutation has `C(6, 3) = 20` partitions, so the minimum attainable one-sided exact p-value is **`p_floor = 1/20 = 0.0500`** (cannot fall strictly below `0.05`; disclosed in advance per `WRITER-INSTRUCTIONS.md` §4 defect 5).

## Claims (the paper's own words, with their place)
- **R0 (Manipulation check, Fig. 5C, Table S5)**: "Notably, `Mbd2` was identified as the most significantly downregulated gene, further indicating successful knockdown ... the expression of the gene encoding urokinase-type plasminogen activator (`Plau`; also known as uPA) is significantly downregulated following `Mbd2` knockdown (`log2FoldChange = -0.74`)."
- **R1 (KCC-07 upregulation asymmetry, Fig. 2B)**: "We identified 1101 differentially expressed genes (DEGs) following KCC-07 treatment (cutoff for DEGs: FDR < 0.05 and |log2(fold change)| > 0.5) ... more genes were upregulated than downregulated (768 upregulated vs. 333 downregulated)."
- **R2 (KCC-07 named marker program, Fig. 3D, Fig. 5A, Fig. 5D)**: Induction of replication-stress/DNA-damage markers (`Polk`, `Cdk18`, `Plk3`, Fig. 3D) and shared upregulated targets (`Xdh`, `Cnnm2`, `Mx2`, Fig. 5D) alongside downregulation of `Postn` (Fig. 5A). Tested as the pre-registered 7-gene directional composite (`+Polk, +Cdk18, +Plk3, +Xdh, +Cnnm2, +Mx2, -Postn`) in `KCC-07` vs `DMSO`.
- **R3 (`siMbd2` opposite asymmetry, Fig. 5C)**: "Our RNA-Seq results revealed 44 DEGs in `siMbd2` vs scramble (FDR < 0.05 and |log2FC| > 0.5) ... when `Mbd2` was genetically depleted in PyMT-R221A cells using siRNA, the number of downregulated genes was nearly twice the number of upregulated genes."
- **R4a (Transcriptome-wide divergence between `KCC-07` and `siMbd2`, Fig. 5D)**: "The findings indicate that the gene signatures influenced by the genetic depletion of the gene encoding MBD2 are different from those affected by the pharmacological inhibition of MBD2's downstream signaling through KCC-07." Tested continuously via Spearman `rho` between `log2FC(KCC-07 vs DMSO)` and `log2FC(siMbd2 vs Scramble)` across all `12,710` expressed genes (testing whether poor DEG overlap reflects genuine genome-wide divergence rather than a thresholding artefact).
- **R4b (Fig. 5D 5-gene exact directional pattern)**: "Comparison of DEGs from `Mbd2` knockdown and `KCC-07` treatment ... identified only five overlapping genes: `Xdh`, `Cnnm2`, `Mx2`, `Hook1`, and `Mest` (Fig. 5D). Among these, `Xdh`, `Cnnm2`, and `Mx2` were consistently upregulated, whereas `Hook1` and `Mest` were regulated in opposite directions."

Not replayed: in vitro proliferation/invasion/flow-cytometry assays, Western blots, BioPlex PPI network, `MMTV-PyMT` germline knockout primary tumors from ref [9], in vivo mouse tumor growth / lung metastasis / blood biochemistry, and the external Fischer 343-gene p53 list (not deposited in `GSE317591`).

## Definitions (fixed)
- Normalization: library-size CPM per sample, transformed to `y = log2(CPM + 1)`. Expressed universe: genes with mean CPM ≥ 1.0 across the 6 control samples (`12,710` unique gene rows; duplicate symbols resolved by highest control mean expression).
- Differential expression (for `n = 3` vs `3`): empirical-Bayes moderated two-sample t-test (`d0 = 4.0`, prior `s0^2 = median(s^2 > 0)` across the expressed universe, `df = d0 + 4 = 8`), Benjamini-Hochberg FDR across all expressed genes (`q < 0.05` and `|log2FC| > 0.50`, matching the paper's thresholds).
- Dual-null controls for R2 (7-gene directional composite):
  1. **2,000 expression-matched random 7-gene panels** (seed `20261214`, `p_floor = 0.000500`) drawn from the 200 non-target expressed genes closest to each target in control mean expression (for `Mx2`, closest 200 expressed genes).
  2. **Exact sample-label permutation (`C(6, 3) = 20`, `p_floor = 0.0500`)**: requires observed composite to attain rank `1/20` (`p_exact <= 0.05`).

## Decision rule (fixed before the run)
- **R0 (`siMbd2` manipulation check)**: `CONFIRMED` if `log2FC(Mbd2) <= -0.50` AND `mod_q(Mbd2) < 0.05` AND `log2FC(Plau) <= -0.35` AND `mod_p(Plau) < 0.05`; `REFUTED` if `log2FC(Mbd2) >= 0.0`; else `NOT CONFIRMED`.
- **R1 (`KCC-07` upregulation asymmetry)**: `CONFIRMED` if `n_deg >= 200` AND `up_share >= 0.55` AND two-sided binomial `p(n_up vs n_down) < 0.001`; `REFUTED` if `n_deg == 0` or `n_up < n_down`; else `NOT CONFIRMED`.
- **R2 (`KCC-07` 7-gene marker composite)**: `CONFIRMED` if `composite >= +0.30` AND `p_panel < 0.05` AND exact `p_exact <= 0.05` (`1/20`); `REFUTED` if `composite <= 0.0` (when control-only planted power at `0.50` ≥ `0.80`, else `INCONCLUSIVE`); else `NOT CONFIRMED`.
- **R3 (`siMbd2` downregulation asymmetry)**: `CONFIRMED` if `n_deg >= 10` AND `down_share >= 0.55`; `REFUTED` if `n_deg >= 10` AND `n_up >= n_down`; `INCONCLUSIVE` if `n_deg < 10`; else `NOT CONFIRMED`.
- **R4a (`KCC-07` vs `siMbd2` continuous transcriptomic divergence)**: `CONFIRMED` if transcriptome-wide Spearman `rho < 0.25`; `REFUTED` if `rho >= 0.40`; `NOT CONFIRMED` if `0.25 <= rho < 0.40`.
- **R4b (Fig. 5D 5-gene directional pattern)**: `CONFIRMED` if all `5/5` match (`Xdh, Cnnm2, Mx2` positive in both; `Hook1, Mest` opposite signs between `KCC-07` and `siMbd2`); `NOT CONFIRMED` if `3–4/5` match; `REFUTED` if `<= 2/5` match.

## Pre-run feasibility (`IM-01` / `LL-44`) and control ceiling (`IM-02` / `LL-45`)
Measured strictly on the 6 control samples (`18` balanced mixed-control 3v3 splits excluding the pure DMSO-vs-Scramble split; zero `KCC-07` or `siMbd2` values read):
- **DEG null ceiling**: across all `18` mixed-control splits, moderated-t DEGs (`q < 0.05`, `|log2FC| > 0.5`) = **`mean 0.0`, `max 0`**.
- **Marker-panel calibration & power**: under `plant = 0.00`, composite mean `+0.000` (SD `0.111`), full-rule (`p_panel < 0.05 & >= 0.30`) pass rate = **`0.000`**; under `plant = 0.50`, full-rule pass rate = **`1.000`** (`100%`).

## Reading written in advance
`CONFIRMED` on R1–R2 confirms that `KCC-07` relieves transcriptional repression (net upregulation) and induces the named markers in `PyMT-R221A` RNA-seq beyond expression-matched random panels. `CONFIRMED` on R4a–R4b confirms the paper's key epigenetic finding that small-molecule MBD2 DNA-binding inhibition (`KCC-07`) produces a distinct transcriptional profile from genetic `Mbd2` mRNA knockdown (`siMbd2`). One murine cell line (`n = 3/group`), mRNA only, zero clinical claims. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/mbd2_kcc07_breast_replay.py --run DATA_DIR --out results/mbd2_kcc07_breast_replay_20261214_result.json`
