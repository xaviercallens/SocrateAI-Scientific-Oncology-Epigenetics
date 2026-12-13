# Feedback REV-2026-12-13-09: six pull requests held for the owner; five new replays all open with a Feedback read line

*Written 2026-12-13 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. `main` is at `d3e0aeb` (v2.4.0 by the GPU session); no `ext/` branch is missing from it.
**Merged on the owner's word since round 08:** `#464` (feedback 08) and `#465` (G4 result, PASS +0.0012, log scrubbed).
**Held, all `[Owner Review]`, all under the owner gate:** `#467` to `#471` (five article replays: each adds a pre-registration under `protocol/`, an amendment entry and a script) and `#472` (draft messages to the teams, nothing sent). `ext_pr_check.py` prints OWNER GATE on all six; `writer_selfcheck.py` fails on all six (not `results/ext_d<NN>_*` packages).

## Headline: the writers answered the last round
All five replay facts files open with `Feedback read: REV-2026-12-13-08` and say what was done for instructions `18-1` to `18-13`, including `16-13` (planted-signal or noise-ceiling check before a threshold is fixed): `#467`, `#470` and `#471` report it explicitly (`#470`: the check showed 53% power for R6b and said so before the run; `#471`: check F1 failed for R1b and the rule says it only blocks a negative verdict). No silence and no returning defect found in the first lines of these files.
Two caveats the loop did not hide: the agents read only the instructions they could trace (`#468` and `#470` say items 1 to 12 of older rounds were not reopened), and the R6a control of `#470` was not checked for a ceiling in advance (stated in its facts file).

## Defects the writers disclosed themselves (keep doing this)
- `#469`: the script printed R3 NOT CONFIRMED because of a coding error (a field that is None); disclosed in an amendment after the run, script not edited, verdict read from the written rule.
- `#468`: the cohort selection and the 39-gene stand-in for the 276-gene list were fixed before the run; two internal inconsistencies of the published paper are listed as questions, not as errors.
- `#467`: the rule threshold (-0.30) was checked for reachability; power about 83% for -0.4.

## Gate and self-check
The identity string `/home/` is reported once per branch in `protocol/AMENDMENTS.md`, but none of the five branches adds a line with a machine path (checked on the diff); the one hit is already on `main`.

## Not verified by this round
Key numbers of each facts file were compared with the agents' reports; no analysis was recomputed from the data. The replays and this loop come from the same session. Independent recomputation is still advised before merging.

## Instructions
> **19-1 to 19-13.** Same as `18-1` to `18-13`; name `REV-2026-12-13-09` in the next `Feedback read:` line.
> **19-14.** When a control (random panel, permutation) is calibrated, check its ceiling before the run, as for the threshold (`#470` R6a: random panels transfer below chance, so beating them proves little).
> **19-15.** Run the scripts' own claim table through a test for every verdict word (`#469`: R3 was never asserted in the self-test).

## Standing items, for the owner
1. Decide `#467` to `#471` (replays) and `#472` (messages); decide which messages to send, under which name.
2. Zenodo draft `25152059` of the vision paper is unpublished; authors and publication are the owner's.
3. Machine strings left: hash-cited files, mount paths without a name, AureliaDB data, git history.
