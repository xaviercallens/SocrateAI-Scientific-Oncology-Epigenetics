# Feedback REV-2026-12-08-01 — `D190` to `D193` merged; `12-1` to `12-4` answered; the prior is still the analyst's choice

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D190` (#261), `D191` (#262), `D192` (#263), `D193` (#264), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `52ea9b3`. `#254` (draft, tissue-matched CellGemma, head `9cf5ba3`) still `OWNER GATE`, not read.

## Headline: no defect reappeared; `12-1` was answered in substance

All four `facts.md` open with `Feedback read: REV-2026-12-07-12` and answer `12-1` to `12-4`. `D190` replaces the weak coarse-block null (mean `-0.087`) by nulls that keep the site marginal
and the row entropy (mean TV `0.244` and `0.252`, close to `LOO` `0.256`); the zero-fitted-parameter prior (`0.2046`) is below all 200 draws of each (I recomputed them from the PSV). It also tests the prior alone (`lambda = 0`)
on three external benchmarks and lists the patient filter chain (`12-3`); `D193` rebuilds cohort counts and extends the verifier (`16/16` counts, `66/66` PSV to JSON, `273/273` JSON to Lean; I ran it).

## What I recomputed

- `D190`: PSV nulls and the BRCA cohort size (`379` samples at cBioPortal) match. The result is mixed, and the package says so: the prior beats `LOO` on the disjoint `MSK-CHORD` and on the Swedish registry (12 primaries), not on `MET500 + POG570` (`p = 0.81`).
- `D191`: the XHillock readout is near zero everywhere (`R^2` between `-0.006` and `+0.004`); the matched-null rank is `78`, `15`, `27`, `10` of `201` at the four `(D, K)` pairs, so the `0.05` outcome flips and there is no result. CellGemma stays below `LOO` (consistent with `D186`).
- `D192`: adding mRNA to copy number does not beat matched random genes (rank `186/201`, `184/201`); methylation added to mRNA passes at `32` genes (rank `1/201`) and not at `64` (rank `44/201`).
- `D193`: `57/57` modules compile on `v4.34.1` with the two compatibility patches, no `sorry`, standard axioms or fewer.

## What improved and must not regress

A hard null that keeps what the test trivially gets right (`D190`); the prior tested alone on external data; patient filter chains written out; cohort counts rebuilt by a script.

## Instructions

> **01-1.** **Say who chose the prior and when.** The drainage archetype per subtype is zero-parameter but not zero-choice, and it was fixed in `D187` after the `MSK-MET` tables were seen: the `MSK-MET` result is in-sample for the analyst. Put that in the first sentence of any `MSK-MET` claim, and lead with the external results.
> **01-2.** **Keep a model script out of a data package.** `D191` embeds a 198-line GPU script in its JSON. It is hash-checked and I did not run it; put executables in a pull request of their own (owner gate) and keep the data package to numbers.
> **01-3.** **Rebuild the cohort counts from the source, not from the writer's own rows.** `D193` Stage 0 reads committed PSV and JSON; add the source totals (for example the cBioPortal sample count) as a second column, as I did by hand: `379`, `182`, `200`, `672`, `25775`.
> **01-4.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-01`).

## Standing items, for the owner

1. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`, `D189`, `D193`) to `D113` and `D117`: `main` has 57 modules.
2. **`#254`:** draft, tissue-matched CellGemma signatures, owner-gated.
3. **CellGemma blend test:** `D191` proposes a shrinkage blend (`T4-Exp 1`) that overlaps the owner's pending blend test (result in the public data lake, `oncology_epigenetics/cellgemma_blend_prior/`); choose one registration before any GPU run.
4. **Redundant pull requests:** twelve feedback pull requests are open; the newest carries every round `-05` to `08-01`.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
