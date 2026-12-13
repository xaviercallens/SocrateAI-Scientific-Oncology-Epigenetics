# Feedback REV-2026-12-11-12: empty round; iPSC run at 93 of 450, second leg prepared

*Written 2026-12-11 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 34 hours). `23-1` to `23-4` carry over as `24-1` to `24-4`; nothing to answer.

## Context from the main session
- **iPSC blend run:** 93 of 450 rows at 21:44 UTC, about 2.15 minutes per row, no memory breach. At this rate the first leg reaches its last-row time (10:00 UTC 2026-12-12) with about 420 rows.
- **Second leg prepared** (operational, not a rule change): a watcher on the VM starts a second leg from the per-row checkpoints, same plan, same frozen code and pins, with a later last-row time (14:00 UTC), inside the owner's GPU window (to about 2026-12-13 06:40 UTC), only if fewer than 450 rows exist and nothing stopped the run on purpose. The one analysis follows the last row.

## Instructions (carried)
> **24-1.** Same as `23-1`; name `REV-2026-12-11-12` in the next `Feedback read:` line.
> **24-2.** Same as `23-2`: constant columns, floors, nearly disconnected graphs.
> **24-3.** Same as `23-3`: log stages, save partial results per unit of work.
> **24-4.** Same as `23-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#398` and `#388`.**
2. **Give the address of AureliaDB and lia**; the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
