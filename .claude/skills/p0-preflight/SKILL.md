---
name: p0-preflight
description: Run a rule-P0 power preflight before any pre-registration in this repository. Use when a new test (E-number) is proposed, when a power or type I error question comes up, or when a likelihood-ratio threshold needs calibrating by simulation.
---

# P0 preflight: power and threshold before registration

The rule is `protocol/POWER-PREFLIGHT.md`. Lessons behind this skill are in `LL.md`.

## Steps

1. **Write the script in `sim/` from the first line.** Name it `sim/<test>_preflight.py`, with `--selftest`. Never
   work from a scratch folder: a preflight written outside the repository was lost with its session (E47).
2. **Read only what P0 allows.** Sizes, exposures, covariates, arms, follow-up. Never the outcome column, not even
   as a count by group. Say in the script header what is read.
3. **Take the effect size from outside the data**: a published estimate or an earlier registered fit. Cite it.
4. **Simulate the null as well as the alternative.** Do not assume a chi-square threshold when parameters trade
   off against each other or sit near a bound (g, r and rho in model M do). Calibrate the threshold on null worlds:
   T = max(empirical 95th percentile, mean null ratio x 3.84).
5. **Make the fits cheap before launching many worlds.** Time one likelihood call and one fit first. Prefer, in
   this order: analytic gradients of the closed form; a profile over the tested parameter with the others
   warm-started; BFGS from the true values. Report the cost per world in the log.
6. **Guard against fits that stop short.** Restart the restricted fit from the free optimum and the free fit from
   the restricted one; no ratio may be negative. A mean null ratio far from 1 is first a sign of a failed
   optimiser (E47: 1.9 with the lost script, about 0.9 once restarted).
7. **Fix the decision rule before the run** in `protocol/AMENDMENTS.md` (worlds, seed, threshold rule, power bar
   0.80, command), and commit script and amendment before launching.
8. **Commit the script, the self-test output and the log whatever the outcome**, including when the test is not
   registered. Record the decision in `docs/PROPOSITIONS-MODELES.md`.

## If the test is then registered

The pre-registration must state the calibrated threshold, the optimiser settings (methods, tolerances, maximum
evaluations, starting points) and the restart rule, so that a fit stopping short cannot move the verdict.

## Running

`TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/<script>.py ...`
Eight cores: use 7 worker processes with `OMP_NUM_THREADS=1`. Save a memory note when a run lasts over an hour.


Long preflights (over 30 minutes): checkpoint each world with `sim/checkpoint.py` and launch with `sim/run_resilient.sh` (LL-7).

Time one null and one alternative world **under the load of the real run** before fixing the number of worlds, and write the expected wall time in the amendment (LL-11: a solo timing was 3 times too optimistic).

**Replication of an earlier result:**
- Resample the earlier run's per-unit gains (the alternative) and the same gains centred at 0 (the null) up to the
  planned size, and apply the frozen decision rule.
- Report power at the observed effect and at half of it. Example: `sim/cellgemma_replicate_preflight.py`.
- Choose the metric by preflight before the outcome source is downloaded (LL-20).

Measure one world's peak memory (under a `ulimit -v` cap) and multiply by the number of worker processes before launching; store indices or seeds instead of copies of large arrays (LL-22).
