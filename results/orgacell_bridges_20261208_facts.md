# Specialised bridges on fresh sections of other donors (loop 8): both tested bridges pass, both read "generic"; in thymus the matched line leads

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Rules: `protocol/ORGACELL-BRIDGES-PREREG.md` (`b77bb17`), committed alone before any score.
- Preflight statement: `protocol/AMENDMENTS.md`, 2026-12-08, 07:33 UTC (no new simulation; the loop 6 preflight
  covers the form).
- Code: `sim/orgacell_bridges_run.py` (sha256 `e4c7623d…`), `sim/orgacell_bridges.py` (sha256 `338c4df6…`), engine
  `sim/orgacell_tissue_match.py` (sha256 `be259d8c…`). Setting: the starting one, frozen after autoresearch round 1.
- Run once, 2026-12-08, 07:34 to 10:14 UTC, 6 processes at low priority (slowed by a test suite run beside it).
- Result `orgacell_bridges_20261208_result.json`, log `orgacell_bridges_20261208_log.txt`. Per-cell gains on the
  data disk, `orgacell_bridge_runs/loop8_b77bb17/` (sha256 `7c8ab896…` thymus, `6756cbb9…` liver cancer).
- Statistic: mean gain in R² over cells, against 199 gene-relabelled copies; p = (1 + copies at or above) / 200.
  Threshold for the two primary lines: 0.025.

## T-cell bridge: healthy thymus (GSE207205), 8 sections, 8 pairs, 80 cells
| signature set | z | p | copies at or above | real gain | lead over copies |
|---|---|---|---|---|---|
| **Jurkat measured (the bridge's line, primary)** | **+12.0** | **0.005** | 0 of 199 | +0.0091 | +0.0062 |
| HepG2 measured | +8.4 | 0.005 | 0 | +0.0075 | +0.0043 |
| K562 measured | +6.3 | 0.005 | 0 | +0.0066 | +0.0038 |
| K562 predicted by CellGemma (secondary) | −1.5 | 0.925 | 184 | +0.0044 | −0.0010 |

- Primary line: **passes** (p = 0.005 ≤ 0.025).
- Jurkat minus K562, per cell: +0.0025, interval [+0.0010, +0.0041], 55 of 80 cells: above 0.
- Jurkat minus HepG2, per cell: +0.0016, interval [−0.0004, +0.0036], 45 of 80 cells: not above 0.
- **Reading by the rule fixed before: "generic"** (both contrasts were needed). For the first time in this
  programme the matched line is the first of the three and clearly ahead of one of the others.
- CellGemma's K562 signatures carry nothing here. Median R² of the baseline: 0.50.

## Liver bridge: liver cancer of other patients (GSE238264), 6 sections, 6 pairs, 60 cells
One section left out by the quality rule (HCC2R, 318 genes per spot).

| signature set | z | p | copies at or above | real gain | lead over copies |
|---|---|---|---|---|---|
| **HepG2 measured (the bridge's line, primary)** | **+8.9** | **0.005** | 0 of 199 | +0.0114 | +0.0090 |
| K562 measured | +8.1 | 0.005 | 0 | +0.0103 | +0.0080 |
| Jurkat measured | +6.8 | 0.005 | 0 | +0.0098 | +0.0073 |
| K562 predicted by CellGemma (secondary) | +3.5 | 0.005 | 0 | +0.0054 | +0.0027 |

- Primary line: **passes** (p = 0.005 ≤ 0.025).
- HepG2 minus K562: +0.0011, interval [−0.0039, +0.0057]; HepG2 minus Jurkat: +0.0016, interval [−0.0018, +0.0048].
- **Reading by the rule fixed before: "generic".**
- CellGemma's K562 signatures reach **34 % of the measured K562 lead** (secondary line, not corrected).
- Median R² of the baseline: 0.03. Between tumours of different patients the neighbouring genes predict little;
  the signatures add about one point of R² on top.

## Blood bridge
Not tested: no fresh marrow or blood section of sufficient quality. A gap, not a result.

## What this says, and what it does not
- **The ceiling of both bridges exists on donors never read**: measured knockdown signatures carry gene
  programmes that vary across thymus and across liver tumours, beyond what gene relabelling gives. Six of six
  measured lines pass.
- **Neither bridge is tissue-matched by the rule.** In liver cancer the three lines are level. In thymus the
  T-cell line leads; its advantage over HepG2 is not established.
- **CellGemma's share of the ceiling, K562 signatures, over the loops:** fresh healthy liver 56 %; liver cancer of
  other patients 34 %; liver metastasis (exploratory) 27 %; spleen about a third; thymus and marrow none. The
  predicted signatures work in liver-like tissue and not in lymphoid tissue so far.
- The gains are small in absolute terms (0.7 to 1.1 points of R²).

## What follows, by the pre-registration
- Generic, both: each bridge is kept as a ceiling for its tissue, and it is said each time that any measured line
  does about as well. Predicted signatures are judged by their share of the ceiling.
- Part B of the liver bridge (CellGemma's predicted HepG2 signatures on these same sections, same pairs, as a
  share of the measured HepG2 lead) is run when the GPU run has ended; it was described in the pre-registration.
- The thymus result is not a "tissue-matched" reading, so it does not by itself trigger the Jurkat CellGemma run;
  that run stays the owner's choice.

## Limits
- Thymus: two slides of four sections; sections of a slide are not independent, and the number of donors was not
  checked. Jurkat is a leukaemia line; thymus holds developing T cells.
- Liver cancer after treatment; responders may hold little tumour. Six patients.
- One relabelling scheme (gene labels permuted); 199 copies, so p cannot go under 0.005.
- No new preflight was run for this loop; the earlier one had 5 worlds per kind.
- A pass does not say that any knockdown happens in the tissue, nor anything clinical.

## Multiplicity (added after review, REV-2026-12-08-08)
- Two primary lines per bridge test, so the threshold is 0.05 / 2 = 0.025 (Bonferroni, as registered). Everything else
  (shares of the measured lead, comparisons between lines, the three-line reading) is a secondary line and not corrected.
- The null is the label permutation of the engine (199 copies, p floor 0.005); the verdict "generic" is a reading rule,
  not a test.

