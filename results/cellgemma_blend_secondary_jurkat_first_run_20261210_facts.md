# Blend prior replicated on a second cell line (Jurkat, first run): PASS, +0.0086 in Pearson r, knockdown-specific

*Written 2026-12-10 by a language model (Claude). Not human-checked. MODEL PREDICTION; the Jurkat screen (Nadig 2025) was probably in CellGemma's training data. Research only.*

- **Rule:** `protocol/AMENDMENTS.md`, "Blend prior: pre-specified secondary on the two Jurkat runs". It was pushed at 12:49 UTC, before this computation (commit `7a4ad88`), and is the same rule as the K562 test (`w = 0.1`, goal `+0.0035`, CI above 0).
- **Data:** the 456 rows of the first Jurkat run (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`), unchanged. These outputs had already been read for other contrasts, so this is a replication on another cell line with outputs already seen.
- **Code:** `sim/t4_cellgemma_blend_secondary.py` (sha256 `1b9ec46b…`) wraps the frozen `t4_cellgemma_jurkat.py` (sha256 `86087cc1…`). It ran on CPU, on a copy of the run folder, 2026-12-10. The registered contrasts recompute identically to 8 decimals; differences are about `1e-9`, from floating point.

## Result: PASS
| contrast (per knockdown, Pearson r, n = 152) | mean | 95 % CI |
|---|---|---|
| **blend (0.9 × leave-one-out + 0.1 × model) minus leave-one-out** | **+0.0086** | **[+0.0056, +0.0118]** |
| same blend with another knockdown's prediction, minus leave-one-out | −0.0011 | [−0.0028, +0.0008] |
| blend minus wrong-knockdown blend (the specific part) | +0.0097 | [+0.0075, +0.0120] |
| model alone minus leave-one-out (registered contrast, for reference) | +0.0049 | [−0.0064, +0.0172] |

Mean r: leave-one-out `0.2441`; blend `0.2527`; wrong-knockdown blend `0.2430`.

## Reading
- **The same small gain appears on a second cell line:** K562 `+0.0067`, Jurkat `+0.0086`.
- **The gain is specific to the knockdown.** Blending in another knockdown's prediction gives nothing (`−0.0011`). So CellGemma adds knockdown-specific information on top of the generic response.
- **Alone, the model is too noisy to beat the observed mean;** the blend keeps its signal and shrinks its noise.
- **Limits:**
  - Both screens were probably in training, so this may be recall rather than generalisation.
  - The outputs had been seen before.
  - The clean test is the context run's secondary, whose outputs are not yet read.
