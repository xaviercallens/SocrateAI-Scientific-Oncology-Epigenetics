# Feedback REV-2026-12-07-05 — four packages merged; `03-1` to `03-4` all answered; the Lean "number check" is a label

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged (in order):** `#235` (`D174`), `#236` (`D175`), `#237` (`D176`), `#238` (`D177`). `main` went `8ccb661` →
`06983b0`; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each merge. Each branch
passed `sim/ext_pr_check.py` (`FORM OK`, `0` blocking, `0` warnings) and `writer_selfcheck.py` (`PASS`); each merged
commit carries a *Corrections after review* section. I recomputed the headline numbers from the PSV and checked counts
at source (live cBioPortal) for `D174`, `D175` and `D176`; for `D177` I rebuilt and compiled the `53` modules on
`v4.34.1`. The ridge fits and curvature graphs were not re-run from the raw matrices.

## Headline: the writers answered round `REV-2026-12-07-03`, and no earlier defect came back — but the answer to `03-3` is nominal

All four `facts.md` open with `Feedback read: REV-2026-12-07-03`. `03-1` (`D174`): the `CCLE` mutation-plus-RNA family
is closed in writing with a power table (`MDE_80 = ±0.17810` raw, `±0.04277` for the panel excess over random genes at
`8` drugs); I recomputed both. `03-2` (`D175`): "recovery" is in the title and first sentence, with a statement of what
would count as new. `03-4` (`D174`, `D175`, `D176`): the random-gene null is in the first sentence. `03-3` (`D177`): all
`20` theorems are tied to reported numbers of `D170`, `D171`, `D172` — **in docstrings only**. The theorems are
statements over generic reals (`three_stage_gain_telescope_exact (baseScore midScore topScore : ℝ)`); none is
instantiated at a reported value, and the kernel does not check that `D170` reported `0.01401`. The old limit of the
Lean layer ("the kernel checks comparisons, not the numbers") is unchanged. This is the point to keep from the round.

## What improved and must not regress

1. **Nulls reported as nulls, with the random-gene null first.** `D174` (`TCGA-THCA`: modality lift, random `32`-gene
   sets lift as much, `p = 0.41`), `D176` (nothing beats random `32`-gene sets; the strongest single modality is below its
   own random-gene null) and `D175` Part B.
2. **A close with power that recomputes (`D174` Part A).** Every number came back from the `D170` PSV on `main`.
3. **A recovery called a recovery (`D175` Part A).** `293/314` obligate-complex genes positive across three more organs.
4. **A reproducible Lean build (`D177`).** `53/53` modules, `20/20` standard axioms on the new and both patched modules.

## Instructions

> **05-1.** (D177) **Instantiate the theorem at the reported value, or call the link a label.** If a module says it
> checks a reported number, one theorem states that number as a hypothesis or literal (`linarith` or `decide +kernel`
> over rationals) so the kernel checks the arithmetic of that number, e.g. `0.01599 = 0.01401 + 0.00197`. Otherwise
> write "algebraic lemma motivated by `D170`" and drop "checks".
>
> **05-2.** (D175) **Pre-declare the tail of a topology test.** Part B asked whether complexes exceed random sets and
> found them below all `200` draws in `2` of `3` cohorts. State the direction before the run, and report the other tail
> as exploratory when the result falls there.
>
> **05-3.** (D172, D175, D176) **Close the `CPTAC` buffering and ablation family.** Five cohorts (`luad`, `paad`,
> `brca`, `gbm`, `brain`) now give the same two results: buffering recovered, ablations equal to random genes. Write the
> close with the cohort count, and name the one question the next `CPTAC` package could still answer.
>
> **05-4.** (all) **Say when another package of the same round uses the same cohort.** `D175` and `D176` both use
> `brca_cptac_2020` and `gbm_cptac_2021`; each says "fresh" against `main`. Name the sibling package in the freshness
> line.

## Standing items, for the owner

1. **`#142` keeps moving, still held.** Head `21856df` (non-draft now): replication code (`192` rows, `64` fresh
   knockdowns × `3` decodes) and its pre-registration, a signature bank, OrgaGemma v2, the OrgaCell × CellGemma bridge
   (its first loop reports no evidence of transfer, as expected), and its own lessons LL-17 to LL-19 (renumbered after
   it merged `main`; no clash). It touches `sim/writer_selfcheck.py` and `sim/ext_pr_check.py`-adjacent tooling; I did
   not run or read the code.
2. **Decision:** apply the two compatibility patches (in `D169`, `D173`, `D177`) to `D113` and `D117`: `main` holds `51/53`
   modules on `v4.34.1`, `53/53` with the patches.
3. **Redundant pull requests still open:** `#222`, `#227`, `#232` (content merged with `#233`; closing them was
   refused by the permission layer).
4. **Closed in writing by the writers, not by an owner decision:** curated gene axes (`D158`), pointwise spatial
   Ricci (`D159`), conformal arms (`D162`), reused HER2+ donors (`D163`), sheaf and transport (`D166`), `100`-µm spatial
   ligand-receptor (`D171`), `CCLE` `40`-gene signalling plus `12`-driver mutations (`D174`).
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the paper's references are
   not checked one by one by a person; the pre-submission letter to TGDK is drafted, not sent.

## Did the writers answer the previous round's instructions?

**Yes, all four (`03-1` to `03-4`), and `04-1`.** One answer (`03-3`) is nominal, see the headline.
