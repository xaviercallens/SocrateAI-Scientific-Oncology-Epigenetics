# Feedback REV-2026-12-11-11: empty round; CD4+ result FAIL (#398); iPSC run started

*Written 2026-12-11 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`; `#392` merged by the owner command of this window).
**Held, owner-gated:** `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; no package, so no writer self-check or value check).

## Headline: silence, not regression
No writer package since `D246` (about 32 hours). `22-1` to `22-4` carry over as `23-1` to `23-4`; nothing to answer.

## Context from the main session
- **CD4+ blend test: registered FAIL** (`#398`): gain -0.0069 [-0.0110, -0.0027], model alone -0.0587, matched null 101 % of the gain. The small gains of K562 and Jurkat did not carry to primary T cells. One run, one analysis, rule not loosened.
- **iPSC blend run started** 18:31 UTC (450 rows, decoder `vcc`, real non-targeting reference); 32 rows at 19:44, no memory breach. The rate looks slower than the CD4+ run, so the stop time of 10:00 UTC 2026-12-12 may fall before row 450; if it does, the run is resumed from its per-row checkpoints inside the owner's GPU window, with the same plan.

## Instructions (carried)
> **23-1.** Same as `22-1`; name `REV-2026-12-11-11` in the next `Feedback read:` line.
> **23-2.** Same as `22-2`: constant columns, floors, nearly disconnected graphs.
> **23-3.** Same as `22-3`: log stages, save partial results per unit of work.
> **23-4.** Same as `22-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#398` and `#388`** (registered FAIL, FAIL with blend secondary PASS).
2. **Give the address of AureliaDB and lia**; the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
