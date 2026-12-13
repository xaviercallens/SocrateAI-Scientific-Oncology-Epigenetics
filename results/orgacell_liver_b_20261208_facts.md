# Loop 7 part B and liver bridge part B: CellGemma's predicted HepG2 signatures carry signal in healthy liver, not in liver cancer

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Predicted set: `hepg2_cellgemma_signatures.npz` (sha256 `07196566…`), 152 knockdowns, mean of 3 decodes. The
  HepG2 run FAILED its accuracy test (`results/hepg2_cellgemma_20261208_facts.md`): the source is **not validated**.
- Run once each, 2026-12-08: loop 7 part B 19:44 to 20:25 UTC; liver bridge part B 20:25 to 21:05 UTC. Engine
  unchanged (`sim/orgacell_tissue_match.py`, sha256 `be259d8c…`); 199 gene-relabelled copies, p ≥ 0.005.

## Loop 7 part B: fresh healthy liver, one donor (60 cells), registered questions at 0.05
Rules: `protocol/ORGACELL-LIVER-PREREG.md`. Result `orgacell_liver_b_20261208_result.json` (sha256 `6377dc02…`).

| set | baseline | z | p | lead over copies |
|---|---|---|---|---|
| **predicted HepG2 (B1)** | plain | **+6.6** | **0.005** | 0.0054 |
| **predicted HepG2 (B2, opened by B1)** | Hallmark modules | **+9.4** | **0.005** | 0.0050 |
| measured HepG2, same knockdowns | plain | +11.3 | 0.005 | 0.0119 |
| measured HepG2, same knockdowns | Hallmark modules | +9.7 | 0.005 | 0.0090 |

- **B1 passes, B2 passes. Reading by the rule: "CellGemma's predicted HepG2 signatures carry gene-specific
  information in healthy liver, beyond the Hallmark modules."**
- Share of the measured lead: 45 % (plain), 56 % (with modules).
- Per-cell real gain, predicted minus measured: plain −0.0004 [−0.0050, +0.0038]; with modules +0.0057
  [+0.0026, +0.0090]. The second number compares raw gains, not leads over copies: with the modules in the
  baseline the measured set's raw gain is below zero (−0.0014) while its copies fall further; it does not say the
  predicted set is better.

## Liver bridge part B: liver cancer of six other patients (60 cells), reported, not a gate
Rules: `protocol/ORGACELL-BRIDGES-PREREG.md`. Result `orgacell_bridges_b_20261208_result.json` (sha256 `3300c003…`).
Same sections and pairs as loop 8 (HCC2R left out by the quality rule).

| set | z | p | copies at or above | lead |
|---|---|---|---|---|
| measured HepG2 | +8.9 | 0.005 | 0 | 0.0089 |
| **predicted HepG2** | **+0.5** | **0.250** | 49 of 199 | 0.0004 |

- Share of the measured HepG2 lead: **4 %**. Per cell, predicted minus measured: −0.0088 [−0.0152, −0.0024].
- The measured sets read exactly as in loop 8 (all 152 knockdowns were decoded, so nothing was cut).

## Where CellGemma's predicted HepG2 set stands, across tissues
| tissue | predicted HepG2 | for comparison, predicted K562 |
|---|---|---|
| fresh healthy liver | p 0.005, 45 % of the ceiling | 56 % of the ceiling |
| liver cancer, other patients | p 0.25, 4 % | 34 % |
| liver metastasis (loop 4) | p 0.96, below the copies | p 0.105 |
| marrow, spleen (loop 4) | p 0.29, 0.05, 0.255 | nothing |

## What this says
- In healthy liver the predicted liver-line set carries real signal, about half of what the measured set carries,
  and it survives the Hallmark modules. This is the first registered pass of a CellGemma-predicted set in a tissue
  of its own type.
- In liver cancer and liver metastasis it carries nothing. In these tumour sections the predicted K562 set did
  better than the predicted HepG2 set.
- The HepG2 accuracy test failed. The signal in healthy liver may come from the average shift that every predicted
  knockdown shares, rather than from knockdown-specific predictions. These tests do not separate the two.
- One donor for healthy liver; gains are small (about half a point of R²).
