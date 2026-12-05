# CellGemma section-1 null calibration, 16-bit, 2026-12-04/05

Written by a language model (Claude) in an unattended overnight session; not human-checked. Grade E0.
Every model output is a **MODEL PREDICTION**, not an observation. **No row is graded.** Code at commit
`993b01b`; run record in section 8 of `protocol/GATES-T4-CELLGEMMA-V2-PROPOSAL.md`.

## Status: incomplete, 19 of 20 rows

| | |
|---|---|
| runner's own verdict | `INCOMPLETE 19/20`, criterion `NOT_EVALUATED` |
| missing | the DMSO row (`tahoe` decoder), in flight at the second stop |
| present | all 19 `k562` rows: 12 olfactory receptors, 4 scrambled sentences, 3 repeats |

## Two stops, both on the 1,000 MiB floor

1. **02:03:03 UTC**, 13 rows saved, 975 MiB free. No other compute process was seen just after.
   Likely cause: the session's own settings (13,200 MiB cap plus CUDA context leave under 1,000 MiB
   once the allocator has grown). Resumed once, same code and seeds, with
   `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
2. **05:01:46 UTC**, 19 rows saved, 3 MiB free. **Another project's scheduled 05:00 retraining job
   started on the GPU while this run held 11,936 MiB.** Its first step failed with CUDA out of
   memory, naming this run's process, and its pipeline ended in partial failure. **That damage was
   caused by this run.** A shared GPU lease exists on the data disk (`gpu_lease/gpu_lease.py`);
   this session neither looked for it nor took it. Not resumed again.

## The criterion on the 19 `k562` rows: a departure, declared

The script's own resolution R10 requires all 20 rows. The missing DMSO row enters neither `p` nor
`rho_null` nor `rho_repeat`, so it cannot change them. The runner's unchanged analysis was therefore
also run on a copy with 19 rows. This choice was made after the stop; the owner may reject it.

| quantity | value |
|---|---|
| `rho_null` (median, 120 pairs of 16 inputs) | **0.078** (range -0.055 to 0.401) |
| `rho_repeat` (median, 6 pairs of 4 draws of `OR4C16`) | **0.273** (range 0.088 to 0.396) |
| threshold 0.9 × `rho_repeat` | 0.246 |
| section-1 criterion | **NOT_ABANDONED** |
| variants (named genes only; all 19 rows; receptors only; scrambled only) | all NOT_ABANDONED; `rho_null` 0.090, 0.104, 0.130, 0.032 |

`NOT_ABANDONED` means that re-running one input gives more similar outputs than changing the input.
**It does not show that the model reads biology, and licenses nothing.** `rho_repeat` rests on four
draws of a single input, and is itself low.

## What the null rows show about the section-2 and section-3 gates

| | |
|---|---|
| genes named, share of 18,238 | min 1.6 %, median 8.8 %, max 17.0 % |
| rows above the 10 % cap | **9 of 19** |
| rows that hit the 8,192-token limit | **7 of 19** |
| `T_j` 0.95 quantile (linear) | 15.14 (bootstrap 95 % interval 13.84 to 16.64) |
| correlation of `T_j` with number of genes named | **Pearson 0.983**, Spearman 0.946 |
| largest `T_j` among the 10 rows under the cap | 8.94 |

**On this ensemble `T` is close to a measure of list length.** The 0.95 quantile is set by long rows
that the cap would reject, and no null under the cap comes near it. Sections 2 and 3 together leave a
test row very little chance of passing, whatever it says. This agrees with the confound the same-night
audit found by simulation. It supports decisions D5 and D6 in
`protocol/GATES-T4-CELLGEMMA-V2-AMENDMENTS-PROPOSED.md`; any rule chosen from now on is chosen after
seeing these rows.

The prior `p` is dominated by negative residuals on proliferation-associated genes (`PTMA`, `H2AZ1`,
`RAN`, `HMGB1`, ...). Repeats of the same prompt gave between 337 and 3,092 genes.

## Files

- `t4_null_calibration_20261205_runner_output.json`: the runner's own, incomplete.
- `t4_null_calibration_20261205_19rows.json`: the declared departure.
- `t4_null_calibration_20261205_run.tar.gz`: manifest, every raw text and residual, session and
  breach records, prior `p`, run log and the VRAM log of the second window.
