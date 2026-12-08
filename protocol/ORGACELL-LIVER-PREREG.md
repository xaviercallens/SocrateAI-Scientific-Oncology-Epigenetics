# Pre-registration: HepG2 signatures on fresh healthy liver sections (OrgaCell x CellGemma loop 7)

Written 2026-12-08 by a language model (Claude), before any fit on these sections and before the HepG2 GPU run
has ended. Not human-checked. Research only. No clinical claim. Owner's request: « des signatures CellGemma
recalculées pour des cellules du foie ».

## Why this loop
- Liver is the only tissue where the lead of knockdown signatures over their copies had a size that could matter
  (loop 3: 0.011 to 0.028 of R²; loop 5: about half of it stays with the Hallmark modules in the baseline). Both
  readings rest on the same two sections of one liver metastasis, used in loops 1, 2, 3 and 5.
- The HepG2 signatures that CellGemma predicts (GPU run, `protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md`) need a liver
  tissue that has not been looked at with any other question first.

## What has been read so far
- Of the four healthy liver sections: sizes only. No fit, no target value, no result.
- The HepG2 GPU run is in progress; no model output of that run has been scored or read.
- The run code `sim/orgacell_liver_run.py` (sha256 `b85eb8cc…`), the step runner `sim/orgacell_modules_run.py`
  (sha256 `d89fcef5…`), the engine `sim/orgacell_tissue_match.py` (sha256 `be259d8c…`) and the module reader
  `sim/gene_modules.py` (sha256 `94a021f8…`) were written and self-tested on synthetic sections before this file.

## Data, fixed
| section (GEO GSE240429, healthy adult liver, one donor, Visium) | usable spots | median genes per spot | role |
|---|---|---|---|
| C73 A1 | 2,377 | 2,228 | used |
| C73 B1 | 2,342 | 1,868 | used |
| C73 C1 | 2,275 | 3,515 | used |
| C73 D1 | 2,260 | 1,886 | reserve, not read |

- Section rule: the first three sections in GEO order with a median of at least 1,000 genes per usable spot (the
  rule of loop 5). 6 ordered pairs × 10 targets = 60 cells.
- The series gives raw matrices (all 4,992 barcodes); the reader keeps spots under tissue with at least 100
  counts. Values are log1p of counts per 10,000; symbols upper-cased; first of duplicates kept. The positions file
  is named `tissue_positions_list` in the series and was saved as `tissue_positions` for the reader; content
  unchanged.
- All 6,449 signature genes and 4,338 of the 4,384 Hallmark genes are present.
- sha256 of every file is in `SHA256SUMS.txt` beside the data and is copied into the result file. GEO publishes no
  checksum and no explicit licence for this series; use is local.
- The four sections come from one donor and one tissue block. A result here is about this liver.

## Method, fixed
The test of loops 3 and 5, unchanged: targets by rule (10 top-variance genes of the source section), ridge model
fitted on the source section and scored on the destination, gain of a signature set over a baseline, mean gain over
the 60 cells, 199 gene-relabelled copies (seeds 20261208 + j), p = (1 + copies at or above the real set) / 200.
Baselines: plain, and with the 50 MSigDB Hallmark scores (2023.2.Hs, sha256 `8ff1f036…`), as in loop 5.

## Part A, measured signatures (run now)
Signatures `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`), 152 knockdowns × 6,449 genes.

**Question A1 (3 tests, Bonferroni).** `k562_obs`, `hepg2_obs`, `jurkat_obs`, plain baseline. A source passes if
p ≤ 0.05 / 3 = 0.0167.
- "the liver finding extends to healthy liver": at least one source passes;
- "it does not extend to healthy liver": none does.

**Question A2 (gated).** Only for a source that passed A1: the same test with the modules in the baseline, at
0.0167. Readings as in loop 5: "information beyond the Hallmark modules", "no evidence beyond", "mixed",
"not opened".

**Tissue match, descriptive.** HepG2 is the line that matches liver. Per-cell gain of `hepg2_obs` minus each other
measured line, per baseline, with a bootstrap interval over cells (10,000 draws, seed 0; too narrow, cells share
sections).
- "tissue-specific": `hepg2_obs` passes A1 and its mean gain is above both other measured lines;
- "generic": a line that does not match (K562 or Jurkat) reaches p ≤ 0.05 as well.

**Secondary.** The Hallmark sets as a source (yardstick). `k562_cellgemma`, plain baseline.

## Part B, CellGemma's predicted HepG2 signatures (run when the GPU run has ended)
- Source: `hepg2_cellgemma_signatures.npz` written by the single analysis of the GPU run (mean of 3 decodes per
  knockdown, minus the control cell; MODEL PREDICTION, probably in training). Every source is cut to the
  knockdowns decoded for HepG2, so the predicted and the measured HepG2 sets are compared on the same knockdowns.
- **Part B runs whatever the GPU run's verdict against measured cells**, if at least 100 knockdowns are complete.
  With fewer it is not run, and that is reported.

**Question B1 (1 test).** `hepg2_cellgemma`, plain baseline, p ≤ 0.05.
**Question B2 (gated).** Only if B1 passes: `hepg2_cellgemma` with the modules in the baseline, p ≤ 0.05.
- B1 passes: "CellGemma's predicted HepG2 signatures carry gene-specific information about spatial expression in
  healthy liver"; with B2: "beyond the Hallmark modules"; without: "not shown beyond the Hallmark modules".
- B1 fails: "no evidence".

**Descriptive.** `hepg2_obs` on the same knockdowns, both baselines; per-cell gain of the predicted set minus the
measured set, with a bootstrap interval. If the measured set passes and the predicted set does not, the reading is
"the measured signatures carry something that CellGemma's predictions do not".

Parts A and B are two families (measured, predicted), each at 0.05.

## Preflight
No new simulation was run for this loop. The registered tests are the ones already simulated, on worlds built to
the size of liver sections (two sections of 1,200 and 1,900 spots, 20 cells). This design is larger (three
sections of about 2,300 spots, 60 cells). Rules and results are in `protocol/AMENDMENTS.md`:
- plain baseline, measured signatures, threshold 0.0167 (2026-12-07, first preflight): no false pass in 5 worlds
  without programme; a programme carrying 10 % of each target's variance along one signature detected in 5 of 5;
  3 % in 3 of 5;
- modules in the baseline, measured signatures, threshold 0.0167 (2026-12-07, loop 5): no false pass in 5 null
  worlds, none in 5 worlds where the programme is a module score, 5 of 5 for 10 % along a signature;
- plain baseline, a matrix predicted by CellGemma (the K562 predictions), threshold 0.025 (2026-12-08, loop 6):
  no false pass in 5 null worlds (1 of 5 at 0.05), 5 of 5 for 10 % along a predicted signature.

Not simulated: question B2 (a predicted matrix with the modules in the baseline), and the predicted HepG2 matrix
itself, which does not exist yet; the K562 predictions stand in for its shape. The tests answer about effects of
about 10 % or more. A null leaves smaller effects open.

## Limits
- One donor, four neighbouring sections: prediction from one section to the next is easier than between patients.
  The copies face the same task, so the test stays valid, but a pass does not extend to other livers.
- Healthy liver is not a liver metastasis: part A is an extension of loop 3's liver reading, not a replication.
- HepG2 comes from a liver tumour of an adolescent; healthy adult hepatocytes are the nearest tissue available here, not
  the same cells.
- The 152 knockdowns are essential genes; many have a similar, generic effect.
- "Beyond Hallmark" is not "beyond all known biology".

## Order
1. This file is committed alone.
2. Part A, one run: `python3 -I -B sim/orgacell_liver_run.py --run-a <out dir A> [workers]`.
3. Part B, one run, after the GPU run's single analysis:
   `python3 -I -B sim/orgacell_liver_run.py --run-b <out dir B> <hepg2_cellgemma_signatures.npz> [workers]`.
4. A facts file after each part, whatever the result; intermediates on the data disk with their sha256.
5. What follows, fixed now:
   - A1 fails for every source: knockdown signatures show nothing in healthy liver; with the spleen effects being
     negligible, this bridge from cell-line knockdowns to tissue is closed, and part B is still run and reported;
   - A1 passes, A2 does not: in liver too, known modules are enough;
   - A1 and A2 pass: the reserve section D1 and sections from other patients (for example GEO GSE238264, liver
     cancer) are the next test, registered before any look;
   - part B decides whether CellGemma's predicted HepG2 set can stand in for the measured one in tissue.
