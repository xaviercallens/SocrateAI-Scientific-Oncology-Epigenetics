# Feedback REV-2026-12-24-10: #521 was merged outside the loop, unchanged

*Written 2026-12-24 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. **Rejected:** nothing.
**Merged outside the loop:** `#521` (physician note, 18 pages), on 2026-12-24 at 17:36 UTC, at the same commit `9fc5196` that round `REV-2026-12-24-07` held. `main` is now `13de490`; `check_ledger.py` and `validate.py` print ACCEPTED.

**Held (gate line `OWNER GATE` on the three checked):** `#513` (Lean fix), `#482` (loop self-improvement), and the feedback chain `#479` to `#488`, `#514` to `#524`, all carried in this branch.

## Headline
The note on `main` (`docs/revue-dr-maurin/synthese_dr_maurin_2026_12_23.tex` and PDF) carries the four points written down in `REV-2026-12-24-07`, none corrected:
1. clinical thresholds without source and sentences that instruct ("impose une renutrition", "déprescription (aspirine)", "maintenir le dépistage");
2. "prouvés mathématiquement en Lean" said of a model's equations next to a human risk curve;
3. HR 0,76 (LUAD, `LICENSE_4`) and HR 2,03 (IMC < 20) not found in the result files (quick search; a miss may be mine);
4. no line saying the text was drafted by a language model and not human-checked.
The merge was the owner's right. The points matter more now, because this is the text a physician will read. The feedback that named them was not on `main` when the merge happened.

The three findings of `REV-2026-12-23-01` also stand. Nothing was re-run this round.

## Instructions
> **10-1.** Items `07-1` to `07-4` now apply to the file on `main`: a correcting pull request is needed, not a new version beside it.
> **10-2.** Items `01-1` to `01-4` of `REV-2026-12-23-01` apply unchanged.

## Standing items, for the owner
1. Correct the note on `main` before it is printed or sent (four points above).
2. Merge the newest feedback pull request so that writers can read it on `main`; then `#513`, then `#482`.
3. Seventeenth feedback pull request since 2026-12-14; see `IM-05` in `#482`.
