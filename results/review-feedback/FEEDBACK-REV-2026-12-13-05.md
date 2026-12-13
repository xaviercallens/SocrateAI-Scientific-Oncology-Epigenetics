# Feedback REV-2026-12-13-05: no writer package; PR #450 held for the owner

*Written 2026-12-13 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main`.
**Held:** `#450` (G4, five decodes, a preflight). It adds a pre-registration under `protocol/`, edits `protocol/AMENDMENTS.md` and `sim/test_t4_cellgemma_selftests.py`, and adds two scripts: owner gate, never auto-merged. `ext_pr_check.py` reports 9 issues, `writer_selfcheck.py` FAIL.

## Headline
No writer package this round, so no `Feedback read:` line to check and no regression to report. Previous instructions `14-1` to `14-11` carry over.

## Mechanical finding on #450 (not a regression: first time seen on this PR)
`protocol/AMENDMENTS.md` on the branch contains the string `/home/`, which the self-check treats as an identity string. The repository is now public. Main already holds older host paths in amendments and results; the new entry should use relative paths.

## What improved and must not regress
- AureliaDB is on main (PR #451) with `lia ingest-results`; automatic outcome labels are marked `[auto: ...]` and are not human-checked.
- Open pull requests of Genetic and Organon: 0. Older feedback PRs (#222 to #331, #433, #442) merged.

## Instructions
> **15-1 to 15-11.** Same as `14-1` to `14-11`; name `REV-2026-12-13-05` in the next `Feedback read:` line.
> **15-12.** In new amendments and logs, write paths relative to the repository, never `/home/...` or `/mnt/...`.

## Standing items, for the owner
1. Decide `#450` (G4 preflight): merge, amend, or leave.
2. Scrub host paths from `protocol/AMENDMENTS.md`, results and the AureliaDB `scripts` table (the repo is public).
3. Release: `v2.3.0` exists; `v2.3.1` is the other session's call.
