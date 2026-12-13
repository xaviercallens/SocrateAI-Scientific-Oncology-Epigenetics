# Pre-registration: tissue-matched signature test (OrgaCell x CellGemma loop 3)

Written 2026-12-07 by a language model (Claude), before any fit on a real section. Not human-checked.
Research only. Proposal: `docs/PROPOSITIONS-MODELES.md`, section 14. Owner's request: « des données spatiales de
sang et de moelle osseuse, proches de K562 […] commence par CPU ».

## What has been read so far
- Sizes of the sections: spots, genes, depth (`--sizes`). No fit, no target value, no result.
- The signatures were built from perturbation screens only (`sim/perturb_signatures.py`); no spatial data
  entered them.
- The run code `sim/orgacell_tissue_match_run.py` (sha256 `cbb084ee…`) and the engine
  `sim/orgacell_tissue_match.py` (sha256 `aa0b593c…`) were written and self-tested on synthetic sections
  before this file. They have not been run on a real section.

## Data, fixed
| tissue | sections (public Visium, filtered matrices) | usable spots | matched line |
|---|---|---|---|
| `marrow_healthy` | GEO GSE269875: hHBM1, hHBM2, hHBM3 | 1,157 / 759 / 805 | K562 |
| `spleen_mpn` | GEO GSE332563: MPN1, MPN2 (myelofibrosis, blood made in the spleen) | 4,991 / 4,894 | K562 |
| `spleen_control` | GEO GSE332563: CTRL1, CTRL2 | 4,542 / 4,954 | Jurkat |
| `liver_metastasis` | Zenodo 18306028: A_0069226, B_0069229 (loops 1 and 2) | 1,182 / 1,814 | HepG2 |

- A spot is kept if it is under tissue and has at least 100 counts. Values are log1p of counts per 10,000.
  Gene symbols are upper-cased; the first of duplicate symbols is kept.
- sha256 of every file is in `SHA256SUMS.txt` beside the data and is copied into the result file.
  GEO publishes no checksum and no explicit licence for these two series; use is local.

## Signatures, fixed
`signatures_3lines_v1.npz` (sha256 `7fffcb3c…`): 152 knockdowns × 6,449 genes, four sources.
- `k562_obs` (Replogle 2022), `hepg2_obs` and `jurkat_obs` (Nadig 2025): measured, one formula.
- `k562_cellgemma`: CellGemma's 3-decode mean from signature bank v1. MODEL PREDICTION, probably in training.

## Method, fixed (engine constants)
For every tissue, every ordered pair of its sections (source → destination), and every signature source:
1. **Targets:** the 10 genes of highest variance in the source section, among genes present in both sections,
   mitochondrial genes excluded. Each target in each ordered pair is one "cell" of the test.
2. **Target values** are z-scored within each section. The destination's values are used only to score.
3. **Baseline features:** the 50 next genes of highest variance (z-scored), and the same after kNN-Laplacian
   smoothing over the 6 nearest spots.
4. **Signature features:** the projection of each spot's z-scored expression on each of the 152 signatures,
   with the target gene removed from every signature, then z-scored.
5. **Fit:** ridge regression, 5-fold cross-validation on the source section, penalties 10^-2 to 10^4.
6. **Gain of a set** in a cell: R² on the destination with baseline + signature features, minus R² with the
   baseline alone.
7. **Statistic:** the mean gain over the tissue's cells.
8. **Null:** 199 copies of the same signature set with gene names permuted once per copy
   (seeds 20261208 + j). p = (1 + number of copies with a statistic at least as large) / 200.

## Primary tests (3), Bonferroni
- `k562_obs` in `marrow_healthy` (60 cells), `k562_obs` in `spleen_mpn` (20 cells), `hepg2_obs` in
  `liver_metastasis` (20 cells).
- **PASS** for a pair if p ≤ 0.05 / 3 = 0.0167, that is, the real set is among the 3 best of 200.
- Reading of a pass: "the measured signatures of the matched line carry gene-specific information about spatial
  expression in that tissue". It is not a claim about treatment or patients.

## Secondary readings, descriptive
- All 16 source × tissue p-values, uncorrected, with the statistic, its z against the copies, and the number of
  cells where the real set beats the median copy.
- **Match contrast**, per tissue: per-cell gain of the matched measured line minus each other measured line,
  with a bootstrap interval over cells (10,000 draws, seed 0). Cells share sections, so this interval is too
  narrow; it is a description, not a test.
- **Named readings:**
  - "tissue-specific": the primary pair passes and the matched line's mean gain is above both other measured
    lines;
  - "generic": measured lines that do not match the tissue reach p ≤ 0.05 as well;
  - "no evidence": no primary pair passes.
- **CellGemma against measured**, same line: `k562_cellgemma` beside `k562_obs` in every tissue.

## Preflight
`sim/orgacell_tissue_match_preflight.py`; rule and result in `protocol/AMENDMENTS.md` (2026-12-07):
**REGISTRABLE**. On simulated tissue, with 199 copies and the threshold 0.0167:
- no false pass in 5 worlds without any programme;
- a programme carrying 10 % of each target's variance along one signature is detected in 5 worlds of 5;
- 3 % is detected in 3 worlds of 5; 1 % in none.

The test therefore answers about effects of about 10 % or more. A null result leaves smaller effects open.
The preflight used 180 signatures and two sections of 1,200 and 1,900 spots; this run uses 152 signatures and
sections of 759 to 4,991 spots, so the figure is a guide, not a guarantee.

## Later sources
The HepG2 signatures predicted by CellGemma (`protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md`) are added in a second
call with the same code, constants and seeds. Every source is then cut to the knockdowns decoded for HepG2, so
the sets stay comparable. That reading is secondary and descriptive.

## Limits
- Three healthy marrow sections are thin (about 420 to 790 genes per spot).
- The 152 knockdowns are essential genes; many have a similar, generic effect.
- A null result does not show that signatures are useless in tissue: the test only detects a linear, gene-level
  programme shared by the two sections of a pair.

## Order
1. This file is committed alone.
2. One run: `python3 -I -B sim/orgacell_tissue_match_run.py --run <out dir>`.
3. The facts file is written whatever the result; intermediates (every cell's gain for the real set and each
   copy) are stored on the data disk with their sha256.
4. Next loop by the rule of the proposal: replicate on fresh sections if a matched line passes and leads;
   compare with known gene modules if every line passes alike; close this bridge after two nulls in a row on
   matched tissue.
