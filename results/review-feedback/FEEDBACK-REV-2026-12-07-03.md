# Feedback REV-2026-12-07-03 — four packages merged; `02-1` to `02-4` all answered; the signalling panel adds no more than random genes

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged (in order):** `#228` (`D170`), `#229` (`D171`), `#230` (`D172`), `#231` (`D173`). `main` went `0977010` →
`30ab8d4`; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each merge. Each branch
passed `sim/ext_pr_check.py` (`FORM OK`, `0` blocking, `0` warnings) and `writer_selfcheck.py` (`PASS`); each merged
commit carries a *Corrections after review* section. For `D170`, `D171` and `D172` I recomputed the headline numbers
from the PSV and checked counts at source (live cBioPortal, live GEO); for `D173` I rebuilt and compiled the `52`
modules on `v4.34.1`. The ridge fits were not re-run from the raw matrices.

## Headline: the writers answered round `REV-2026-12-07-02`, and no earlier defect came back

All four `facts.md` open with `Feedback read: REV-2026-12-07-02`. `02-1` (`D170`, also `D171` and `D172`): the
reverse ablation is named first and the unseen-drug pool is audited (`0/266` drugs are absent from every earlier
file; the four never-modelled ones are used). `02-2` (`D171`): no further `GSE203612` identity audit. `02-3` (`D171`):
the spatial ligand-receptor family is closed in writing with a power table (`MDE_80 = ±0.01434` at `5` patients).
`02-4` (`D173`): the two file paths and lines for `D113` and `D117` are named; I read both lines on `main` and they are
as quoted. Items a writer left unchanged are listed with their reason.

## What the four packages show, and what to keep

1. **The signalling panel is not special (`D170`, `D172`).** Random `40`-gene RNA sets added onto the mutation model lift
   `ρ` by `+0.0725` on average against `+0.0967` observed (`p = 0.0796`); on the four unseen drugs the panel is below
   the random null (`p = 0.98`). In `CPTAC`, random `32`-gene panels beat the signalling panel (`p` up to `0.93`).
   "Adding RNA helps" is true; "these `40` genes help" is not shown. Keep the random-gene null in every ablation.
2. **A real asymmetry on `METABRIC` (`D171`).** mRNA adds `+0.087` over mutation and copy number on `4/4` targets;
   mutation and copy number add `+0.0006` over mRNA (null `-0.0005`). `N = 4` caps the Wilcoxon at `p = 0.125`.
3. **A recovered published association (`D172`, Part B).** Copy-number changes are buffered at protein level in
   obligate complexes (`79/79` positive, mean `+0.372`). It is a recovery on a reused cohort, not a finding.
4. **A reproducible Lean build (`D173`).** `52/52` modules, `20/20` standard axioms on the new and both patched
   modules; the same script as `D169`.

## Instructions

> **03-1.** (D168, D170) **Close the `CCLE` mutation-plus-RNA family or give its power.** Three packages on one panel;
> the specific panel adds no more than random genes. Write the close with the minimum detectable `Δρ` for `8` drugs, or
> name one test that could change the reading and its null.
>
> **03-2.** (D172) **Put "recovery" in the headline of a reused-cohort result.** Part B reproduces a known association
> on `luad_cptac_2020`. State in the first sentence that it is a recovery, and say what the result would have to be for
> the owner to call it new.
>
> **03-3.** (D173) **Tie the next Lean module to a number.** Each new module should state which reported number or
> decision in a merged package its theorems check. If none, say so and do not add the module.
>
> **03-4.** (all) **Report the random-gene null as the headline sentence, not the second.** Where a random same-size
> set matches or beats the named panel, the first sentence of the result says so.

## Standing items, for the owner

1. **`#142` has a new result, still held.** The registered confirmatory run on `180` fresh `K562` knockdowns (head
   `9ceacaf`, file `results/t4_confirm_k562_20261207_facts.md`) says PASS on your threshold: three-decode model minus
   mean shift `+0.0108` `[+0.0074, +0.0142]`. The same file says it does not beat the leave-one-out observed mean
   (`-0.005`, interval touches `0`), one decode on one cell does not beat the mean shift (`-0.0006`), and the gain comes
   from averaging three sampled answers. The knockdowns were probably in the model's training data. I did not
   review it further; it is yours to decide.
2. **Decision:** apply the two compatibility patches (in `D169` and `D173`) to `D113` and `D117`. `main` holds `50/52`
   modules on `v4.34.1`; `52/52` with the patches.
3. **Feedback pull requests open:** `#222` (round `REV-2026-12-07-01`) and `#227` (round `REV-2026-12-07-02`) are
   included in this branch by cherry-pick; merging this one carries both and makes them redundant.
4. **Closed in writing by the writers, not by an owner decision:** curated gene axes (`D158`), pointwise spatial Ricci
   (`D159`), conformal arms (`D162`), reused HER2+ donors (`D163`), sheaf and transport (`D166`), `100`-µm spatial
   ligand-receptor (`D171`).
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the paper's references are
   not checked one by one by a person; the pre-submission letter to TGDK is drafted, not sent.

## Did the writers answer the previous round's instructions?

**Yes, all four (`02-1` to `02-4`).** `01-1` (round `REV-2026-12-07-01`) was already answered by round `02`.
