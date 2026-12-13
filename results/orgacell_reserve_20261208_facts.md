# OrgaCell x CellGemma loop 6: on the reserve spleen section, CellGemma's predicted K562 signatures pass narrowly (p = 0.020 against 0.025); the Jurkat lead beyond the Hallmark modules is not seen again (p = 0.225)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.

- Rules: `protocol/ORGACELL-RESERVE-PREREG.md` (`c3a9603`), committed before any fit involving MPN7.
- Preflight: both lines REGISTRABLE (`protocol/AMENDMENTS.md`, 2026-12-08, loop 6 entries).
- Code: `sim/orgacell_reserve_run.py` (sha256 `c87fe06d…`), step runner `sim/orgacell_modules_run.py` (sha256
  `d89fcef5…`), engine `sim/orgacell_tissue_match.py` (sha256 `be259d8c…`). Run once, 2026-12-08 04:30 to
  05:12 UTC, 6 workers at low priority; no restart.
- Result: `orgacell_reserve_20261208_result.json`; log `orgacell_reserve_20261208_log.txt`.
- Sections: myelofibrosis spleen MPN3, MPN5, MPN6 (used in loop 5) and MPN7 (never read; 4,660 usable spots). Only
  the 6 ordered pairs that include MPN7: 60 cells. 152 knockdowns × 6,449 genes; 199 gene-relabelled copies;
  seed 20261208.

## 1. Primary lines (threshold 0.05 / 2 = 0.025): 1 of 2 confirmed

| line | source, baseline | p | z | copies at or above | lead over the copies | verdict |
|---|---|---|---|---|---|---|
| A | CellGemma's predicted K562 signatures, plain | 0.020 | +2.51 | 3 of 199 | +0.0009 of R² | **CONFIRMED**, narrowly |
| B | measured Jurkat signatures, Hallmark modules in the baseline | 0.225 | +0.79 | 44 of 199 | +0.0004 | **NOT CONFIRMED** |

- **Line A, named reading:** "CellGemma's predicted K562 signatures carry gene-specific information about spatial
  expression in myelofibrosis spleen". Seen twice now on these sections (loop 5: p = 0.035, uncorrected; here
  p = 0.020 with the threshold fixed before).
- **Line B, named reading:** not confirmed. By the rule written before, loop 5's question 2 now reads **"no
  evidence beyond the Hallmark modules" for all three cell lines** in spleen.

## 2. The two directions do not agree (descriptive)

| step | fresh section scored (30 cells): lead, copies at or above | fresh section fitted (30 cells): lead, copies at or above |
|---|---|---|
| CellGemma K562, plain | +0.0006, 32 of 199 | +0.0013, 0 of 199 |
| Jurkat, modules in the baseline | +0.0016, 0 of 199 | −0.0007, 158 of 199 |
| Jurkat, plain (secondary) | +0.0020, 0 of 199 | +0.0023, 1 of 199 |

- Line A's pass comes from the cells where the model is fitted on MPN7 and scored on sections already used. When
  MPN7 is the section scored, the predicted set is not clearly ahead of its copies.
- Line B shows the opposite split. Only the plain Jurkat test is steady in both directions.
- This unevenness is a reason to read line A's pass with care.

## 3. Sizes
- Baseline R² on the destination section: median 0.09.
- CellGemma's predicted set adds +0.0004 of R² on average; its copies lose −0.0006. A real, repeatable signal of
  this size has no practical use for predicting tissue expression.
- Secondary, measured Jurkat set with the plain baseline: p = 0.005, z = +3.50, lead +0.0022. The plain lead of
  measured sets has now been seen three times in myelofibrosis spleen (loops 3, 5 and 6), each time about 0.002
  to 0.003 of R², without real improvement over the plain baseline (mean gains between −0.002 and +0.001): the
  real set mostly hurts less than its copies.

## 4. Targets chosen by the rule, MPN7 as source
S100A8, PPBP, CPLX3, ITGB3, TFRC, S100A9, RUFY1, GP1BB, PFN1, SNCA.

## 5. What can be said about spleen, after loops 3, 5 and 6
- Measured knockdown signature sets carry a small, repeatable amount of gene-specific information about spatial
  expression in myelofibrosis spleen (8 sections of one study used in fits, of which 6 myelofibrosis).
- No evidence that it goes beyond what the 50 Hallmark gene sets already give; the Hallmark sets alone do better.
- CellGemma's predicted K562 signatures pass the same kind of test at the registered threshold, narrowly, with a
  lead two to three times smaller than the measured sets' and an uneven pattern between directions.
- The cell line that matches the tissue (K562 for blood-forming tissue) was never ahead of the others.

## 6. Limits
- One more section of the same study and platform; half of the cells are fitted on sections used before.
- p = 0.020 against 0.025, one of two primary lines: a narrow pass.
- Line A says that the predicted set shares gene-level structure with tissue. It says nothing about whether
  CellGemma predicts a knockdown's effect correctly cell by cell (the owner threshold of the GPU runs tests that).
- CellGemma was probably trained on the K562 screen; its predicted signatures may carry that screen's structure.
- GEO series without explicit licence or checksums; sha256 recorded locally.

## Stored intermediate data
`orgacell_bridge_runs/loop6_c3a9603/modules_intermediate.npz` (sha256 `b990953deaa20f42…`) and `steps.jsonl`.

## Next
By the pre-registration: no further look at spleen. The liver questions go to fresh liver sections (loop 7,
`protocol/ORGACELL-LIVER-PREREG.md`, part A running).
