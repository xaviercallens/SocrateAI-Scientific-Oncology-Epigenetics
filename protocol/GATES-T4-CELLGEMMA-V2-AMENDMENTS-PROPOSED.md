# Amendments to the CellGemma v2 gates — proposed, not adopted

Written 2026-12-04 by a language model (Claude), from a same-night audit that a second model agent
tried to refute. Not human-checked. **Nothing here is in force.** The gates of
`GATES-T4-CELLGEMMA-V2-PROPOSAL.md` are unchanged. No graded v2 row exists. When this was written the
section-1 calibration was running and only its first row's token and gene counts had been seen.

Tags: **code** = read or run from the code; **sim** = vector simulation under an assumed row
generator, which says how a rule behaves, not how CellGemma behaves.

## What is wrong now

| # | defect | basis |
|---|---|---|
| 1 | `baselines.verdict()` never applies the R1-signs gate, and a missing R4 still returns INFORMATIVE | code |
| 2 | `parse_genes` does not remove repeated genes, so `n_named_in_vocab` counts repeats; no rule says which count the 10 % cap uses | code |
| 3 | R4 as coded projects out the prior (the text asks for none), credits silence, and ignores the cap on its two arms | code |
| 4 | The 0.95 quantile at n = 19 or 20 has a false-positive rate near 0.09 to 0.095; the maximum of 19 gives about 0.05 | exact |
| 5 | The statistic `T` responds to gene count and amplitude: 600 irrelevant genes pass; a pure reversal of prior genes passes about as often as no effect | sim |
| 6 | The abandonment criterion fires with probability 0.77 to 0.94 when a model rightly ignores meaningless inputs | sim |
| 7 | `OR1A1`'s one existing row (4-bit, unverified) names all four required genes **up**, so a `KLF1` row silent on them would pass R4's sign test | data |
| 8 | Only `KA2-01`, `01b` and `02` are testable today (`03` has no `tahoe` null ensemble, `04` no `parse` baseline), so "3 of 5" means 3 of 3 | code |
| 9 | Text errors: `ALAS2` "down" **is** satisfiable (mean-shift baseline 0.1606); the listed baselines of the four genes are control values (real baselines `HBG2` 3.078, `HBG1` 1.831, `GYPB` 1.116, `HEMGN` 0.278); "no observed data on this host" is out of date | data |

## Decisions for the owner

Informed by observed K562 values seen the same night (see
`results/cellgemma_observed_and_orgagemma_20261204_facts.md`): D7. Any change adopted after the
calibration outputs are read is **post hoc** for D2 and D3 and must say so.

| | decision | recommendation | tested? |
|---|---|---|---|
| D1 | calibration precision and VRAM floor | keep 16-bit; if rejected, the run is void | probe only |
| D2 | abandonment criterion | replace by: repeat correlation against correlation between different **real** perturbations, at least 3 repeats of at least 4 inputs, permutation test | not simulated |
| D3 | null design | draw reference rows by a committed rule from non-erythroid, non-pan-essential knockdowns; keep olfactory receptors as a false-alarm panel | not simulated beyond exchangeability |
| D4 | `verdict()` | require R1-signs and R4; missing means NOT_TESTABLE; apply the cap to both R4 arms | code reading; no judgement needed beyond adoption |
| D5 | row length | score the same first K ranked genes (K ≤ 1,800, fixed beforehand) in null and test rows; the cap counts **distinct** genes | not tested |
| D6 | statistic for known answers | `D` = sum of required sign × residual; pass if above all 19 reference rows and above 0 | sim: false pass 0.025, power about 0.89, falling to 0.67 on short rows and 0.52 with 30 % sign noise; its false-pass rate rises to 0.08 to 0.37 if reference rows are not exchangeable with the tested ones |
| D7 | known answers | count the pass rule over testable rows; mark `GYPB` not testable under `KLF1` or `TAL1` (its required change is inside the non-targeting range); caveat or replace `TAL1`; add a control with the `KLF1` sentence stripped of its `HBG1` and `GYPB` edges | observed data, point estimates |
| D8 | blinding | new known answers are chosen by someone who has not seen the observed values | — |
| D9 | OrgaGemma | recover the lattice code before freezing any benchmark | — |

If D6 is adopted, R1-signs is either dropped or re-nulled on reference rows (at least 3 of 4).
