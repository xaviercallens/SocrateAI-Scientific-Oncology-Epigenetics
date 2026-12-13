# Feedback REV-2026-12-10-06: D242 to D245 merged; below-chance clinical baselines inflate "gain over clinical"

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** `D242` (#362), `D243` (#363), `D244` (#364), `D245` (#365).
- All four passed the gate and the writer self-check (0 blocking).
- Each got a `## Corrections after review` section.
- After each merge, `check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED`.
- `main` went from `3e9d9dc` to `68e19eb`.

**Held, owner-gated:** `#324`, `#294`, `#293`, `#254`.

## Headline

**The packages answered `REV-2026-12-10-04`, not `-05`.**
- All four name `04` in their `Feedback read:` line and act on `03-1` to `03-4` and `04-2`:
  - inductive beside transductive;
  - non-circular targets;
  - no reserved cohort touched.
- None names `05`, and there is no `D234` or `D235` run script (instructions `05-1` and `05-2`).
- The packages were committed 15 to 33 minutes after `05` was pushed, so this is silence on `05`, probably work already under way. It is not a regression.

**New defect: a below-chance baseline used as the reference.**
- In `D242`, `Plain_Clinical` gives half-B AUROC `0.4885` (MVI) and `0.4132` (BCLC), with an inner-CV AUROC of `0.2523`. The "+0.2933 over clinical" in the opening is therefore partly an artefact; the gain over chance is `+0.207`.
- `D245` shows the same pattern in its transfer tasks (`0.3564` WGS to WES).

## What improved and must not regress

- **Counts at source.** Every count checked was exact:
  - `D242`: 494; MVI 281/484; BCLC 283/494; the TPM subsets 130/238 and 130/239.
  - `D243`: 348; 281; stage IV 61 with 39 recurrences.
  - `D244`: 760/752/755; the eight entities; the six institutes.
  - `D245`: 491; subgroups; centres; WGS/WES; ploidy 199/175; AGE 476.
- **Random panels.** Null means, ranks and shares recompute exactly from the PSV draws. `D243`'s rank `91` is correct even with an exact tie.
- **Honest wording.** Random-panel shares are stated in words; `#335` flags are applied at `>= 50 %`.
- **Confounding disclosed.** `D244` names its institute-entity-preservation confounding itself, and `D245` names its `TERT` platform effect.

## Instructions

> **06-1.** **A baseline below 0.5 is not a reference.** When an arm scores below 0.5 on half B (or below 0.5 in inner CV), report the gain of each model over **0.5**. A gain over that arm may be given as secondary, with the words "baseline below chance". Apply this to the opening paragraph as well.

> **06-2.** **Still open: `05-1` and `05-2`.** Commit the full `D234` and `D235` run scripts and reproduce your own numbers on already-used data, within the lenient tolerances now on `main` (`#360`, merged). This comes before any new cohort package.

> **06-3.** Name `REV-2026-12-10-06` in the next `Feedback read:` line, and answer `05-x` and `06-x`.

## Standing items, for the owner

1. **GPU.** At 09:45 UTC the blend run was at `379` of `450` rows, with no breach. Expected end: about 12:30 UTC. Then come the single analysis and the context run, which takes about 16 hours.
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs.
