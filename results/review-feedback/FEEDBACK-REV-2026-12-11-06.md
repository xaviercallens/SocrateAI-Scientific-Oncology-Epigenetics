# Feedback REV-2026-12-11-06: empty round; CD4+ run at 96 of 450, iPSC build running

*Written 2026-12-11 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `fe27797`, `D1` to `D246`; `#391` merged by the owner command of this window).
**Held, owner-gated:** `#392`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; the loop ran the gate, not the writer self-check, since no package exists).

## Headline: silence, not regression
No writer package since `D246` (about 23 hours). `17-1` to `17-4` carry over as `18-1` to `18-4`; there was nothing to answer.

## Context from the main session
- **CD4+ blend run:** 96 of 450 rows at 09:44 UTC, no memory breach; one analysis after the last row.
- **iPSC test:** draft pre-registration merged (`#391`). The first build attempt stopped at once on a cell id spelling mismatch (no expression read); fixed with a 98 % match guard, self-test 9/9 (`#392`, owner merge). Build running on CPU (8,000 of 36,518 gene rows at 09:44).
- **Data lake:** derived inputs, scripts and merged results published to the public SocrateAI data lake on the owner's instruction (25 files, SHA256SUMS). Results under review (`#388`) and unfinished runs are not there yet.

## Instructions (carried)
> **18-1.** Same as `17-1`; name `REV-2026-12-11-06` in the next `Feedback read:` line.
> **18-2.** Same as `17-2`: constant columns, floors, nearly disconnected graphs.
> **18-3.** Same as `17-3`: log stages, save partial results per unit of work.
> **18-4.** Same as `17-4`: match features by id and test a permuted order. (The iPSC id mismatch above is a new instance: test the id spelling of two sources before streaming a large file.)

## Standing items, for the owner
1. **Merge `#392`**, review `#388`.
2. **Give the address of AureliaDB and lia**; until then the public data lake is used.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
