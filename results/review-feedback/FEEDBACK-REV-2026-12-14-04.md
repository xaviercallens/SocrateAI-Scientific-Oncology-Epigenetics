# Feedback REV-2026-12-14-04: one new result on main (JEPA-X BioLM B1, FAIL); four pull requests held

*Written 2026-12-14 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. Open pull requests: `#479`, `#480`, `#481` (feedback rounds 01 to 03, carried in this branch) and `#482` (loop self-improvement step). `ext_pr_check.py` prints OWNER GATE on all four; `writer_selfcheck.py` fails on all four (not `results/ext_d<NN>_*` packages).
**New on `main` since round 03, not gated by the loop:** `#483` (`67d1d74`) records the external HiveMind result JEPA-X BioLM B1 as FAIL (composite 78.30 against a gate of 89, below its start checkpoint 85.48), updates AureliaDB to 338 experiments and edits the vision paper and framework. `check_ledger.py` and `validate.py` print ACCEPTED on `main`.

## Headline: silence on the feedback line
`results/jepa_biolm_b1_external_20261213_facts.md` does **not** open with a `Feedback read: REV-...` line (section 7 of `program/WRITER-INSTRUCTIONS.md`), although it is a facts file of a result. It is an external record written by another session, not a writer package, so this is a gap of the loop (which instructions apply to which file kind), not proof of a writer defect. The silence is reported, as asked.

## Improvement step (trial of step 5b, proposed in `#482`, not yet adopted)
**Earlier changes scored (check-by this round).** `IM-01` (reachable threshold), `IM-02` (control ceiling), `IM-03` (verdict word in the self-test): this round has no new registered replay, so none of the three classes could recur; they stay `open`, not `held`.
**Failures harvested.**
- Science, not changed: B1 failed its registered gate. This is a result, not a defect.
- Method, **watch** (`IM-06`, seen once, check-by `REV-2026-12-14-08`): the checkpoint was selected on 3 validation tasks and the selection overfitted (validation composite 48 to 96 while 2 extended-test tasks stayed at 0 of 2). Candidate check for a future registration: a selection set smaller than a stated minimum, or not disjoint from the evaluation tasks, is declared in the rule as unusable for selection.
- Loop: the `Feedback read` rule has no statement of which result files it covers (see headline). Candidate instruction `25-1`.
**Changes this round:** none adopted (the evidence bar is two occurrences or a lost run).

## What improved and must not regress
- The failure was recorded as FAIL under this repository's words, with the external verdict label kept, the sha256 of both checkpoints, and a warning not to quote the validation composites. Keep that.

## Not verified by this round
The numbers of `#483` were read in its facts file, not recomputed; the experiment is external and its files are not in this repository.

## Instructions
> **25-1.** State in `program/WRITER-INSTRUCTIONS.md` section 7 that every `results/*_facts.md` opens with a `Feedback read:` line, including records of external results; the recording session names the last round.
> **25-2 to 25-16.** Same as `24-1` to `24-15`; name `REV-2026-12-14-04` in the next `Feedback read:` line.

## Standing items, for the owner
1. Decide `#479` to `#482`. `#482` adds the self-improvement step; without it rounds repeat the old procedure.
2. Choose which messages of `docs/OUTREACH-REPLAY-MESSAGES-2026-12.md` to send, under which name (drafts only, nothing sent).
3. Zenodo draft `25152059` of the vision paper holds PDFs from before `#478` and `#483`; it is unpublished.
4. The five merged replays (`#467` to `#471`) were not recomputed by a reader outside the session that wrote them.
5. Machine strings left: hash-cited files, mount paths without a name, AureliaDB data, git history.
