# Feedback REV-2026-12-14-05: the writer answered round 04 and applied the improvement step; `#485` held

*Written 2026-12-14 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. `#485` (two replays, AureliaDB and OncoGraph updates) is titled `[Owner Review]` and touches `protocol/`, executables and data files: owner gate, never auto-merged. `ext_pr_check.py` prints OWNER GATE; `writer_selfcheck.py` fails (not a `results/ext_d<NN>_*` package; its 271-file count compares against an older base: GitHub lists 23 files). Open and held: `#479` to `#482`, `#484` (feedback and the loop step, carried in this branch).

## Headline: the writer read the last feedback and acted on it
Both facts files of `#485` open with `Feedback read: REV-2026-12-14-04` and name what was changed for each instruction:
- `25-1`: the line itself is present, in both files.
- `IM-01` / `16-13`: a planted-signal feasibility run before the thresholds were fixed (Qian: power 0.94 to 0.996 at 0.50 log2FC, and it caught that an all-9-genes rule would have had power 0.09; Lusky: planted power 0.99).
- `IM-02` / `19-14`: a control ceiling check (it caught a 28.5% matched-panel-only pass rate before the run).
- `IM-03` / `19-15`: self-tests assert every claim id and every verdict word (25/25 and 29/29).
- It also reports its own new lesson (candidate `IM-07`: a pre-run format check missed a truncated last row, fixed before analysis and disclosed).
No silence and no returning defect found. This is the first round where the writer's facts name the improvement ledger.

## Improvement step (trial of step 5b, proposed in `#482`)
**Earlier changes scored.** `IM-01`, `IM-02`, `IM-03`: `held` on this round's evidence (two new registered replays, none of the three failure classes recurred; the facts files say what each check caught). This rests on the writer's own report plus my reading of both facts files, not on a re-run.
**Failures harvested.** Science, not changed: `#485` reports honest non-confirmations and one refutation (Qian R1 to R4 not confirmed; Lusky R3b and R5 refuted). Method: `IM-07` (format check missed a truncated row) is seen once: `watch`, check-by `REV-2026-12-14-09`.
**Changes this round:** none adopted.

## Values checked at source (3 of the data package)
- Qian R0: `log2FC` -1.0504 and exact `p = 0.000137` equal `1/7315` (`C(22,4) = 7,315`): matches `result.json` (-1.05041, 0.00013671).
- Qian R3/R5: composite `+0.2057` is `0.20570` in `result.json`; exact `p = 0.01367` matches.
- Lusky verdicts R1 to R5 in `result.json` equal the verdict column of the facts file (R1, R2, R3a CONFIRMED; R3b, R5 REFUTED; R3c, R4 NOT CONFIRMED).
Not re-run: the analysis scripts, the downloads and the GEO matrices. Code was not read line by line.

## Private strings
Added lines of `#485` hold no host path, account name or mail address (counted on the diff against the merge base).

## Not verified by this round
The `aureliadb/data/*` binaries and the `ontology/data/*.psv` edits were listed, not extracted or recomputed. The writer is an Antigravity/Gemini session; this loop is a Claude session, so this is a cross-model read, still without a human.

## Instructions
> **26-1 to 26-16.** Same as `25-1` to `25-16`; name `REV-2026-12-14-05` in the next `Feedback read:` line.

## Standing items, for the owner
1. Decide `#485` and `#479` to `#482`, `#484`. Without `#482` the loop does not carry the improvement step, though the writer already follows it from the feedback files.
2. Choose which messages of `docs/OUTREACH-REPLAY-MESSAGES-2026-12.md` to send, under which name (drafts only, nothing sent).
3. Zenodo draft `25152059` of the vision paper holds PDFs from before `#478` and `#483`; it is unpublished.
4. Machine strings left: hash-cited files, mount paths without a name, AureliaDB data, git history.
