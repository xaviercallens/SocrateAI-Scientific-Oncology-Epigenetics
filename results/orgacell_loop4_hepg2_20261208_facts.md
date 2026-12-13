# Loop 4 call: CellGemma's predicted HepG2 signatures in the four tissues of loop 3 — no signal in liver metastasis

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Rule: `protocol/ORGACELL-TISSUE-MATCH-PREREG.md` (the predicted HepG2 set is added in a second call with the
  same code, constants and seeds; every source is cut to the decoded knockdowns; **secondary and descriptive**).
- Code: the frozen copy `orgacell_bridge_runs/frozen_c375742/sim/orgacell_tissue_match_run.py`, engine unchanged
  (`sim/orgacell_tissue_match.py`, sha256 `be259d8c…`).
- Predicted set: `hepg2_cellgemma_signatures.npz` (sha256 `07196566…`), 152 knockdowns; the HepG2 run itself
  FAILED its accuracy test, so this source is **not validated** (`results/hepg2_cellgemma_20261208_facts.md`).
- Run once, 2026-12-08 18:24 to 19:44 UTC. Result `orgacell_loop4_hepg2_20261208_result.json` (sha256
  `8ec08b85…`), log `orgacell_loop4_hepg2_20261208_log.txt`.

## Predicted against measured HepG2, per tissue (199 gene-relabelled copies, p cannot go under 0.005)
| tissue | measured HepG2: z, p | predicted HepG2: z, p |
|---|---|---|
| healthy marrow (60 cells) | +1.24, 0.100 | +0.51, 0.290 |
| myelofibrosis spleen (20 cells) | +4.07, 0.010 | +1.67, 0.050 |
| control spleen (20 cells) | +2.08, 0.020 | +0.65, 0.255 |
| **liver metastasis (20 cells)** | **+1.80, 0.015** | **−1.64, 0.960** |

- In liver metastasis, the tissue the liver line was meant for, the predicted HepG2 set does worse than its
  relabelled copies (real gain 0.086 against 0.095 for the copies).
- In myelofibrosis spleen it reaches p = 0.050 (one uncorrected secondary test).
- With the sources cut to 152 knockdowns, the three primary pairs of loop 3 read as before: 1 of 3 at 0.0167
  (measured HepG2 in liver metastasis, p = 0.015); reading unchanged.
- For comparison, CellGemma's K562 set on these sections: p 0.925, 0.625, 0.95, 0.105.

## What this says
CellGemma's predicted HepG2 signatures do not carry the measured HepG2 signal into liver metastasis tissue. This
fits the failed accuracy test of the same run: for HepG2 the model adds little beyond the average shift.
