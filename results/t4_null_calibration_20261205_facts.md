# CellGemma section-1 null calibration, 16-bit, 2026-12-04/05 (a DRAFT run)

**Owner decision, 2026-12-05: these rows are a draft for writing the rules. They are not the
calibration.** The measurement will be a fresh run with new draws.

Written by a language model (Claude) in an unattended overnight session; not human-checked. Grade E0.
Every model output is a **MODEL PREDICTION**, not an observation. **No row is graded.** Code at commit
`993b01b`; run record in section 8 of `protocol/GATES-T4-CELLGEMMA-V2-PROPOSAL.md`.

## Status: incomplete, 19 of 20 rows

| | |
|---|---|
| runner's own verdict | `INCOMPLETE 19/20`, criterion `NOT_EVALUATED` |
| missing | the DMSO row (`tahoe` decoder), in flight at the second stop |
| present | all 19 `k562` rows: 12 olfactory receptors, 4 scrambled sentences, 3 repeats |

## Two stops, both caused by this run colliding with scheduled jobs of another project

**Correction, 2026-12-05.** An earlier version of this file said the first stop had no other
process on the GPU and was probably due to this session's own memory settings. **That was wrong.**

1. **02:03:03 UTC**, 13 rows saved. Another project's scheduled **02:00** job loaded onto the GPU
   while this run held 11.71 GiB. That job **failed with CUDA out of memory** at 02:02:00, naming
   this run's process (330565). The watchdog's 975 MiB is its first sample under the floor; the run
   stopped when the row in flight ended. Resumed once, on the wrong diagnosis.
2. **05:01:46 UTC**, 19 rows saved, 3 MiB free. The same project's scheduled **05:00** job: its first
   step failed with CUDA out of memory, and its pipeline ended in partial failure.

**Both failures were caused by this run.** That project takes a shared lease on the data disk
(`gpu_lease/gpu_lease.py`) and its jobs are in the user's crontab. This session read neither before
launching. The second window's VRAM log shows this run alone leaving 2,815 to 2,973 MiB free.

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

The prior `p` is dominated by negative residuals on highly expressed genes (`PTMA`, `H2AZ1`,
`RAN`, `HMGB1`, ...). Repeats of the same prompt gave between 337 and 3,092 genes.

## Files

- `t4_null_calibration_20261205_runner_output.json`: the runner's own, incomplete.
- `t4_null_calibration_20261205_19rows.json`: the declared departure.
- `t4_null_calibration_20261205_run.tar.gz`: manifest, every raw text and residual, session and
  breach records, prior `p`, run log and the VRAM log of the second window.
