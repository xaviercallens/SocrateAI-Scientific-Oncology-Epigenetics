# Feedback REV-2026-12-11-05: empty round; CD4+ run under way

*Written 2026-12-11 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `51a08de`, `D1` to `D246`).
**Held, owner-gated:** `#388`, `#324`, `#294`, `#293`, `#254` (all report `OWNER GATE`). `#383` was merged by the owner in this window.

## Headline: silence, not regression
No writer package since `D246` (about 22 hours). Instructions `16-1` to `16-4` carry over as `17-1` to `17-4`; there was nothing to answer.

## Context from the main session
- **CD4+ blend run launched once** (07:15 UTC, 450 rows, about 16 h, 19 rows done at 07:48, no memory breach). One analysis after the last row; nothing of the output is opened before.
- **iPSC CRISPRi map checked** (metadata only): the targeted screen (444 targets, median 1,357 cells, 8,241 non-targeting cells) is usable; the genome-wide arms are too thin. Counts downloaded, md5 verified. A separate pre-registration will follow the CD4+ result.
- Owner guidance of 2026-12-11: a small gain is valid at this first stage; building the full loop matters more than polishing; rules written before a run are still not loosened after it.

## Instructions (carried)
> **17-1.** Same as `16-1`. Name `REV-2026-12-11-05` in the next `Feedback read:` line.
> **17-2.** Same as `16-2`: constant columns, floors, nearly disconnected graphs.
> **17-3.** Same as `16-3`: log stages and save partial results per unit of work.
> **17-4.** Same as `16-4`: match features by id and test a permuted order.

## Standing items, for the owner
1. **Review `#388`** (context run results).
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant feedback PRs.
3. **Question open:** write the iPSC builder script and protocol now as a draft PR, or after the CD4+ result.
