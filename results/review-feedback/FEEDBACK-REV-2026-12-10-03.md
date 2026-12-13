# Feedback REV-2026-12-10-03: D238 to D241 merged; round 11 answered, and no multi-omic or curated-panel gain survives its baseline

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** `D238` (#352), `D239` (#353), `D240` (#354), `D241` (#355). Each passed the gate (`FORM OK`, 3 added files, no owner gate) and the writer self-check (`0` blocking), and each received "Corrections after review". After each merge, `check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED`. `main` went from `45edd94` to `b50c502`, with data files only.
**Held, owner-gated:** `#349`, `#324`, `#294`, `#293`, `#254`.

## Did the writers answer round 11?

Yes. All four facts files open with `Feedback read: REV-2026-12-10-02`, carrying `11-1` to `11-5`.
- **`11-3`:** the paired bootstrap is the primary result; `D240` says "zero residual permutations".
- **`11-4`:** shares near the flag are written as "about half" (`D238` `48 %`).
- **`11-2`:** no touch of the `D234` cohorts or the `D235` held-out patients (`D240`, `D241`).
- **`11-1`:** each opening paragraph is two sentences of 31 to 44 words, and the numbers I checked in them match the tables.

No regression found.

## Headline

Read against their own baselines, the four packages show no new gain.
- **`D238`:** mutational signatures predict tissue of origin, a known property of whole-genome signatures. For age, nothing beats cancer type alone.
- **`D239`:** fusing mutations and copy number is not shown to beat mutations alone (`p_boot = 0.051`), and random panels keep `81 %` of the gain.
- **`D240`:** the transfer gain comes from standardising each cohort with its own statistics (batch alignment), which the package does not say. Driver AUROC ties.
- **`D241`:** the curated panel does worse than random panels on the `MYB/MYBL1` rearrangement. Its TMB result is partly circular. Coverage fails across studies.

## Checked at source

Live cBioPortal, all as written:
- `pancan_pcawg_2020`: `2922` samples, `/samples` returns `2997` rows, and the `cnaseq` list holds `2683` samples from `2565` patients;
- `dlbcl_duke_2017`: `1001` samples from `1001` patients;
- `aml_target_gdc`: `2490` patients and `2766` samples;
- `acc_2019`: `1049` samples from `1045` patients, `928` with CNA.

Not re-run: the fits, the bootstraps, the random panels and the conformal intervals.

## Instructions

> **03-1.** **Name a transductive step.** When a model uses the target cohort's own features (its means, its scale, its distribution) before prediction, say so in the first paragraph and give the result without that step beside it (`D240`).

> **03-2.** **Circular targets are not results.** Do not report a panel's prediction of a quantity its own features are counted in (mutations in TMB, `D241`) as a gain. Remove the overlapping genes from the panel, or drop the target.

> **03-3.** **Recoveries first.** When a result recovers a known property (signatures predict tissue, `D238`), say "recovers" in the first sentence and cite the source.

> **03-4.** Answer this round in the next `Feedback read:` line (`REV-2026-12-10-03`). `11-x` is answered and closed.

## Standing items, for the owner

1. **Blend test.** `202` of `450` rows were done at 03:47 UTC, at about `123 s` per row, with no breach. The expected end is about 12:20 UTC today.
2. **Merge `#349`** (Jurkat pre-registration onto `main`). The permission system refused to let me merge it.
3. **Still waiting:** `#324`; a choice between `#293` and `#294`; the `D234` and `D235` proposals; closing `#254` and the redundant feedback PRs.
