# OrgaCell x CellGemma loop 2: the level correction works; still no evidence that CellGemma signatures transfer

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

- Rules: `protocol/ORGACELL-CELLGEMMA-BRIDGE-LOOP2-PREREG.md`, committed before any loop-2 computation.
- Code: `sim/orgacell_cellgemma_bridge_loop2.py` (`3390589`, self-test 7/7). Run once.
- Result: `orgacell_cellgemma_bridge_loop2_20261207_result.json`.
- Data, features and signature bank: the same as loop 1 (`8a839fd`). This is a second look at data the writer
  had already seen, not an independent test.

**Descriptive only.** 6 cells; the smallest possible sign-test p is 1/64.

## 1. The level correction does what it was meant to do
With the target z-scored per section, the spatial pattern of ALB is well predicted across sections.

| cell | spot only | spot + kNN | random median | observed Replogle | CellGemma | CellGemma rank / 21 |
|---|---|---|---|---|---|---|
| ALB A→B | +0.827 | +0.828 | +0.840 | +0.842 | +0.824 | 21 |
| ALB B→A | +0.919 | +0.904 | +0.914 | +0.892 | +0.913 | 16 |
| ERBB2 A→B | +0.105 | +0.007 | +0.196 | +0.184 | +0.078 | 21 |
| ERBB2 B→A | +0.214 | +0.241 | +0.223 | +0.180 | +0.277 | 1 |
| CD8A A→B | −0.059 | −0.089 | −0.090 | −0.043 | −0.081 | 4 |
| CD8A B→A | −0.005 | −0.003 | +0.002 | +0.004 | +0.004 | 1 |

All values are R² on the z-scored destination target. In loop 1 the same ALB cell had R² −0.60 (spot only),
because of the difference in level between sections.

## 2. Pre-registered readings
- **CellGemma: no evidence of transfer (the expected outcome).**
  - CellGemma ranks in the top 2 of 21 in only 2 of 6 cells.
  - Its ranks (21, 16, 21, 1, 4, 1) are spread from first to last, as chance would give.
  - CellGemma minus the random median: mean −0.012, median +0.001, 3 wins and 3 losses; worst cell ERBB2 A→B
    (−0.118).
- **Signature projections: no consistent help.** The random median beats spot + kNN in 4 of 6 cells, below the
  5 required.
  - Loop 1's ERBB2 gain from "any 180 projections" partly holds in one direction: ERBB2 A→B goes from +0.007 to
    +0.196 with the random median.
  - It does not hold in the other direction.

## 3. Other contrasts (R² on z-scored target)
| contrast | mean | median | wins / 6 | worst cell |
|---|---|---|---|---|
| CellGemma minus observed Replogle | −0.008 | −0.009 | 2 | ERBB2 A→B (−0.106) |
| observed Replogle minus random median | −0.004 | −0.005 | 3 | ERBB2 B→A (−0.043) |
| spot + kNN minus spot | −0.018 | −0.006 | 3 | ERBB2 A→B (−0.098) |

Not even the measured K562 knockdown effects (observed Replogle) beat random signatures. The limit is the
tissue (leukaemia signatures against liver-metastasis spots), not CellGemma's accuracy.

## Stored intermediate data
`orgacell_bridge_runs/loop2_3390589/loop2_intermediate.npz` (sha256 `cbc013a3…`, 144 arrays): predictions of
every arm in every cell.

## What this means for the next loop
- Keep the per-section z-scoring: it turns the cross-section task into a usable one (ALB R² about 0.83–0.92).
- Signatures from K562 do not help in liver tissue, whether predicted or measured. A useful bridge needs
  signatures from a matching tissue, or a target in a tissue that matches K562 (blood or bone marrow).
