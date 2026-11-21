# Pre-registration — E1, does an endocrine disruptor change DNA methylation in human cells?

**Registered 2026-11-21, before any methylation value of GSE75133 was
read.** Loop iteration 26. Written by a language model; not reviewed by a
human.

## Why this file exists

The owner, after a discussion with Dr Maurin and Aurélia Callens, asks
whether the rise of cancers, notably in children, could be due to
endocrine disruptors, through epigenetics, and whether public data can
show it. That claim is a chain of four links:

1. childhood cancers are becoming more frequent;
2. an endocrine disruptor changes epigenetic marks in human cells;
3. such a change lasts after the exposure stops (memory);
4. the lasting change causes a cancer.

A literature screen (not written as a file; summarised in the memo of 2026-11-21, tier L,
abstracts only) covers link 1 and what is published on links 2 to 4.
**This file registers one computation, on link 2 only.** Nothing here can
bear on links 3 and 4.

## 0. What has already been seen

- The abstract of the source paper (van den Dungen et al. 2017, Toxicol In
  Vitro, doi 10.1016/j.tiv.2016.12.011): "all three POPs affected DNA
  methylation patterns", mostly in intergenic regions, without matching
  changes in gene expression. **A confirmation here is therefore a
  re-analysis of a published claim with another test, not a discovery.**
  The full text was not read.
- The sample sheet of GSE75133 (titles and descriptions): human
  mesenchymal stem cells differentiated into adipocytes for 10 days under
  continuous exposure; vehicle (DMSO) in independent experiments 1, 2, 4;
  TCDD, PFOS and TBT each in experiments 1, 2, 3, 4. Fifteen samples,
  450K array.
- No methylation value was read. The series matrix was not downloaded
  (only its size was requested).
- Other deposits were examined and set aside before any value was read:
  GSE261739 (Seveso, dioxin in utero; only the 38 exposed men are
  deposited, no control, so no contrast is possible; its matrix was
  downloaded and two lines of it were printed to see the format);
  cord-blood cohorts (GSE104778, GSE149412: the exposure of each person
  is not in the public sheet).

## 1. Definitions

- Data: `GSE75133_series_matrix.txt.gz`, the authors' processed β values.
  Probes `cg…` with a value in all 15 samples.
- For a chemical X and an experiment i in {1, 2, 4}:
  d_i = β(X, i) − β(DMSO, i).
- A probe is **moved** by X if the three d_i have the same sign and
  |mean d| ≥ 0.05. N_X = number of moved probes. N_any = N_TCDD + N_PFOS
  + N_TBT.
- Null: within each of experiments 1, 2, 4 separately, the four labels
  (DMSO, TCDD, PFOS, TBT) are permuted at random; 2,000 relabellings,
  seed 2026; N recomputed each time.
  p = (1 + number of relabellings with N ≥ observed) / 2,001.
  If the chemicals have real effects, a relabelling still carries them in
  part, so this null is conservative.
- Hold-out: experiment 3 has no vehicle. For X, with the two other
  chemicals as reference: c_i = β(X, i) − mean of β of the two others in
  experiment i. Probes are selected on experiments 1, 2, 4 (three c_i of
  the same sign, |mean c| ≥ 0.05). **Agreement** = share of the selected
  probes whose c_3 has the same sign as the mean. Chance is 0.5.

## 2. Predictions

- P1 (main, omnibus): N_any is above the 95th percentile of the
  relabellings (p ≤ 0.05).
- P2, P3, P4: the same for N_TCDD, N_PFOS, N_TBT, each reported on its
  own.
- P5 (out of sample): agreement in experiment 3 ≥ 0.65 for at least two
  of the three chemicals, each with at least 200 selected probes.
- P6 (size, expected small): for each chemical, fewer than 1 % of probes
  are moved with |mean d| ≥ 0.10.

Descriptive, tier X, no prediction: N_X at thresholds 0.02, 0.05, 0.10;
share of moved probes that gain methylation; overlap of the three sets.

## 3. Controls

- K1: the sheet parses to exactly the layout of §0.
- K2: at least 300,000 complete probes, all β in [0, 1].
- K3: β is bimodal as expected of an array: at least half of the probes
  have a mean β below 0.2 or above 0.8.
- K4: self-test of the permutation code on synthetic data (`--selftest`):
  a planted effect is found (p ≤ 0.05) and data with no effect give
  p > 0.05.
- Stated weakness: three vehicle samples; one cell model; probably one
  donor; the authors' processing, not redone.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| P1 and P5 confirmed | in this cell model, exposure moves DNA methylation, and the direction is found again in a fourth experiment |
| P1 confirmed, P5 refuted | a difference in three experiments, not found again in the fourth |
| P1 refuted | with three vehicle samples the published claim is not supported by this test |

One run of `sim/exposure_methylation.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Nothing about cancer, and nothing about children: adipocyte precursors
  in a dish, exposed for ten days.
- Nothing about memory: the exposure is continuous, so a difference at
  day 10 may vanish when the chemical is removed. Link 3 is not tested.
- Nothing about the doses met in life.
- Three chemicals are not "endocrine disruptors" in general.
- A methylation difference is not a harm.

Kill criterion: three hours.
