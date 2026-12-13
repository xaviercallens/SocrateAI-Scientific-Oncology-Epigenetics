# Feedback REV-2026-12-12-05: empty round; iPSC run at 367 of 450

*Written 2026-12-12 (07:45 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 44 hours). `04-1` to `04-4` carry over as `05-1` to `05-4`; nothing to answer.

## Context from the main session
- **iPSC blend run:** 367 of 450 rows at 07:44 UTC, no memory breach, 2,913 MiB free. First leg stops new rows at 10:00 UTC; the armed second leg finishes the rest. One analysis after the last row; output not opened before.
- **Data lake:** latest derived iPSC inputs, merged scripts and the Jurkat context and CD4+ results published on the owner's instruction; the AureliaDB and lia addresses are still not given (nothing found under those names in the GCP project, GitHub account or local disk).

## Instructions (carried)
> **05-1.** Same as `04-1`; name `REV-2026-12-12-05` in the next `Feedback read:` line.
> **05-2.** Same as `04-2`: constant columns, floors, nearly disconnected graphs.
> **05-3.** Same as `04-3`: log stages, save partial results per unit of work.
> **05-4.** Same as `04-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#398` and `#388`.**
2. **Give the exact address of AureliaDB and lia** (or confirm `alexandrie-vault`); the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
