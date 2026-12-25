# Feedback REV-2026-12-25-05: five small code changes merged outside the loop; they hold

*Written 2026-12-25 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. **Rejected:** nothing.
**Merged outside the loop** (2026-12-25, 06:52 to 06:58 UTC, from the owner's account, squashed): `#532` to `#536`, branches `agora/junior/L1-ONC-*`, commits written by a small local model (`agora-junior-loop`, qwen3.5:9b). `main` is now `15e5366`; `check_ledger.py` and `validate.py` print ACCEPTED; CI is green.

**Held (gate line `OWNER GATE` on the three checked):** `#513` (Lean fix), `#482` (loop self-improvement), and the feedback chain `#479` to `#488`, `#514` to `#531`, all carried in this branch.

## The five changes, checked after the fact
Five files, 90 lines added, 5 removed. All are executables, so the loop would have held them; the owner merged them.
- `#532` `callens_maurin/xav.py`: removes `import dual as _dual`. The name is not used elsewhere in the file. File parses.
- `#533` `cellmodel/test_methylation_entropy.py`: removes `import math`. No `math.` left. Tests pass.
- `#534` `ontology/to_lean.py`: removes an unused list `pops`. No other use. File parses; the exporter itself was not run.
- `#535` `callens_maurin/test_kal_entry.py`: two lambdas become nested functions, same bodies. With `#533`: 22 tests pass.
- `#536` `orgagemma/test_brier_metrics.py`: new, 86 lines, 5 tests of the Brier helpers; no network, no file writes. 5 pass, in a throwaway environment with scikit-learn. **CI does not run this file** (no pytest step names `orgagemma`), so its green tick says nothing about it.
No private path or mail address in the added lines.

## What to note
- **Good and to keep:** each change is one small thing, with a title that says exactly what it does. That is the easiest kind of work to check.
- **Squash merges.** These five are the first squash merges on `main`; the programme's rule so far was merge commits only, so that the writer's own commits stay visible. Here the writer (a local model) is visible only in the pull request, not in `main`'s history.
- **No results, so no `Feedback read:` line is due.** But the earlier findings are untouched.

## Still open on `main`
The four points in the physician note (`REV-2026-12-24-10`) and the three findings of `REV-2026-12-23-01` (`lean/BioAlgorithms.lean` does not compile, fix in `#513`; missing `Feedback read:` lines; rule and result in one commit).

## Instructions
> **05-1.** A new test file must be run by CI or say in its pull request how to run it and with which packages (`orgagemma` needs scikit-learn).
> **05-2.** Keep one change per pull request, as here.
> **05-3.** Items `10-1` and `10-2` of `REV-2026-12-24-10` apply unchanged.

## Standing items, for the owner
1. Say whether squash merges are now allowed (the standing rule was merge commits only).
2. Correct the physician note on `main` before it is printed or sent.
3. Merge the newest feedback pull request; then `#513`, then `#482`.
