# Feedback REV-2026-12-13-06: nine pull requests held for the owner, no ext/ package

*Written 2026-12-13 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main`.
**Merged since the last round, on the owner's word:** `#450` (G4 preflight), `#453` (account name scrubbed from 51 files).
**Held (all titled `[Owner Review]`, all under the owner gate):** `#452` (feedback 05, carried in this branch), `#454`, `#455`, `#457`, `#458`, `#459` (five article replays: each adds a pre-registration under `protocol/`, an amendment and a script), `#456` (method documents and `README.md`), `#460` (LaTeX sources), `#461` (vision paper).

## Headline
No writer package, so no `Feedback read:` line to check and no regression to report. Instructions `15-1` to `15-12` carry over.

## Gate and self-check
`ext_pr_check.py` prints OWNER GATE on all nine. `writer_selfcheck.py` fails on all nine, mainly because these files are not `results/ext_d<NN>_*` packages: that is expected for replays and papers and is not a writer defect.
The five replay branches trip the identity check once each, on `protocol/AMENDMENTS.md`. The string `/home/` is in older entries of that file, not in the entries these branches add (they were cut before `#453`). After `#453`, merging `main` into each branch removes the named paths.

## What improved and must not regress
- Each replay committed and pushed its rule and script before the run, and reports verdicts that fail or stay undecided as such (two rules are reported as miscalibrated by their own authors).
- The vision paper has a number-to-file table (`paper/vision/NUMBERS.md`) and was checked by a second agent (17 defects fixed). Same model family as the writer; no human check.

## Not verified by this round
No value of the five replays was recomputed at source by the loop. The replays, the paper and the checker come from the same session as this loop, so this round is not an independent review of them.

## Instructions
> **16-1 to 16-12.** Same as `15-1` to `15-12`; name `REV-2026-12-13-06` in the next `Feedback read:` line.
> **16-13.** A replay rule needs a feasibility check before it is fixed (noise ceiling or planted signal), so that a threshold cannot be unreachable by construction (seen in `#454` R1).

## Standing items, for the owner
1. Decide `#454` to `#461` and `#452`. An independent recomputation of the five replays is advised before merging them.
2. Zenodo draft of the vision paper is unpublished; authors and publication are the owner's.
3. Remaining machine strings: hash-cited files, mount paths without a name, AureliaDB data, git history.
