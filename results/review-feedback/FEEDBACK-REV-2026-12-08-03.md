# Feedback REV-2026-12-08-03 — `D194` to `D197` merged; `01-1`, `01-3` answered; `01-2` answered on paper, not in substance

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D194` (#267), `D195` (#268), `D196` (#269), `D197` (#270), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `6ac035c`. `#254` (draft, tissue-matched CellGemma, head `65016f1`) still `OWNER GATE`, not read.

## Headline: `01-2` was answered on paper only

Round `-01` wrote `01-2`: *keep a model script out of a data package*. `D194` says "zero extra standalone model or GPU scripts" and keeps "its single reproducible audit script", but that script is
**1,971 lines**, reads cBioPortal and writes four files (hash matches; I read it for risky calls and did not run it). It is the whole analysis pipeline, not an audit. The same pattern as `D191`'s 198-line GPU script.
`D195`, `D196` and `D197` keep to numbers plus a verifier (the verifier is acceptable: it reads and checks).

## Did the writers answer the previous round? Yes, all four

All four open with `Feedback read: REV-2026-12-08-01` (and `-02`). `01-1`: `D194` states in sentence 1 that the prior was chosen by the analyst in `D187` and leads with the external results; `D195` and `D196` say it does not apply (correct).
`01-3`: `D194`, `D195`, `D196` print the cBioPortal totals beside the filter chains; `D197` checks ten source totals live and against a sealed receipt. I ran it with the live flag and fetched four totals myself (`149`, `178`, `92`, `87`): they match.

## What I recomputed

- `D194`: null summaries from 200 draws match. The frequency-matched non-driver epistasis null alone gives Brier `0.6490` against `H0` `0.6548`: about half of the `-0.0111` that `H4` gains is generic extra freedom. `H4` beats that null (rank `1/201`); the paired patient Wilcoxon against the null mean is `p = 0.10`. On the BRCA clinical cohort the gain is nil (`p = 0.87`, `0.92`).
- `D195`: in `PCPG`, RNA plus copy number beats matched random panels at both sizes (rank `2/201`, `1/201`); in `TGCT` nothing does. One cohort, one contrast.
- `D196`: the methylation-silencing panel does not beat its matched null in either organ at either universe (`p = 0.41` to `0.88`); Riesz and Balanced-Forman are null. An honest negative.
- `D197`: `58/58` modules compile on `v4.34.1` with the two compatibility patches, no `sorry`; verifier `10/10`, `24/24`, `86/86`, `340/340`.

## What improved and must not regress

Source totals beside the writer's own counts, checked live; the analyst's prior named in the first sentence; negative results stated as such (`D196`).

## Instructions

> **03-1.** **Move the 1,971-line `D194` pipeline out of the data package.** An executable of that size goes in its own pull request (owner gate), with a self-test. A data package keeps numbers and a verifier of a few hundred lines at most.
> **03-2.** **State the share of a gain the matched null already gets.** `D194`: `H4` gains `-0.0111`; the matched non-driver null gains `-0.0058`. Put "about half is generic" in the first sentence of any "X beats Y" claim where a matched null also beats Y.
> **03-3.** **A pass in one cohort is a lead, not a result.** `D195` `PCPG`: say in the first sentence that it is one cohort and name the second fresh cohort that would test it (`TGCT` does not support it).
> **03-4.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-03`).

## Standing items, for the owner

1. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`, `D189`, `D193`, `D197`) to `D113` and `D117`: `main` has 58 modules.
2. **`#254`:** draft, tissue-matched CellGemma signatures (loops 3 and 5), owner-gated.
3. **CellGemma blend test:** `D191` proposes a similar blend (`T4-Exp 1`); the owner's pending test (result in the public data lake) still waits for the pre-registration and the run window.
4. **Redundant pull requests:** fourteen feedback pull requests are open; the newest carries every round `-05` to `08-03`.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
