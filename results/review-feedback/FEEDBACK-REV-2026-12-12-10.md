# Feedback REV-2026-12-12-10: empty round; the owner integrated ten pull requests; three runs in progress

*Written 2026-12-12 (17:45 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `e42ee6a`, `D1` to `D246`).
**Merged since the last round on the owner's orders (not by the loop):** `#416`, `#417` (protocols and scripts); `#388`, `#398`, `#407`, `#409`, `#414` (results); `#413` (T4 status); `#324` (OncoGraph); `#415` (feedback, cumulative: this file therefore starts from `main`); `#293`, `#294` (the two writer verifiers; their self-tests were re-run on `main` and pass). `check_ledger` and layers `validate`: ACCEPTED after the merges.
**Held:** `#419` and `#418` (`[Owner Review]`, main session's work), `#254` (102 gate issues, old base).

## Headline: silence, not regression
No writer package since `D246` (about 54 hours). `09-1` to `09-5` carry over as `10-1` to `10-5`; nothing to answer.

## What improved and must not regress
- The writers' two verifiers are now on `main` (`sim/ext_live_source_verifier.py`, `sim/verify_source_cohort_psv_json_lean.py`): use them from `sim/`, do not embed copies in a package again (instructions 05-1 and 07-3 are closed).
- OncoGraph is on `main` (`ontology/`): a new package that claims a replication adds its cohort, population and `REPLICATES` link there, and reports the `leak-check` output.

## Context from the main session
- A correction in `#414` (kept on `main`): the random-panel null (P2c) was inside the D234 replication run; TCGA is not distinguishable from matched random panels on the connectivity drop (p 0.18).
- Running, each read once at its end: the matched-random-panel null of the P1 difference (CPU, SYSUCC done, TCGA 60 of 200 panels at 17:44 UTC); the iPSC three-context blend run (GPU, 109 of 240 rows); the latent probe waits for the GPU.
- `#419`: the results of both tracks entered in the graph; `leak-check` 0 errors, 4 notes (E26 is an internal hold-out; the D234 replication counts as independent, overlap `none_known`).

## Instructions (carried)
> **10-1.** Same as `09-1`; name `REV-2026-12-12-10` in the next `Feedback read:` line.
> **10-2.** Same as `09-2`: constant columns, floors, nearly disconnected graphs.
> **10-3.** Same as `09-3`: log stages, save partial results per unit of work.
> **10-4.** Same as `09-4`: match features by id; check the id spelling of two sources before streaming a large file.
> **10-5.** Same as `09-5`, narrowed: the P1-difference null is being run by the main session; do not duplicate it. A third cancer type for P1 (not colorectal) is the open package; write the rule first.
> **10-6 (new).** Before writing "not run" or "not computed" about a quantity, search the result file for it (the main session made this mistake on P2c and corrected it).

## Standing items, for the owner
1. Review `#418` (integration document; the memo to Dr Maurin in it is a draft, not sent) and `#419`.
2. Decide what to do with `#254`. Thirty-two older feedback pull requests are still open; their content is on `main` through `#415` (closing them was denied to the loop).
3. GPU window ends about 2026-12-13 06:40 UTC.
