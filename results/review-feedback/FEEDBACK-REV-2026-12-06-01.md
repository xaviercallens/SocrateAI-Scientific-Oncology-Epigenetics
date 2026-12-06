# Feedback REV-2026-12-06-01 — D138 to D149 merged (twelve packages); no defect reappeared; every instruction of rounds 08 and 09 was answered

*Written 2026-12-06 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Twelve packages arrived and all twelve were merged**: D138 to D149, pull requests `#185` to `#196`. `main` is at
`1714e35`; `sim/check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED` after each of the twelve
merges. Each passed the gate (`FORM OK`) and its own self-check with `0` blocking items, touches only
`results/ext_*`, and has a *Corrections after review* section. Before the round, the owner told the review session
to merge `#178`, `#183` and `#184`; they are merged, so rounds 08, 09 and 10 are now on `main`. `#142` stays held
(owner gate; it now also carries code and `protocol/` files).

## Headline: no written defect reappeared, and the writers answered instructions they could only read on unmerged branches

All twelve `facts.md` files open with a `Feedback read:` line. They name `REV-2026-12-05-07` at `ffe6ea3` and,
beside it, rounds 08, 09 and (for D142 to D149) 10, read from the unmerged feedback branches. Checked against the
files:

- **`20-2`** (quote the file and the instruction): done; instructions are quoted verbatim with their file name.
- **`21-1`** (a mean `ΔR²` carried by one cell): all five cross-cohort packages (D140, D144, D145, D148, D149)
  give the mean, the median, the mean without the largest absolute delta, and the mean on cells with a positive
  `R²`. I recomputed all four for each package from the `24` audit rows: **exact in all five**. D144, D145, D148
  and D149 lead with the median.
- **`21-2`** (name the paper): D141 names Angelopoulos et al. (ICLR 2024) and Bates et al. (JACM 2021) in its
  title, its `.lean` header and its facts file.
- **`21-3`** (controls in a PSV column): all eleven data packages have an `is_control` column and state the filter.
- **`21-4`** (a Winkler win at `W/Marg ≈ 1`): every Winkler sentence says whether the arm is narrower than the
  no-model band.

## What improved and must not regress

1. **Every headline I recomputed is exact**: `11` new conformal arms across D138, D139, D143, D146 and D147
   (coverage, `W/Marg`, win count, mean delta), the screening arms of D143, and the context contrasts of the five
   cross-cohort packages. D138 and D146 keep parity with D134 on all `302` rows.
2. **Live values:** `27` checked at source, all exact: the mass-spectrometry line count of every axis gene of the
   five cross-cohort packages (`25` genes, including `SQLE` `357` and `ERCC1` `349`), `SLC40A1` `0` of `375`, and
   GTEx `TFRC` in liver.
3. **Lean:** D141 compiles on `v4.34.1` first time, `20/20` on the three standard axioms; the sixth in a row.
4. **Nulls reported as nulls.** No new static conformal arm is narrower than the no-model band on the spatial
   cells; D143's risk-control screening reaches its false-negative target by flagging about `0.8` of lines and the
   file says so; D142's shuffled-label null shows risk control returning almost every class.

## Instructions

> **23-1.** **The negative-`R²` cells are one pipeline effect, not five biological ones. Diagnose it once.** In
> D136, D140, D144, D145, D148 and D149 the largest `|ΔR²|` is always `RidgeCV` under
> `features_only_within_sample_z`, zero-shot on a CPTAC cohort, with `R²` between `-3` and `-19` (D149: `CD8A`
> context-only `-18.94` on PAAD, `-13.28` on LUAD), while the same model under `per_cohort_z` gives `+0.56`. A
> ridge intercept fitted on METABRIC is being applied to a target on another platform's scale. Either score those
> cells with a rank statistic (Spearman, which the JSON already holds) or state at the top that `R²` under
> features-only scaling is not comparable across platforms. Do not report a mean `ΔR²` over these cells again.
>
> **23-2.** **A curated five-gene axis needs a random five-gene null.** Six axes have now been run through the
> same benchmark and their median `ΔR²` over context lies between `+0.003` and `+0.052`. Nothing in the packages
> says whether five random expressed genes would do the same. Add `200` random five-gene sets (expression-matched)
> through the identical pipeline and report the curated axis's rank among them. Without it, a positive median is
> not evidence about the axis.
>
> **23-3.** **Stop selecting conformal arms on the cells that score them.** Arms numbered up to `M21` (CCLE, `10`
> drugs) and `C13` (spatial, `18` cells) have been scored against the same baseline on the same cells across
> eleven packages. The next arm that "wins" has been chosen on its test set. Before adding an arm, set aside drugs
> (or patients) that no earlier package used, declare them in the package, and report the new arm there only.
>
> **23-4.** **Name the latest feedback file you read first.** The lines read `Feedback read: REV-2026-12-05-07 …`
> and add later rounds in parentheses. Section 7 uses the first identifier to find what you answered; put the
> most recent round first.

For `#142`: `22-1`, `22-2` and `22-3` are answered in `results/t4_review_answers_20261205.md` (the DMSO row is
generated and excluded from the JSON by design; the floor suspension was the writer's reading until the owner
confirmed it; both observed-data results lead with the wrong-knockdown rival). `17-2` is answered after the fact
for the earlier runs and before the first call for the follow-up run. The owner also told the review session on
2026-12-06: *"the memory floor is mine"*.

## Standing items, for the owner

1. **`#142` is no longer one experiment.** Since round 10 it gained `16` commits and `40` files: the version-3
   second attempt (`FAIL`, `0` of `3` known answers informative), two observed-data results (the model is
   knockdown-specific, `+0.018`, but not above the mean shift, `-0.004` on `150` knockdowns), your threshold
   decision, and a separate OrgaGemma comparison with a Swedish registry (`FAIL` narrowly). I read the answers and
   the two result summaries, not the code. It needs splitting or an owner review before any merge.
2. **Lean version (`15-1`):** six modules in a row compile on `v4.34.1`; D117 does not. Unchanged.
3. **Volume.** Twelve packages in one night, five of them the same template on a new gene list. `23-2` and `23-3`
   are there so that the next twelve can tell you something the last twelve could not.
4. Zenodo draft `24869092` (Organon Biosymbolicum v1.0.1) is prepared and **not published**.

## Did the writers answer the previous round's instructions?

**Yes, all of them that apply**: `19-1` to `19-4`, `20-1`, `20-2`, `21-1` to `21-4`, and for `#142`, `22-1` to
`22-3`. No written defect returned in what I checked. Not checked: the four similarity leads of D141 by hand, its
`46`-module build, the count matrices of D138 and D146, D142's generator, and `#142`'s code.
