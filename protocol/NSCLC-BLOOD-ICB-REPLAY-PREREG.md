# Replay of a recent article (Loop 2): longitudinal blood gene expression under immune checkpoint blockade in metastatic NSCLC (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-04.*

## Article and data
Lusky F, Elshiaty M, Shi S, Gaissmaier L, Sakellariou A, Janke F, et al., *Translational Lung Cancer Research* 2026 (Nov 25, 2026; 15(11):347), "Blood gene expression under immunotherapy as potential biomarker for immune checkpoint blockade in non-small cell lung cancer". PMID `43141254`, `PMC13834787`, `doi:10.21037/tlcr-2026-1065` (identifiers and full text read live via NCBI E-utilities PMC XML on 2026-12-14).

Data: GEO **GSE305086** (Affymetrix GeneChip Human Genome U133 Plus 2.0, `GPL570`, RMA log2-normalized whole-blood expression, 173 human clinical/control samples):
- `GSE305086_Expression_matrix_final.csv.gz` (24 MB, sha256 `07ebeec615fb782549dcf23b146dc50d76046938ee4ea9d441724219ea8610a2`, semicolon-delimited, `26,452` probes × `173` samples)
- `GSE305086_series_matrix.txt.gz` (24 MB, sha256 `e86e2178dd84e8007ab70d23c78fc2dec7816cea8b531c86cbdf5033bb421013`, sample group and baseline/follow-up labels: `1LIO` 29 paired patients, `CHTIO` 22 paired patients, `2LIO` 25 paired patients, `control group` 21 age-matched healthy donors)
- `GPL570.annot.gz` (8.1 MB, sha256 `d7cd44352127b1e34f3a720ebea86093ef255a38f1612a85a2962b71bde8f394`, NCBI GEO probe-to-gene symbol annotation: `21,967` single-symbol probes covering `13,057` unique genes present in the matrix)

CPU-only (`numpy`, `scipy`), run time < 60 s.

## What was looked at before this rule
Only GEO sample metadata (`GSE305086_series_matrix.txt.gz` sample titles, groups, and pairing counts), CSV delimiter/header/row count (`26,452` probes × `173` columns, `173/173` exact match), `GPL570` probe-to-symbol mapping for the 12 named immunological genes, and a **control-only** (`n = 21` healthy donors) feasibility and control-ceiling pilot. **No patient (`1LIO`, `CHTIO`, or `2LIO`) expression value or contrast was read or computed before this commit.** Known before the run:
1. Of the 12 qPCR immunological genes named in Methods (`FAS, RORgt/RORC, FOXP3, IFNG, FASLv1/FASLG, PRF1, GATA3, PD1/PDCD1, CD247, GZMB, MKI67, TBX21`), **10 map to single-symbol `GPL570` probes in the deposited matrix** (`FAS` 4 probes, `RORC` 1, `IFNG` 1, `FASLG` 2, `PRF1` 2, `GATA3` 3, `PDCD1` 1, `CD247` 1, `GZMB` 1, `MKI67` 4), while `FOXP3` and `TBX21` have 0 probes in the deposited 26,452-probe matrix.
2. Table 3 of the paper reports `26,167` upregulated and `15,412` downregulated features (`41,579` total) on the full 54,675-probe array, whereas the deposited processed matrix contains `26,452` probes (a pre-filtered subset); therefore R2 tests the directional asymmetry (`n_up > n_down`) and massive deregulation count (`>= 5,000` at BH `FDR < 0.10`) rather than exact raw counts from the full 54,675-probe set.
3. Patient survival (`PFS`/`OS`) and `LTR`/`STR` labels are not included in `GSE305086` metadata and are therefore **not tested**.

## Claims (the paper's own words, with their place)
- **R1 (Results, "Global gene expression profiling" & "Blood expression of immunologically relevant genes", Fig. 1B, Table S7)**: "Affymetrix global blood gene expression showed good agreement with qPCR results, for example lower absolute expression of most immunologic genes analyzed by both methods at baseline vs. controls." Tested on the 10 mapped immunological genes in untreated 1L NSCLC (`1LIO + CHTIO` baseline, `n = 51`) vs age-matched healthy controls (`n = 21`).
- **R2 (Results, "Global gene expression profiling", Table 3)**: "Most pronounced were alterations in untreated patients of both the 1LIO and CHTIO subgroups, whose upregulated genes (n=26,167) compared to age-matched controls ... On the other hand, the downregulated genes (n=15,412) vs. controls." Tested across all `26,452` deposited probes (`1L` BL `n = 51` vs controls `n = 21`, two-sided Mann-Whitney U, BH `FDR < 0.10`).
- **R3a (Results, "Blood expression of immunologically relevant genes", Fig. 1B)**: "Under treatment, patients receiving 1LIO monotherapy showed an increase in absolute expression of all analyzed genes, which generally became significant vs. baseline values after four treatment cycles." Tested on paired `1LIO` (`n = 29` patients, `4C - BL`) across the 10 mapped genes.
- **R3b (same place)**: "In contrast, patients receiving CHTIO showed the opposite change with reduced expression of most genes under therapy." Tested on paired `CHTIO` (`n = 22` patients, `BL - 4C` > 0) across the 10 mapped genes.
- **R3c (same place — direct arm divergence)**: `1LIO` increases while `CHTIO` decreases on the 10-gene panel, tested as the direct interaction contrast `mean_1LIO(4C - BL) - mean_CHTIO(4C - BL) > 0`.
- **R4 (same place)**: "Pretreated patients before and during 2LIO showed similar changes as 1LIO patients ... and upregulation under treatment, which became significant for PD1 [`PDCD1`], GATA3, and MKI67." Tested on paired `2LIO` (`n = 25` patients, `4C - BL`) across the 10 mapped genes, with per-gene paired Wilcoxon signed-rank p-values reported alongside.
- **R5 (Results, Table 3 — longitudinal global quiescence)**: Table 3 reports `0` (`1LIO`), `1` (`CHTIO`), and `1` (`2LIO`) deregulated probes at `FDR < 0.10` between `4C` and `BL` (contrasting starkly with tens of thousands of probes at `BL vs ctrl`). Tested across all `26,452` probes by paired Wilcoxon signed-rank + BH `FDR < 0.10`.

Not replayed: qPCR measurements, lymphocyte-adjusted (`transcripts/lymphocyte`) expression, NLR/blood cell counts, PD-L1 TPS, PFS/OS survival models, `LTR` vs `STR` contrasts, `1C` timepoint, and `FOXP3`/`TBX21` (not in `GSE305086`).

## Definitions (fixed)
- Gene-level aggregation: for each single-symbol `GPL570` gene (`13,057` unique genes), average its mapped probes in the RMA log2 matrix.
- 10-gene immunological panel (`S_10`): `FAS, RORC, IFNG, FASLG, PRF1, GATA3, PDCD1, CD247, GZMB, MKI67`. Matched-panel universe: the remaining `13,047` unique single-symbol genes.
- **Dual-null controls (carrying forward Loop 1's methodological rule)** for every panel composite (`R1`, `R3a`, `R3b`, `R3c`, `R4`):
  1. **Sample/patient permutation (`B = 2,000`, seed `20261214`, `p_floor = 0.000500`)**: unpaired label permutation for `R1` (`51` vs `21`) and `R3c` (`29` vs `22` paired deltas); **paired within-patient sign-flip permutation** (`+-1` per patient applied jointly across all 10 genes, preserving gene-gene and within-patient correlation!) for `R3a` (`n = 29`), `R3b` (`n = 22`), and `R4` (`n = 25`).
  2. **Expression-matched random 10-gene panels (`B = 2,000`, seed `20261214`, `p_floor = 0.000500`)**: for each gene `g in S_10`, draw uniformly from the 200 non-target single-symbol genes closest to `g` in healthy-control mean expression.
- Global probe-level tests (`R2`, `R5`): two-sided Mann-Whitney U (`R2`) and two-sided paired Wilcoxon signed-rank (`R5`) across all `26,452` probes, BH-adjusted (`FDR < 0.10`, plus `FDR < 0.05` and `< 0.01` reported descriptively as in Table 3). For `R2`, also run `B = 100` label permutations to verify the null FDR < 0.10 ceiling.

## Decision rule (fixed before the run)
- **R1 (`ctrl - BL_1L`)**: `CONFIRMED` if `C_R1 >= +0.15` AND `p_perm < 0.05` AND `p_panel < 0.05`; `REFUTED` if `C_R1 <= 0.0` (when control-only power at `0.40` ≥ `0.80`, else `INCONCLUSIVE`); else `NOT CONFIRMED`.
- **R2 (Table 3 baseline global asymmetry)**: `CONFIRMED` if `n_sig_fdr010 >= 5000` AND `n_up > n_down` AND permutation `p < 0.05`; `REFUTED` if `n_sig_fdr010 == 0` or `n_up < n_down`; else `NOT CONFIRMED`.
- **R3a (`1LIO 4C - BL`)**, **R3b (`CHTIO BL - 4C`)**, **R4 (`2LIO 4C - BL`)**: `CONFIRMED` if `C >= +0.10` AND paired sign-flip `p_perm < 0.05` AND matched-panel `p_panel < 0.05`; `REFUTED` if `C <= 0.0` (power ≥ `0.80`, else `INCONCLUSIVE`); else `NOT CONFIRMED`.
- **R3c (`1LIO vs CHTIO` interaction)**: `CONFIRMED` if `C_R3c >= +0.15` AND arm-permutation `p_perm < 0.05` AND matched-panel `p_panel < 0.05`; `REFUTED` if `C_R3c <= 0.0` (power ≥ `0.80`, else `INCONCLUSIVE`); else `NOT CONFIRMED`.
- **R5 (Table 3 longitudinal quiescence)**: `CONFIRMED` if `max(n_1LIO, n_CHTIO, n_2LIO) <= 50` at paired Wilcoxon BH `FDR < 0.10` AND total longitudinal FDR < 0.10 probes `< 0.01 * max(1, n_R2)`; `REFUTED` if any arm exceeds `1,000` probes at `FDR < 0.10`; else `NOT CONFIRMED`.

## Pre-run feasibility (`IM-01` / `LL-44`) and control ceiling (`IM-02` / `LL-45`)
Measured strictly on the 21 healthy controls (`300` fake 10-vs-11 splits, seed `20261214`, zero patient values read):
- **Null calibration (`plant = 0.00`)**: mean `+0.002` (SD `0.099`); `p_perm < 0.05` = `0.057`, **`p_panel < 0.05` alone = `0.287`** (inflated by blood lymphocyte co-expression across individuals!), **conjunction full rule (`>= 0.15` + both `p < 0.05`) = `0.057`**.
- **Planted-signal power**: at `plant = 0.25`, conjunction power = `0.797`; at `plant = 0.40`, conjunction power = `0.993` (and even higher in the larger `51 vs 21` and paired `n = 22–29` patient arms).
- **Direct Loop-1 improvement applied**: catching the `28.7%` panel-only null inflation on control-only data before running confirmed why requiring **conjunction** of sample/patient permutation AND matched random panels is mandatory on correlated blood transcriptomes.

## Reading written in advance
`CONFIRMED` on R1–R5 means that in the authors' deposited RMA blood microarray matrix (`GSE305086`), the stated baseline depression, global deregulation asymmetry, opposing `1LIO` vs `CHTIO` longitudinal trajectories, `2LIO` upregulation, and/or global longitudinal quiescence reproduce under pre-registered dual-null controls. Because `GSE305086` is whole-blood RNA without lymphocyte counts or clinical outcomes, changes reflect blood composition plus per-cell transcription, and carry zero clinical or prognostic recommendation. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/nsclc_blood_icb_replay.py --run DATA_DIR --out results/nsclc_blood_icb_replay_20261214_result.json`
