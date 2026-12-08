# Pre-registration: CellGemma as a prior, blended with the leave-one-out observed mean, on fresh K562 knockdowns

Written 2026-12-08 by a language model (Claude), before any model call of this run. Not human-checked.
**Draft until the owner confirms the run window and the memory floor in words** (see "Before the run").

## Owner's words this rests on
- Direction: « Use as a prior in a new test » (answer to the question on how to use the CellGemma result, 2026-12-07).
- Choice of weight and size, 2026-12-08: « w=0,1 ; 150 knockdowns » (answer to the pre-registration question).
- Public release of the planning result (script, JSON, SHA256SUMS) in the data lake: « Je te donne mon accord pour le
  data lake » (2026-12-07). Nothing of this run is public until the owner says so.

## Question
Does adding a small weight of CellGemma's predicted knockdown signature to the leave-one-out observed mean raise the
Pearson correlation with the observed K562 signature, compared with the leave-one-out mean alone?
Planning result (not a test; 40 knockdowns of the confirmatory bank, used up by planning): gain at w = 0.1 of +0.0073
in r, SD 0.0155 (`results/cellgemma_blend_gain_20261207.json`).

## Design (fixed now)
- **Population:** Replogle 2022 K562 essential bulk targets that are in the knowledge graph, excluding KLF1, TAL1,
  GATA1, OR1A1, **the 150 knockdowns of `obs_60cedad` and the 180 knockdowns of the confirmatory bank
  (`confirm_k562_v1`)**. Ordered by `hash_order(pool, "blend-prior-v1")`; the first **150** are taken. If fewer than 150
  remain, the run stops there and reports the number; no rule is relaxed.
- **Predictions:** the same CellGemma settings as the confirmatory run (16-bit, temperature 0.7, 700 new tokens, first
  250 distinct genes, lease, cap 12,900 MiB, floor 1,000 MiB, a breach stops the run with no resume). **One control cell
  (cell 0), decodes 0, 1 and 2**, knockdown-major: 450 rows (the design of `sim/cellgemma_blend_gain.py` and of the
  replication that passed). Model signature of a knockdown = the 3-decode mean predicted change. Code:
  `sim/t4_cellgemma_blend.py` (self-test, `--plan`, `--run`, `--analyse`); seed base 20261211.
- **Not evaluable** under 100 complete knockdowns (no verdict is read).
- **Reference mean:** `loo` = mean observed delta of the **180 knockdowns of the confirmatory bank**, fixed before the
  run. (It cannot contain a fresh knockdown, so no leave-one-out is needed.)
- **Blend:** `blend = 0.1 * model + 0.9 * loo`. **w = 0.1 is fixed now; no other weight is part of the verdict.**
  Other weights may be reported as descriptive, not corrected.
- **Per-knockdown statistic:** `d_g = r(blend, observed_g) - r(loo, observed_g)`, Pearson r over the scored genes.
- **Verdict (one):** **PASS** if the mean of `d_g` over the 150 knockdowns is at least **+0.0035** and the lower end of
  its 95% bootstrap interval (10,000 draws over knockdowns, seed 0) is above 0. Otherwise FAIL. Threshold = about half
  the planning gain, so a planning overestimate does not pass by itself.
- **Secondary, not corrected:** share of knockdowns with `d_g > 0`; the gain at the other weights of the planning grid;
  the same statistic with r(model, observed) alone minus r(loo).
- **Null reference:** a matched null is run on the same knockdowns: the model signature of a randomly chosen *other*
  knockdown of the 450-row set replaces `model` (B = 200 random pairings, seed 0). Reported as the share of the gain a
  prediction that carries no information about the knockdown already gives. Not part of the verdict.

## Plan check (2026-12-08, CPU only, no model output, no observed value read)
`python3 -I -B sim/t4_cellgemma_blend.py --plan` on the T4 VM: 450 rows, 150 knockdowns, first HNRNPK, EIF3D, last UROD;
the population has at least 150 fresh targets, so no rule has to be relaxed. Self-test: 13/13 pass (arithmetic of the
blend, the matched null and the verdict; the model path is not exercised, as for the other run scripts it reuses the
code of `sim/t4_cellgemma_confirm.py` and `sim/t4_cellgemma_hepg2.py`).

## Power (from `sim/cellgemma_blend_preflight.py`, log `results/cellgemma_blend_preflight_20261207_log.txt`)
At n = 150 and SD 0.0155: power 0.81 for a true gain of +0.0036; false pass rate 0.026 under no gain (two-sided
interval above 0, simulated and noncentral-t agree); minimum detectable gain at 80% power +0.0036. A true gain of
+0.0073 (the planning value) has power above 0.99. If the true gain is below +0.0036 the test is not powered for it.

## Limits said in advance
- CellGemma's K562 knockdown predictions were probably in its training data. "Fresh" means not used by us, not unseen by
  the model. A pass means the model helps as a prior on knockdowns it may have seen; it says nothing about generalisation
  to new perturbations or other cell types.
- The planning weight was read from the same data family (40 knockdowns); w = 0.1 is the lowest weight of the grid and
  was chosen by the owner as the cautious one.
- Pearson r over a signature measures pattern, not size of effect or direction of regulation.
- One cell line, one screen.

## Before the run (all required)
0. **GPU order (owner, 2026-12-08: « Termine même GPU : Jurkat (#254) et après orgacell »):** HepG2 run, then the Jurkat
   nights of `#254` (night 1 from the end of HepG2, night 2 on 2026-12-09 21:00 to 2026-12-10 03:50 UTC), then the OrgaCell
   analyses that wait for them (loop 4 call with the frozen code, loop 7 part B, liver bridge part B). **This blend test
   goes after all of them**, never beside them; it needs its own words on the window and the floor at that time.
1. The HepG2 run has ended (`launcher finished` in its `run.log`); the GPU is free and the lease is free.
2. The owner confirms in words the run window and the memory floor (1,000 MiB) for this run; quoted in the facts file.
3. Preflight, this file and the amendment are committed **alone**, before any prediction.
4. Run once. Expected about 13 to 17 GPU hours (not measured under load; first rows are timed under the real load before
   the stop time is fixed, LL-11). Per-row checkpoints, `@reboot` resume and the 20-minute off-VM backup as for HepG2.
5. If the knockdowns were seen in any way before this file was committed, the run is void and said so.
