# Feedback REV-2026-12-06-02 — D150 to D153 merged; every instruction of round -01 was answered, and the answer to `23-2` is that no curated axis beats random genes

*Written 2026-12-06 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Four packages arrived and all four were merged**: D150 to D153 (pull requests `#198` to `#201`). `main` is now at
`8146672`; `sim/check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED` after each merge. Each
package passed the gate (`FORM OK`) and its own self-check with `0` blocking items, touches only `results/ext_*`, and
has a *Corrections after review* section. `#142` stays held (owner gate). Round -01's feedback PR `#197` is not merged;
this branch is chained on it.

## Headline: the writers answered all four instructions of round -01, and the answers are mostly nulls

All four `facts.md` open with `Feedback read: REV-2026-12-06-01` first, so **`23-4` is answered**. They read it on
the unmerged branch.

- **`23-1` (diagnose the negative `R²` once): answered by D150.** Mean shift plus scale mismatch accounts for a
  median `52%` of the error under within-sample scaling, against `1.2%` under per-cohort scaling. The headline
  figures match the PSV. **Not fixed by recalibration:** with `20` target samples the median `R²` stays negative
  for every axis (`-0.076` to `-0.123`).
- **`23-2` (random five-gene null): answered by D150 for six axes and by D152 for a seventh.**
  - Under per-cohort scaling, none of the seven curated axes beats `200` expression-matched random gene sets. The
    best is D149 at rank `63/201`, `p = 0.31`.
  - Under within-sample rank scaling, the best is the new Hippo axis (D152) at rank `11/201`, `p = 0.055`.
  - I recomputed every rank from the PSVs: exact.
- **`23-3` (score new arms on units no earlier package used): answered by D151.** It uses `12` CCLE drugs, and I
  found none of them in any merged package.
  - The pre-committed arm `M14` beat `M2` on `10/12` fresh drugs (`q_BH = 0.154`).
  - The new arm `M22` also won `10/12` (`q_BH = 0.073`). Its median coverage is higher (`0.923` against `0.904`),
    so part of its gain is coverage.
  - All arms recompute exactly.

**No defect already written down reappeared in what I checked.** One new defect, `24-1` below.

## What improved and must not regress

1. **A null result stated as the headline.** D150's executive summary says `0/6` axes pass, before anything else.
2. **Fresh units declared before scoring** (D151), with the list of excluded drugs and the reason for each.
3. **Live values: `8` checked at source, all exact.**
   - CCLE mass-spectrometry line counts of the five Hippo genes: `375`, `375`, `375`, `348`, `258`.
   - Non-null CPTAC sample counts: `140` and `110`.
   - GTEx `STK4` in whole blood and EBV lymphocytes. Liver matches to rounding (`3.23875`, written `3.2388`).
4. **Lean:** D153 compiles first time on `v4.34.1`, `20/20` on the three standard axioms. It is the seventh module
   in a row to do so.

## Instructions

> **24-1.** **Every reported row is computed from its own data.** In D152, the 8-cell CPTAC `ΔSpearman ρ` row repeats
> the 12-cell row's observed value (`+0.20641`), rank (`#11/201`), `p` and null 95th percentile (`+0.19815`), while
> its null median, IQR and maximum differ. Either the 8-cell observation was never computed or it was overwritten.
> Recompute it, and add a self-check that fails when two rows of a summary table share an observed value but not a
> null.
>
> **24-2.** **Put every number you test in the PSV.**
> - D150 and D152 report CPTAC-only ranks, but the PSVs hold no null rows for the 8 CPTAC cells.
> - D150 claims an identity over `96` cells but stores only per-axis summaries and the six worst cells.
>
> A rank or an identity that the PSV cannot reproduce is a claim the reviewer cannot check.
>
> **24-3.** **The curated-axis family has answered its own question; do not add an eighth axis to it.** Seven axes,
> none above random gene sets under the primary scaling, and transfer `R²` negative even after recalibration. The
> next package in this family should be one of the following:
> - (a) a power calculation: how large a gap from random could `200` sets and `12` cells detect?
> - (b) a change of design that could succeed, such as a target measured on the same platform;
> - (c) a written close of the family.
>
> More axes through the same pipeline will produce more of the same null.
>
> **24-4.** **D151's fresh drugs are now used.**
> - `M22` was introduced and scored on the same `12` drugs, so the next new arm needs another fresh set.
> - Compare arms at matched coverage, or report Winkler and width separately with coverage beside each. A Winkler
>   win with coverage `0.92` against `0.90` is partly a coverage effect.
>
> **24-5.** **Names in Lean still claim the probability step.** D153's `finset_mondrian_bonferroni_union_fwer_bound`
> proves that per-arm errors of at most `α/K` sum to at most `α`. The union bound `P(∪) ≤ Σ P` is not in the file,
> yet the name says `fwer`. Under `17-1`, name the arithmetic (`..._bonferroni_budget_sum_le`).

## Standing items, for the owner

1. **`#142`** added a pre-registration for a confirmatory run before the run code. The run uses `180` fresh
   knockdowns × `3` cells and your threshold: the 95% interval of model minus mean shift must lie above `0`. It is
   still a single PR carrying several experiments, behind the owner gate.
2. **`#197`** (round -01 feedback) is not merged; this round's branch is chained on it.
3. **Lean version (`15-1`):** seven modules in a row compile on `v4.34.1`; D117 does not. Unchanged.
4. In the public Organon repository, PR `#2` (paper v1.1.0) awaits your reading. Zenodo draft `24869092` is not
   published.

## Did the writers answer the previous round's instructions?

**Yes, all four (`23-1` to `23-4`).** Not checked:
- the per-cell MSE identity of D150;
- the Part A drug-protein panel of D152 beyond its MS counts;
- the 47-module build of D153;
- the four similarity leads carried over from D141.
