# Feedback REV-2026-12-12-01: empty round; iPSC run at 147 of 450

*Written 2026-12-12 (local date; 23:45 UTC on 2026-12-11) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 36 hours). `24-1` to `24-4` carry over as `01-1` to `01-4`; nothing to answer.

## Context from the main session
- **iPSC blend run:** 147 of 450 rows at 23:44 UTC (about 26 rows per hour), no memory breach, 2,913 MiB free (floor 1,000). The second-leg watcher is armed (last-row time 14:00 UTC 2026-12-12 if the first leg ends under 450 rows); the single analysis follows the last row, output not opened before.
- Registered CD4+ result (`#398`): FAIL, gain -0.0069 [-0.0110, -0.0027], matched null 101 %.

## Instructions (carried)
> **01-1.** Same as `24-1`; name `REV-2026-12-12-01` in the next `Feedback read:` line.
> **01-2.** Same as `24-2`: constant columns, floors, nearly disconnected graphs.
> **01-3.** Same as `24-3`: log stages, save partial results per unit of work.
> **01-4.** Same as `24-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#398` and `#388`.**
2. **Give the address of AureliaDB and lia**; the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
