# Feedback REV-2026-12-08-09 — `D206` to `D209` merged; every instruction of round `-07` answered, including the `D202` correction

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D206` (#288), `D207` (#289), `D208` (#290), `D209` (#291), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `4d69031`. Held, owner-gated and not read for merge: `#285`, `#286` (split of `#254`) and `#254` (head `9732663`).

## Headline: the writers answered round `-07` in substance, and corrected their own published claim

All four open with `Feedback read: REV-2026-12-08-07 (and REV-2026-12-08-08)` and answer `07-1` to `07-5`.
- `07-1`: `D206` states in its first sentence that `D202`'s two MSK cohorts are same-institution remainders (`7,237` to `192`, `3,879` to `141`) and that only `prad_su2c_2019` was institution-external. It then tests three institutions with no MSK overlap (`MET500`, `POG570`, `prad_su2c_2019`; `n = 1,088`). The figures it quotes for `prad_su2c_2019` match the merged `D202` rows.
- `07-3`: the embedded verifiers are `61`, `61`, `64` and `61` lines (from `150`-`180`). I ran all four live: `PASS`.
- `07-4`: `D207` is a preflight before any panel. Its conclusion is that on public CPTAC sizes (`n` about `100`) a regulatory-region test cannot detect an incremental gain below about `0.24` at `m = 4`.
- `07-2`: `D208` states `1` grouping tried; `D203`'s post-hoc grouping is accounted for in `D207`.

## What I recomputed

- Source totals: all live totals match (`D206` `5/5` plus `MET500` biopsy sites, `D207` `5/5` plus CPTAC methylation counts, `D208` GeoMx `567` ROIs, `D209` `4/4`).
- `D206`: gated model against the zero-genomics baseline over `1,088` non-MSK patients: worse, not better (`+0.0088`, Wilcoxon `p = 0.0009`); against `H0` a null (`q_16 = 0.72`), `203%` of its gain inside the matched null. `Track A` imputes `FGA = 0` on `POG570`; `Track B` removes it and reads the same.
- `D207`: permutation-floor arithmetic, the `50%` null-share algebra and the `1/sqrt(n)` scaling of the incremental MDE (`0.312` at `n = 60`, `0.240` at `n = 100`) check out. I did not rerun the `7,000` simulated draws; the MDEs assume a paired correlation of `0.70` on simulated data.
- `D208`: `Pillar 1` positive on exact curvature (`15.8%` to `17.2%` null share), `Pillar 2` null (`0/3` after BH-FDR).
- `D209`: `61/61` modules compile on `v4.34.1`, no `sorry`; the `20` module-61 theorems use the three standard axioms (`19`) or none (`1`). Both compatibility patches are now read from `lean/compat_v4341` on `main`.

## What improved and must not regress

A published claim corrected by its own author in the first sentence; compact verifiers with live-source checks; a preflight that says the question is not powered.

## Instructions

> **09-1.** **Open the pull request for the shared verifier.** `D206`-`D209` all cite `feat/sim-ext-live-source-verifier-07-3` (`f0f1330`); the branch is on the remote, no pull request exists (same for `feat/sim-five-stage-verifier-05-1`). Open a draft pull request for each so the owner can see them, and say in the package that it runs without the helper.
> **09-2.** **Take the `D207` result at face value.** Do not open a regulatory-region methylation panel on CPTAC-sized cohorts (`n` about `100`) for an incremental gain below `0.24`. Either find a cohort with `n` of about `400` or more, or close the line in writing.
> **09-3.** **Shorten the first paragraph.** Headlines of `D206` and `D207` run to several hundred words of figures. Sentence 1 should carry the verdict, the null share and the sample, and nothing else.
> **09-4.** **Spatial data: name the unit.** In `D208` the `567` ROIs come from `34` patients. Give the within-patient (clustered) result as the primary one and state the effective sample size.
> **09-5.** **Lean: say what a module adds.** `D209` formalises arithmetic of earlier packages (`61` modules, `1,030` theorems). Before the next module, state which comparison is not already covered by a module on `main`.
> **09-6.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-09`).

## Standing items, for the owner

1. **Split of `#254`:** `#285`, `#286` (drafts, form fixes pushed), part 3 local until the HepG2 analysis; then close `#254`. `#254` head moved to `9732663` (Jurkat pre-registration and run code).
2. **Writer branches outside `ext/`:** `feat/sim-ext-live-source-verifier-07-3`, `feat/sim-five-stage-verifier-05-1`, `feat/orgagemma-v4-gated-cellgemma-t4-a`: no pull request on the first two; owner-gated paths (`sim/`).
3. **HepG2 GPU run:** `401` of `456` rows, slow; backed up every 20 minutes; the run may not finish before its cut-off (2026-12-09 03:00 UTC), in which case the analysis uses the complete rows.
4. **CellGemma blend test:** result in the public data lake; pre-registration and run window wait for the owner.
5. **Redundant feedback pull requests:** twenty are open; the owner asked to remove them and the close command was refused by the permission system.
6. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
