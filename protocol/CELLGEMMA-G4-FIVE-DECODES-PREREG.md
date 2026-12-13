# Pre-registration: G4, five decodes instead of three on Jurkat knockdowns

Written 2026-12-13 by a language model (Claude), before any G4 decode. Not human-checked. Research only.
MODEL PREDICTION: the Nadig 2025 Jurkat screen was very probably in CellGemma's training data.
Owner, 2026-12-13: « oui GPU, G3 puis G4 ». G3 is not run; see `protocol/AMENDMENTS.md`, 2026-12-13, 09:32 UTC.

## Question
Does decoding noise hide part of CellGemma's signal? If each decode is a noisy draw, averaging five decodes
should predict the measured knockdown effect better than averaging three. The question is how much better, on
real decodes. The idea comes from `docs/EXPERIENCES-PROPOSEES-2026-12.md` (G4).

## What has already been seen (stated plainly)
- The three existing decodes (0, 1, 2) of these knockdowns come from the registered Jurkat run
  (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`). Their single analysis has been read: 3 decodes beat the mean
  shift by +0.0207 (`results/jurkat_cellgemma_20261209_facts.md`). That run's per-knockdown values have been seen.
- The knockdowns are therefore chosen by file order only, never by any value: the **first 60** of the 152
  symbols of `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`), the order of the Jurkat run.
- The two new decodes (3 and 4) do not exist yet.

## Inputs, all fixed before the run
- Model, decoder, prompt and control cell: exactly those of the Jurkat run, read from its frozen code
  (`cellgemma_runs/jurkat_1c60281/frozen`, `sim/t4_cellgemma_jurkat.py` sha256 `86087cc1…`): `jurkat`
  decoder, control micro-pseudobulk 0, 16-bit, cap 12,900 MiB, temperature 0.7, 700 new tokens, first 250
  distinct genes.
- New rows: decodes 3 and 4 of each of the 60 knockdowns, 120 rows. Seeds come from the same rule as decodes 0–2
  (`runner.row_seed(row id, repeat, base 20261212)`), so they differ from them.
- Decodes 0–2 are read from the Jurkat run's checkpoints with that run's own fingerprints, unchanged.
- Measured effects: Nadig 2025 Jurkat, `nadig_jurkat_pool.npz` (sha256 `3f748492…`), "anchored", as in the
  Jurkat run.

## Primary test (one)
- Per knockdown: Pearson r between the predicted and measured change, for the mean of 5 decodes and the mean of
  the first 3 decodes. The difference is (r with 5) minus (r with 3).
- Paired percentile bootstrap over knockdowns, 10,000 draws, seed 0 (`obs.boot_ci`).
- **PASS** if the 95 % interval of the mean difference is above 0. **FAIL** otherwise.
- **NOT_EVALUABLE** if fewer than 40 knockdowns have all five decodes.
- Preflight (`protocol/AMENDMENTS.md`, 2026-12-13, 09:32 and 09:33 UTC): n = 60 is registrable. Expected effect
  +0.0016 (K562 fit). Simulated null rejection 0.020, power 1.000 at that effect, 0.887 at half of it.
- Expected: PASS, because averaging more independent draws reduces noise. A FAIL would mean that decodes 3 and 4
  add no information, for example because they repeat decodes 0–2.

## Reported, not tested (in this order)
1. 5 decodes minus the leave-one-out measured mean, on the same knockdowns. Expected **not** to be beaten: the
   K562 fit gave about −0.006 even with 5 decodes.
2. 5 decodes and 3 decodes, each minus the model's mean shift.
3. 5 decodes minus the wrong-knockdown assignment.
4. Spread between decodes: the mean pairwise Pearson r between the 5 decodes' predicted changes per knockdown,
   and the per-knockdown standard deviation of the single-decode r.
5. The fitted gain(k) = a − b/k on k = 1 to 5 decodes, and its extrapolation to infinity.

## Labels and limits
- One line (Jurkat), one control cell, 60 knockdowns.
- This only tells whether averaging more decodes helps. It says nothing about any tissue or about clinical use.
- The three-decode arm was seen before.

## GPU and safety
- The 16-bit load leaves about 3,000 MiB free, below the 4,300 MiB rule of `AGENTS.md`. **The run starts only
  after the owner's word on this margin for G4** (file `OWNER_FLOOR_OK` in the run directory). Earlier words
  (HepG2, Jurkat) are not reused. The floor is 1,000 MiB.
- Night window: starts 2026-12-13 21:00 UTC. No row starts after 2026-12-14 03:50 UTC. At about 150 s per row,
  120 rows take about 5 hours (end near 02:10 UTC).
- Shared GPU lease taken. HiveMind stays stopped on the owner's word. Other processes are never stopped: the
  launcher refuses instead. `/opt/hivemind/t4/` is not touched.
- Per-row checkpoints with fingerprints, and resume after a Spot reboot. A memory breach is never resumed.
- One analysis, run by hand after the night. The facts file is written whatever the result.

## Order
1. This file is committed alone.
2. The code `sim/t4_cellgemma_jurkat_g4.py` and its self-test are committed.
3. A frozen copy is made, and a dry run checks every guard without loading the model.
4. One run, after the owner's margin word.
