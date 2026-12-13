# Pre-registration: one more look on the reserve spleen section (OrgaCell x CellGemma loop 6)

Written 2026-12-08 by a language model (Claude), before any fit that involves the reserve section. Not
human-checked. Research only. No clinical claim.

## Why this loop
Loop 5 (`results/orgacell_modules_20261208_facts.md`) left two observations that one test each does not settle:
- the measured Jurkat signature set still beat its gene-relabelled copies with the 50 Hallmark scores in the
  baseline (p = 0.010; one of three gated tests; K562 and HepG2 did not);
- CellGemma's predicted K562 signatures reached p = 0.035 with the plain baseline (one uncorrected secondary test;
  loop 3 had found nothing in four tissues).

Loop 5's pre-registration named no next step for a "mixed" reading. This loop is the writer's proposal.

## What has been read so far
- Loop 5's results on MPN3, MPN5 and MPN6, including the targets of those sections and every fit on them.
- Of MPN7: sizes only (4,660 usable spots, median 1,402 genes per spot). No fit, no target value, no result.
- The run code `sim/orgacell_reserve_run.py` (sha256 `c87fe06d…`), the step runner
  `sim/orgacell_modules_run.py` (sha256 `d89fcef5…`), the engine `sim/orgacell_tissue_match.py` (sha256
  `be259d8c…`) and the module reader `sim/gene_modules.py` (sha256 `94a021f8…`) were written and self-tested on
  synthetic sections before this file.

## Data, fixed
- Myelofibrosis spleen, GEO GSE332563: MPN3, MPN5, MPN6 (used in loop 5) and **MPN7 (never read)**.
- Only the ordered pairs that include MPN7: MPN3→MPN7, MPN5→MPN7, MPN6→MPN7, MPN7→MPN3, MPN7→MPN5, MPN7→MPN6.
  6 pairs × 10 targets = 60 cells. In 30 cells the fresh section is scored by a model fitted elsewhere; in 30 it
  is the section the model is fitted on.
- Spots, values, gene symbols, signatures (`signatures_3lines_v1.npz`, sha256 `7fffcb3c…`) and modules (MSigDB
  Hallmark 2023.2.Hs, sha256 `8ff1f036…`) as in loop 5.

## Method, fixed
The test of loops 3 and 5, unchanged: targets by rule (10 top-variance genes of the source section), ridge model
fitted on the source section and scored on the destination, gain of a signature set over a baseline, mean gain over
the 60 cells, 199 gene-relabelled copies (seeds 20261208 + j), p = (1 + copies at or above the real set) / 200.

## Primary lines (2), Bonferroni
| line | source | baseline | loop 5 |
|---|---|---|---|
| A | `k562_cellgemma` (MODEL PREDICTION, probably in training) | plain | p = 0.035 |
| B | `jurkat_obs` (measured) | with the 50 Hallmark scores | p = 0.010 |

- A line is **confirmed** if p ≤ 0.05 / 2 = 0.025 (the real set among the 5 best of 200).
- Reading of line A, confirmed: "CellGemma's predicted K562 signatures carry gene-specific information about
  spatial expression in myelofibrosis spleen". Not confirmed: "no evidence"; the loop 5 hint is then set aside.
- Reading of line B, confirmed: "measured Jurkat signatures carry information beyond the Hallmark modules in
  myelofibrosis spleen". Not confirmed: the reading of loop 5's question 2 becomes "no evidence beyond the Hallmark
  modules" for all three cell lines.
- Neither reading is a claim about treatment or patients.

## Secondary readings, descriptive
- `jurkat_obs` with the plain baseline (its lead with and without modules).
- For each step, the lead and the number of copies at or above the real set, separately for the 30 cells where
  the fresh section is scored and the 30 where it is fitted.

## Preflight
`sim/orgacell_reserve_preflight.py`; rule and result in `protocol/AMENDMENTS.md` (2026-12-08): **both lines
REGISTRABLE**. On simulated tissue, with 199 copies and the threshold 0.025:
- line A (predicted K562 matrix, plain baseline): no false pass in 5 worlds without programme; a programme
  carrying 10 % of each target's variance along one predicted signature is detected in 5 worlds of 5;
- line B (Jurkat matrix, module scores in the baseline): no false pass in 5; detected in 5 of 5.

The worlds have 20 cells and two sections of 1,200 and 1,900 spots; the run has 60 cells and sections of about
4,700 to 5,000 spots. The test answers about effects of about 10 % or more; a null leaves smaller effects open.

## Limits
- Half of the cells are fitted on sections that loop 5 already used; only MPN7 is new. This is one more section
  of the same study, not an independent cohort.
- The effects seen in spleen are very small (leads of about 0.001 to 0.003 of R²). A confirmation would establish
  that they are real, not that they are useful.
- A pass of line A says nothing about whether CellGemma's predictions are accurate cell by cell (that is the
  owner threshold of the GPU runs); it would say that the predicted set carries gene-level structure also present
  in tissue.
- After this run only CTRL3 (a control spleen, not downloaded) is left unread in this series.

## Order
1. This file is committed alone.
2. One run: `python3 -I -B sim/orgacell_reserve_run.py --run <out dir> [workers]`. Steps are checkpointed; a rerun
   after a crash only finishes the missing steps with the same seeds.
3. The facts file is written whatever the result; intermediates are stored on the data disk with their sha256.
4. No further look at spleen after this loop: the spleen questions are closed with whatever it shows. The liver
   questions go to fresh liver sections (loop 7).
