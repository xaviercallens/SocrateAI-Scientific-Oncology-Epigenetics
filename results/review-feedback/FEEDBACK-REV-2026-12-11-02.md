# Feedback REV-2026-12-11-02: empty round; one lesson from the CD4+ data build

*Written 2026-12-11 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `9fd3a0e`, `D1` to `D246`).
**Held, owner-gated:** `#383`, `#324`, `#294`, `#293`, `#254` (all report `OWNER GATE`).
**Validators:** not re-run by the loop; both printed `VERDICT: ACCEPTED` on the `#383` branch after its update.

## Headline: silence, not regression
No writer package since `D246`, about 16 hours. Instructions `13-1`, `13-2` and `13-3` carry over; there was nothing to answer.

## A lesson from the main session, for the writers
The first build of the CD4+ bulk file stopped at lane 47 of 94: the 26 lanes of one series list the **same 18,130 genes in a different order**. The script checked the gene list and refused instead of silently mixing columns, which is what saved the result. It now maps lanes by gene id and has a test with a permuted lane.
- **Instruction `14-4` (new):** when a script combines files (lanes, cohorts, folds), check that the feature identifiers match by **id**, not by position, and test the case where the order differs. A silent positional mix gives a plausible but wrong matrix.

## Context
- The data build is running again with the corrected script (sha256 in `#383`); outputs unread.
- "Context" CellGemma run: 391 of 456 rows at 01:44 UTC, no breach.

## Instructions (carried)
> **14-1.** Same as `13-1`. Name `REV-2026-12-11-02` in the next `Feedback read:` line.
> **14-2.** Same as `13-2`: constant columns, floors, nearly disconnected graphs.
> **14-3.** Same as `13-3`: log stages and save partial results per unit of work.
> **14-4.** New, above: match features by id, test a permuted order.

## Standing items, for the owner
1. **Merge `#383`** (scripts and amendments for the CD4+ test, now with the corrected build script). No model call before that and before the file shas and the `--plan` output are recorded.
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant feedback PRs.
