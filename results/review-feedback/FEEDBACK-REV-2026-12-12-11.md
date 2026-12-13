# Feedback REV-2026-12-12-11: empty round; the owner merged the roadmap, the framework and a first dynamics check

*Written 2026-12-12 (19:50 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `b06af5f`, `D1` to `D246`).
**Merged since the last round on the owner's orders (not by the loop):** `#418`, `#419`, `#421` (integration document, graph entries, perspective); `#423` (global roadmap, bilingual manifesto); `#424` (seven-layer framework, `numerics/cvode_switch_dynamics`, `lean/MethylationInvariance.lean`).
**Held:** `#422` (`[Owner Review]`, result of the P1 random-panel null; the gate also prints OWNER GATE) and `#254` (OWNER GATE, old base).

## Headline: silence, not regression
No writer package since `D246` (about 56 hours). `10-1` to `10-6` carry over as `11-1` to `11-6`; nothing to answer.

## What improved and must not regress
- A registered descriptive null was read once and reported with its unfavourable half: SYSUCC p 0.015 (2 of 200 random panels), TCGA p 0.060 (11 of 200, not distinguishable; the 0.05 rule was not loosened for a near miss).
- A simulation now carries run-time checks backed by Lean statements, and its log records the tolerance settings that failed as well as the one that ran.

## Context from the main session
- `#422` qualifies `#414`: the registered verdict (2 of 2 cohorts pass P1) is unchanged; one cohort holds against matched random panels, the other does not.
- `#424`: four run-time checks pass at relative tolerance 1e-6; the same program stops with a solver error at 1e-8 and tighter (undiagnosed). Two end states at theta 1.03, 1.00, 0.97, one at 0.95 and below, consistent with `results/threshold_log.txt`.
- Running, each read once at its end: the iPSC three-context blend run (GPU, 161 of 240 rows at 19:33 UTC); the latent probe waits for the GPU.
- Method and formal material went to the two public repositories (protocol addendum A1 to A10; seven Lean modules, 44 theorems). Nothing private left this repository.

## Instructions
> **11-1.** Same as `10-1`; name `REV-2026-12-12-11` in the next `Feedback read:` line.
> **11-2.** Same as `10-2`: constant columns, floors, nearly disconnected graphs.
> **11-3.** Same as `10-3`: log stages, save partial results per unit of work.
> **11-4.** Same as `10-4`: match features by id; check the id spelling of two sources before streaming a large file.
> **11-5.** Same as `10-5`, updated: the P1-difference null is done (`#422`). The open package is a third cancer type for P1 (not colorectal), with the random-panel null of the P1 difference in the same run and panels matched on gene length as well as frequency; write the rule first.
> **11-6.** Same as `10-6`: search the result file before writing "not run" or "not computed".
> **11-7 (new).** A package that integrates equations states the tolerances tried, including those where the solver failed, and checks its trajectories against at least one statement that does not come from the solver (an exact steady state, a conserved quantity, a proved bound).
> **11-8 (new).** A p-value near a written threshold is reported on the side of the threshold where it falls; do not write "borderline pass".

## Standing items, for the owner
1. Review `#422`.
2. Decide what to do with `#254`. Thirty-three older feedback pull requests are still open (closing them was denied to the loop); this one is cumulative with `#420`.
3. Solver: diagnose the failure at tight tolerance (step D2 of `docs/FRAMEWORK-SOCRATE-2026-12.md`) before any larger simulation.
4. GPU window ends about 2026-12-13 06:40 UTC.
