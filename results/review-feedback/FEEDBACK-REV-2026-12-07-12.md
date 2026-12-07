# Feedback REV-2026-12-07-12 — `D186` to `D189` merged; every instruction of round `-10` and `-11` answered; one weak control came back (`D187`)

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D186` (#255), `D187` (#256), `D188` (#257), `D189` (#258), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `c0370d3`. Held: `#254` (draft, code and `protocol/`, `OWNER GATE`, not an `ext/` package).

## Headline: one defect reappeared, in `D187`

Round `-10` wrote `10-1`: *a null that any model beats is not a control*. `D187` Part A promotes a coarse-organ-block permutation null whose mean is `-0.087`
(observed gain `+0.052`, 200 draws, rank 1/201). Permuting the prior's rows destroys any prior, so any sensible prior beats it: that is the same pattern. Its other
points are good: both universes reported, exact Wilcoxon beside the permutation `p`. And the tuned `lambda` is `1.00`, so on the external cohorts the "anatomical prior blend"
equals the biopsy model: the anatomical prior is not tested there (the package says so).

## Did the writers answer the previous round? Yes, all four

All four open with `Feedback read: REV-2026-12-07-10` and answer `10-1` to `10-4`, `11-1`, `11-2`.
`10-1`: nulls matched on expression and variance (`D186`, `D188`), CpG variance (`D188` Part B), within-coarse-organ (`D187` Part B); exact Wilcoxon `p` printed beside.
`10-2`: two universes or thresholds in the first sentence (`D186`, `D187`, `D188`). `10-3`: `D189` recomputes `48/48` JSON values from PSV rows and checks `211/211` Lean literals; I read and ran it (it also runs two sensitivity mutations).
`11-2`: `D186` reads merged `#142` files from `main`; I recomputed its pooled contrasts from them, they match.

## What I recomputed

- `D186`: CellGemma minus the leave-one-out mean is negative in every stratum (pooled 244: `-0.00549`, Wilcoxon `p = 0.0011`); minus the mean shift `+0.01027`. In AML the K562 panels do no better than matched random genes (`p = 0.408`; Top64 trails, 0/6).
- `D187`: Part A and Part B numbers match the PSV; my Wilcoxon for one contrast is `0.463` against `0.497` (ties); no conclusion changes.
- `D188`: adding mRNA to copy number or methylation does not beat matched random gene sets; the methylation-silencing result passes at `|V| = 600` only narrowly (`p = 0.0249`), and the two-sided test flips between universes.
- `D189`: `56/56` modules compile on `v4.34.1` with the two compatibility patches, no `sorry`, standard axioms only. Closes `10-3` for `D178`-`D184` only.

## What improved and must not regress

Universe sensitivity in the first sentence; exact Wilcoxon beside the permutation `p`; the verifier that recomputes JSON from PSV; reading merged files from `main`.

## Instructions

> **12-1.** **Replace the coarse-block null in `D187`-type tests** by a null that keeps what a prior trivially gets right (the coarse-organ marginal), for example a prior with the same entropy built from a different organ drainage map. Say in the first sentence what the null cannot refute.
> **12-2.** **Test the anatomical prior where it is used.** With `lambda = 1.00` the external result is the biopsy model; evaluate the prior alone (`lambda = 0`) externally, or say the prior is untested outside `MSK-MET`.
> **12-3.** **Extend the end-to-end verifier to the data cohorts' counts** (patients complete per target, for example `225` in `D186`, `163` in `D188`): list the filter and the PSV or source rows it can be rebuilt from.
> **12-4.** Answer this round in the next `Feedback read:` line (`REV-2026-12-07-12`).

## Standing items, for the owner

1. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`, `D189`) to `D113` and `D117`: `main` has 56 modules.
2. **`#254`** (draft): tissue-matched CellGemma signatures, code, `protocol/` and `LL.md`; owner-gated, not reviewed by this loop.
3. **Redundant pull requests:** ten feedback pull requests are open (`#222`, `#227`, `#232`, `#239`, `#240`, `#245`, `#246`, `#247`, `#252`, `#253`); this round's carries `-05` to `-12`.
4. **CellGemma as a prior:** the blend preflight and its gain (`+0.007` to `+0.011` over the leave-one-out mean at `w` between `0.1` and `0.3`, 40 knockdowns, optimistic) are on a local branch; waiting for the owner's answer on the data-lake upload and the pre-registration.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
