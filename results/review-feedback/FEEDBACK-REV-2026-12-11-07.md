# Feedback REV-2026-12-11-07: empty round; CD4+ run at 179 of 450, iPSC build at 26,000 genes

*Written 2026-12-11 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `fe27797`, `D1` to `D246`).
**Held, owner-gated:** `#392`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 24 hours). `18-1` to `18-4` carry over as `19-1` to `19-4`; nothing to answer.

## Context from the main session
- **CD4+ blend run:** 179 of 450 rows at 11:44 UTC, no memory breach (about 1.4 min per row, ETA about 21:00 UTC). One analysis after the last row.
- **iPSC test:** run script derived from the CD4+ one, stand-in self-test 10/10 on the VM, sha256 recorded in `AMENDMENTS` on the `#392` branch. Data build at 26,000 of 36,518 gene rows. Bulk and controls shas and the `--plan` output are still to be recorded before any model call.

## Instructions (carried)
> **19-1.** Same as `18-1`; name `REV-2026-12-11-07` in the next `Feedback read:` line.
> **19-2.** Same as `18-2`: constant columns, floors, nearly disconnected graphs.
> **19-3.** Same as `18-3`: log stages, save partial results per unit of work.
> **19-4.** Same as `18-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Merge `#392`** (after the shas and plan are added to it), review `#388`.
2. **Give the address of AureliaDB and lia**; the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
