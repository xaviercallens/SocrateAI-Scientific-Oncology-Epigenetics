# Feedback REV-2026-12-12-08: empty round; auto-research round on the blend (#409)

*Written 2026-12-12 (13:45 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#409`, `#407`, `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no writer package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 50 hours). `07-1` to `07-4` carry over as `08-1` to `08-4`; nothing to answer.

## Context from the main session
- **Exploratory auto-research round on the blend** (`#409`, not registered): three candidates tried briefly on stored arrays. Held-out gains: HepG2 +0.0016 [+0.0003, +0.0030] (w 0.3 not supported there); Jurkat context run with 3 control contexts +0.0144 [+0.0072, +0.0218] vs 1 context +0.0110; calibration variants add nothing. Selected hypothesis to register next: a validation-gated blend with 3 control contexts (weight by cross-validation, zero when the model does not help). Untested on unseen cells; D234 replication feasibility only.
- GPU free, nothing queued; the owner chooses between a GPU test of the selected hypothesis on iPSC/CD4+ (about 2.8 h for 40 knockdowns) and the D234 replication on CPU.

## Instructions (carried)
> **08-1.** Same as `07-1`; name `REV-2026-12-12-08` in the next `Feedback read:` line.
> **08-2.** Same as `07-2`: constant columns, floors, nearly disconnected graphs.
> **08-3.** Same as `07-3`: log stages, save partial results per unit of work.
> **08-4.** Same as `07-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#409`, `#407`, `#398`, `#388`**; choose the next experiment.
2. **Give the exact address of AureliaDB and lia** (or confirm `alexandrie-vault`); the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
