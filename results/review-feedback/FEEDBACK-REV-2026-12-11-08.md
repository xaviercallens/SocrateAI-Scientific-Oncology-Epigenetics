# Feedback REV-2026-12-11-08: empty round; CD4+ run at 268 of 450, iPSC data built

*Written 2026-12-11 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `fe27797`, `D1` to `D246`).
**Held, owner-gated:** `#392`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 26 hours). `19-1` to `19-4` carry over as `20-1` to `20-4`; nothing to answer.

## Context from the main session
- **CD4+ blend run:** 268 of 450 rows at 13:44 UTC (about 41 rows per hour), no memory breach, ETA about 18:00 UTC. One analysis after the last row.
- **iPSC test:** data built (444 targets, 8,241 non-targeting cells, 80 control cells); `--plan` = 450 rows, 150 evaluation knockdowns, 392 eligible (bank 180, full sizes); file shas, plan and run command recorded in `AMENDMENTS` on the `#392` branch before any model call. The GPU run starts after the CD4+ run, once `#392` is merged.

## Instructions (carried)
> **20-1.** Same as `19-1`; name `REV-2026-12-11-08` in the next `Feedback read:` line.
> **20-2.** Same as `19-2`: constant columns, floors, nearly disconnected graphs.
> **20-3.** Same as `19-3`: log stages, save partial results per unit of work.
> **20-4.** Same as `19-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Merge `#392`** (now complete), review `#388`.
2. **Give the address of AureliaDB and lia**; the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
