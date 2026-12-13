# G4: five decodes beat three, by a small margin (PASS); the decodes are very similar to each other

*Written 2026-12-13 by a language model (Claude). Not human-checked. Research only, no clinical claim.
MODEL PREDICTION: the Nadig 2025 Jurkat screen was very probably in CellGemma's training data.*

- Rules: `protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`, committed alone (`a3ceaab`).
  - Preflight rule (09:32 UTC) and result (09:33 UTC) are in `protocol/AMENDMENTS.md`.
  - The window was moved to the daytime on the owner's word (10:23 UTC).
  - The import order was fixed after a first launch stopped at model load, before any decode (10:27 UTC).
- Code: `sim/t4_cellgemma_jurkat_g4.py` (`e1b731b`, sha256 `3cc5e861…`), run from a frozen copy. It imports the frozen Jurkat code (`86087cc1…`).
- Run: 2026-12-13, 10:29 to 14:30 UTC, 120 new rows (decodes 3 and 4 of 60 knockdowns), about 112 s per row.
  - Lowest free GPU memory 2,973 MiB; floor 1,000 MiB; no breach.
  - The owner's margin word was « oui marge G4 ».
- Single analysis on CPU, 2026-12-13 after 14:30 UTC. Result `cellgemma_g4_five_decodes_20261213_result.json`, log `cellgemma_g4_five_decodes_20261213_log.txt`.
- The first 60 knockdowns in file order. Decodes 0–2 come from the registered Jurkat run and had been seen before.

## Primary test
| comparison (Pearson r per knockdown) | mean difference | 95 % interval | share of knockdowns above |
|---|---|---|---|
| **5 decodes minus 3 decodes** | **+0.0012** | **[+0.0001, +0.0022]** | 70 % |

**PASS**: the interval is above 0. The expected size was +0.0016, from the K562 fit; the observed +0.0012 is close to it.

## Reported, in the registered order
1. **5 decodes minus the leave-one-out measured mean: +0.016 [−0.006, +0.040].** It is higher on only 37 % of the knockdowns. The measured mean is **not beaten**: the interval includes 0. This is as expected. The mean is positive on these 60 knockdowns, whereas it was −0.006 in K562.
2. **Each minus the model's mean shift.** 5 decodes: +0.026 [+0.011, +0.044]. 3 decodes: +0.025 [+0.010, +0.042].
3. **5 decodes minus the wrong-knockdown assignment: +0.053 [+0.036, +0.072].**
4. **Spread between decodes.**
   - The 5 predicted changes of a knockdown correlate with each other at **r = 0.91** on average.
   - The single-decode r varies by only 0.009 (SD) within a knockdown.
5. **Gain over the mean shift by number of decodes.**

   | decodes | 1 | 2 | 3 | 4 | 5 |
   |---|---|---|---|---|---|
   | gain | +0.016 | +0.022 | +0.025 | +0.025 | +0.026 |

   - Fit a − b/k: a = +0.028, b = 0.012. That is the same b as in K562 (0.0119).
   - With infinitely many decodes the gain would be about **+0.028**.
   - 4 to 5 decodes adds +0.0003 [−0.0004, +0.0009].

## What this says
- Averaging decodes helps, as the 1/k law predicts, but the gain flattens by 3 to 5 decodes. Going beyond 5 decodes would add at most about +0.002.
- The decodes are very similar (r 0.91). Decoding noise hides only a small part of the signal. What limits CellGemma here is the model, not the sampling.
- 3 decodes, the design used so far, keep almost all of what averaging can give. Recommendation: keep 3 decodes.

## Limits
- One line (Jurkat), one control cell, 60 knockdowns.
- Decodes 0–2 and the Jurkat run's result had been seen.
- The comparison with the measured mean is descriptive, on 60 knockdowns only.
