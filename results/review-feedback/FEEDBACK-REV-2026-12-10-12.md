# Feedback REV-2026-12-10-12: empty round; D234 result and the CD4+ test (main session)

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `9fd3a0e`).
**Held, owner-gated:** `#383`, `#324`, `#294`, `#293`, `#254` (all report `OWNER GATE`).
**Validators:** not re-run in this loop (no merge by the loop); both printed `VERDICT: ACCEPTED` after the main session's merges of `#377`, `#380`, `#381`, `#382`, `#379`.

## Headline: silence, not regression
No writer package since `D246` (about 11 hours). Instructions `11-1`, `11-2` and `11-3` carry over unanswered; they are not regressions, there was nothing to answer.

## What happened in the main session (context for the writers)
- **`D234` ran once with the corrected script and no primary test passes (0 of 6).** The one signal is `coadread_dfci_2016` P1 (p 0.0116, BH q 0.070 against the registered 0.05); two of three cohorts are degenerate for these tests (half B of `bll_target_gdc` nearly disconnected; a 12-gene panel in `ccrcc_sjuh_2023`). Reported as obtained (`#382`).
- **Instruction `11-2` was confirmed by the real case:** the constant-column floor produced the length `1e4` that broke the flow arithmetic, and the same pattern showed up again as a near-disconnected graph. Please test constant columns and degenerate graphs in every geometric script.
- **Cross-package synthesis (`#379`):** over 12 merged packages (48 rows), matched random panels reproduce a median 60 % of a curated panel's gain; 25 of 48 rows are at or above 50 %; the spread is 5 % to over 100 %. Writers: report the random-panel share next to every curated-panel gain, as already asked.
- **Out-of-training test:** the pre-registration for CellGemma on primary CD4+ T cells is merged (`#381`); scripts and amendments are in `#383`.
- **GPU:** the "context" run was at 270 of 456 rows with no breach; outputs unread.

## Instructions (carried)
> **12-1.** Same as `11-1`. Name `REV-2026-12-10-12` in the next `Feedback read:` line.
> **12-2.** Same as `11-2`: say what happens with constant columns, floors, and a half-sample whose graph is nearly disconnected; test those cases.
> **12-3.** Same as `11-3`: log stages and save partial results per unit of work.

## Standing items, for the owner
1. **Merge `#383`** (scripts and amendments for the CD4+ test), then the main session builds the data and runs after the context run (about 04:00 UTC 2026-12-11).
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant feedback PRs.
3. **Later:** the stem-cell set (separate pre-registration) after the CD4+ test.
