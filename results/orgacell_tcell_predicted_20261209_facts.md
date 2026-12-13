# OrgaCell: CellGemma's predicted Jurkat signatures in thymus (the predicted T-cell line), and loop 8 part B (liver)

*Written 2026-12-09 by a language model (Claude). Not human-checked. Research only. MODEL PREDICTION: the Jurkat and HepG2 screens of Nadig 2025 were very probably in CellGemma's training data.*

CellGemma's predicted Jurkat signatures carry no signal in healthy thymus: `p = 0.975`, below the relabelled copies, while the measured Jurkat set reaches `z = +12.05`. Its predicted HepG2 signatures carry none in liver cancer either (`p = 0.25`, `4.4 %` of the measured lead).

## 1. Predicted T-cell line (registered, one line, one run)

- **Rule:** `protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, section "What the signatures are for", written before any Jurkat output. The file is on the `#254` branch (`t4-tissue-match`) and is not yet on `main`. The rule fixes the 8 thymus sections of loop 8 (GEO GSE207205), the same ring of pairs, the frozen setting, 199 gene-relabelled copies, and at least 100 complete knockdowns. The threshold is `0.025`.
- **Input:** `jurkat_cellgemma_signatures.npz`, sha256 `c2a2e6d2…`, with `152` knockdowns, from the Jurkat run analysed on 2026-12-09 (`#334`). The three measured sets (`7fffcb3c…`) were cut to the same `152` knockdowns.
- **Code:** `sim/orgacell_bridges_run.py --run-tcell-pred` (commit `f5aa57c`, self-test `9/9` on the VM), run from a frozen copy on the T4 VM's CPUs from 17:41 to 20:52 UTC.

| Set | z | p | lead | copies at or above |
|---|---:|---:|---:|---:|
| measured Jurkat | +12.05 | 0.005 | 0.00619 | 0/199 |
| measured HepG2 | +8.37 | 0.005 | 0.00426 | 0/199 |
| measured K562 | +6.27 | 0.005 | 0.00381 | 0/199 |
| **predicted Jurkat (CellGemma)** | **-2.24** | **0.975** | **-0.00119** | **194/199** |

- **Reading (fixed before the run): "no signal shown".** Share of the measured Jurkat lead: `-19 %`. Per cell, predicted minus measured is `-0.0043`, 95 % interval `[-0.0075, -0.0012]`, from `80` cells (the predicted set wins in `33` of them).
- The measured values are identical to loop 8 (`z +12.05`, `+8.37`, `+6.27`). The `152` predicted knockdowns therefore appear to cover the measured list, or the cut changed nothing. I did not check this separately.

## 2. Loop 8 part B, liver bridge (run 2026-12-08, not reported until now)

- **Rule:** `protocol/ORGACELL-BRIDGES-PREREG.md`, part B. It is reported, not a gate. CellGemma's predicted HepG2 set (`152` knockdowns, extra sha256 `07196566…`) was read on the `6` liver cancer sections that pass the quality rule (GEO GSE238264), on the same pairs as part A.
- **Results:**
  - measured HepG2: `z +8.90`, `p 0.005`;
  - predicted HepG2: `z +0.52`, `p 0.25` (`49` of `199` copies at or above it);
  - share of the ceiling: `4.4 %`;
  - per cell, predicted minus measured: `-0.0088`, 95 % interval `[-0.0152, -0.0024]`, from `60` cells.
- **Why it is late:** the run finished on the VM at 2026-12-08 18:24 UTC, but the result was never copied into the repository. It is added here unchanged (`orgacell_bridges_liver_b_20261208_result.json`, `_log.txt`).

## What it means, and what it does not

- In both tissues, the measured knockdown signatures of a cell line beat the relabelled copies, and CellGemma's predictions for the same knockdowns do not. On the K562 line, CellGemma's predicted signatures also carried nothing in thymus (loop 8). The predicted signatures do not carry the tissue signal that the measured ones carry.
- This does not contradict the Jurkat analysis of `#334`, which measured something else: agreement with the measured knockdown profiles in Jurkat cells, a small gain (`+0.021` in Pearson r) over the mean shift.
- The tissue test asks more: that the prediction carries the knockdown-specific gene programmes into a tissue. It does not.
- Limits:
  - Jurkat is a leukaemia line, and thymus holds developing T cells;
  - there is one thymus dataset, with 2 donors and 8 sections;
  - the model probably saw these screens in training, which would favour it, and it still shows nothing.
