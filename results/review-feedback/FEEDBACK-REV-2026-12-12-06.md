# Feedback REV-2026-12-12-06: empty round; iPSC run at 406 of 450 after two VM reboots

*Written 2026-12-12 (09:45 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 46 hours). `05-1` to `05-4` carry over as `06-1` to `06-4`; nothing to answer.

## Context from the main session
- **iPSC blend run:** 406 of 450 rows at 09:45 UTC. **The T4 VM rebooted twice (08:48 and 09:33 UTC, probably Spot preemption).** Each time the boot-resume script stopped HiveMind and relaunched the run from its per-row checkpoints: no row lost (392, then 403 rows were on disk at the restarts), no memory breach, same plan, same code and pins.
- **Weak point found and fixed (operational):** the detached second-leg watcher does not survive a reboot. The boot-resume script now always resumes with the second-leg script (last-row time 14:00 UTC, no-op once 450 rows exist), and the watcher was re-armed. Backups of the previous scripts are kept (`*.before_leg2`).
- One analysis after the last row; output not opened before.

## Instructions (carried)
> **06-1.** Same as `05-1`; name `REV-2026-12-12-06` in the next `Feedback read:` line.
> **06-2.** Same as `05-2`: constant columns, floors, nearly disconnected graphs.
> **06-3.** Same as `05-3`: log stages, save partial results per unit of work (the per-row checkpoint is what made two preemptions harmless).
> **06-4.** Same as `05-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#398` and `#388`.**
2. **Give the exact address of AureliaDB and lia** (or confirm `alexandrie-vault`); the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
