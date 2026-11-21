# Pre-registration — E5, income, epigenetic ageing and death from cancer

**Registered 2026-11-21, before any epigenetic value was read or related
to anything.** Loop iteration 30. Written by a language model; not
reviewed by a human.

Question from the owner: continue on both sides (low and high income),
propose what could act on cancer, with a possible link to epigenetics.

## 0. What has already been seen

- E4: in 2005–2014, lower income goes with more death from cancer;
  tobacco is found; the diet measures are not confirmed; most of the
  income gradient is not accounted for.
- The public file of epigenetic biomarkers of the survey (1999–2002,
  adults aged 50 or more; DNA methylation of blood summarised as
  published "clocks") was downloaded. **Only its column names and the
  number of non-missing values (2,532) were printed.** Same for the
  1999–2002 survey files. The mortality files of these cycles were not
  opened.
- General knowledge, not checked here: GrimAge was built to predict
  death and **contains a methylation estimate of smoking by
  construction**; published work reports that it predicts mortality and
  goes with social disadvantage. So M1, M3 and K3 below are expected and
  are not discoveries; **M2 and M4 (does anything remain once tobacco is
  taken out) are the real questions.**

## 1. Data and definitions

- NHANES 1999–2000 and 2001–2002, adults with epigenetic biomarkers
  (`dnmepi`), linked to public-use mortality to 31 December 2019.
- Primary clock: **GrimAge2** (GrimAge2Mort). **Acceleration** = residual
  of the clock on age, age squared, sex and cycle (least squares).
- Tobacco: never / former / current (SMQ020, SMQ040) and log serum
  cotinine. Income: INDFMPIR (0 to 5). Low income: below 2; high: 2 and
  above (the sample is small, so two halves).
- Diet: fibre per 1,000 kcal from the one recall (reliable recalls).
- Outcome: death with a malignant neoplasm as underlying cause; Cox
  model as in E4 (`sim/autoresearch_income_diet.py`), covariates age,
  age squared, sex, cycle.
- Partial Spearman correlation: both variables are residualised on the
  stated covariates (least squares on ranks is not used; residuals, then
  Spearman). Intervals: 1,000 bootstraps of people, seed 2026; for
  hazard ratios, from the model.
- Unweighted. The epigenetic subsample over-represents some groups by
  design; results describe the people measured.

## 2. Controls

- K1: Horvath clock against chronological age, Pearson ≥ 0.70.
- K2: at least 2,000 adults with a clock and a mortality record; at
  least 100 cancer deaths, otherwise M3 to M6 are UNINFORMATIVE.
- K3: acceleration is higher in current than in never smokers,
  AUC ≥ 0.60.
- K4: acceleration predicts death from any cause, hazard ratio per
  standard deviation above 1, lower bound above 1.

## 3. Predictions

- M1 (income → epigenome): Spearman(acceleration, income) < 0, upper
  bound < 0.
- M2 (**beyond tobacco**): the same with acceleration and income both
  residualised also on tobacco status and cotinine; upper bound < 0.
- M3 (epigenome → cancer death): hazard ratio per standard deviation of
  acceleration > 1, lower bound > 1.
- M4 (**beyond tobacco**): the same with tobacco status and cotinine in
  the model; lower bound > 1.
- M5 (does the epigenome carry the income gradient): if the income
  hazard ratio is below 1 with upper bound below 1, its coefficient
  shrinks by at least 20 % when acceleration is added. Otherwise
  UNINFORMATIVE.
- M6 (both sides): M3 holds in the low-income half and in the
  high-income half separately (each lower bound > 1).
- M7 (diet → epigenome): partial Spearman(fibre density, acceleration)
  < 0, upper bound < 0, at fixed tobacco, cotinine, income and body-mass
  index.

Descriptive, tier X: M1 to M4 for the Horvath, Hannum, PhenoAge clocks
and the DunedinPoAm pace (which are not built on smoking in the same
way); the methylation estimate of pack-years alone; people reporting a
past cancer at examination.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K1, K2, K3 or K4 fails | UNINFORMATIVE |
| M2 and M4 confirmed | lower income goes with faster epigenetic ageing, and that ageing goes with later death from cancer, beyond measured tobacco |
| M1, M3 confirmed; M2 or M4 refuted | the links are there but not shown beyond tobacco |
| M1 or M3 refuted | the chain income → epigenetic ageing → cancer death is not supported here |

One run of `sim/epigenetic_clocks.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Not causal. A clock is a summary of blood methylation trained to
  predict age or death; it may only record tobacco, inflammation or
  illness already present. A clock that predicts cancer death is a
  marker, not shown to be a cause.
- Blood, not the tissue where a cancer arises.
- Adults aged 50 or more, 1999–2002, United States; ages above 85 are
  recorded as 85.
- Nothing about endocrine disruptors, nor about children.
- Death from cancer, not incidence; all cancers together.

Kill criterion: three hours.
