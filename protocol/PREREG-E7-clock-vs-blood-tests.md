# Pre-registration — E7, the epigenetic clock as an indicator of future cancer death: tobacco, and ordinary blood tests

**Registered 2026-11-21, before any routine blood test was related to an
outcome, and before any look at the clock by time since quitting or by
cigarettes smoked.** Loop iteration 32. Written by a language model; not
reviewed by a human.

Question from the owner: continue on the clock as an indicator of a
future cancer; compare with the blood tests that can be done; treat
tobacco as what accelerates and disturbs the clock.

## 0. What has already been seen (E5, E6 and their post-hoc checks)

- GrimAge2 acceleration is much higher in current than in never smokers
  (AUC 0.887) and predicts death from cancer (1.482 per standard
  deviation; 1.337 with declared tobacco and cotinine).
- With the methylation estimate of pack-years in the model it predicts
  nothing more (1.068). **So A2 and B4 below are expected, not new.**
- Leaving out deaths of the first two years: 1.191 (1.001 to 1.417).
- Measured CRP and HbA1c were looked at as predictors at fixed tobacco
  (1.006; 0.812). The other routine tests were not.
- Not seen: the clock by years since quitting, by cotinine among
  smokers; any model with a panel of routine tests; any concordance in
  this cohort.

## 1. Data and definitions

- NHANES 1999–2002 adults with epigenetic biomarkers, public-use
  mortality to 2019; unweighted (as E5, E6). People reporting a past
  cancer are left out of every analysis of cancer death.
- Acceleration: residual of a clock on age, age squared, sex, cycle.
- Years since quitting: SMQ050Q with its unit SMQ050U, in years; former
  smokers only.
- **Routine panel** (eleven tests of an ordinary blood sample): white
  cells, lymphocyte percentage, haemoglobin, mean cell volume, red cell
  distribution width, platelets, albumin, creatinine, glucose, CRP
  (log), HbA1c.
- Models for death from cancer (Cox, as E4):
  M0 age, age squared, sex, cycle;
  M1 = M0 + declared tobacco status + log cotinine;
  M2 = M1 + routine panel;
  M3 = M1 + GrimAge2 acceleration;
  M4 = M2 + GrimAge2 acceleration;
  M5 = M1 + methylation estimate of pack-years.
- Metric: concordance of out-of-fold scores, 5 folds repeated 10 times
  (stratified by the outcome; imputation by the training median and
  standardisation inside the fold). Differences between two models: mean
  over the repeats; interval from 1,000 bootstraps of people on the
  out-of-fold scores of the first repeat. Seed 2026.

## 2. Controls

- K1: at least 150 cancer deaths without a past cancer.
- K2: M0 concordance ≥ 0.60.
- K3: a model with a pure-noise variable added to M1 does not gain
  (difference below +0.005).

## 3. Predictions

Part A — tobacco as accelerator and disturber of the clock:
- A1 (dose): among current smokers, Spearman(log cotinine, GrimAge2
  acceleration) > 0, lower bound > 0.
- A2 (the clock slows after quitting): among former smokers,
  Spearman(years since quitting, acceleration) < 0, upper bound < 0.
- A3 (memory): people who quit 20 years ago or more still have a higher
  acceleration than never smokers: AUC > 0.5, lower bound > 0.5.
- A4 (other clocks are disturbed too): current against never smokers,
  AUC > 0.5 with lower bound > 0.5 for at least two of Horvath, Hannum,
  PhenoAge and DunedinPoAm.

Part B — indicator of future cancer death:
- B1: M3 beats M1 (lower bound of the difference > 0).
- B2: M2 beats M1 (the routine panel adds to tobacco).
- B3 (**the main question**): M4 beats M2 — the clock adds to what an
  ordinary blood sample and a questionnaire already give.
- B4: M3 does not beat M5 (the interval of the difference includes 0):
  the whole clock does no better than its tobacco component.
- B5 (future, not present): with M1 covariates, GrimAge2 acceleration
  predicts cancer deaths occurring **five years or more** after the
  blood sample (people who died or left before five years are left
  out): hazard ratio above 1, lower bound above 1.

Descriptive, tier X: concordance of each model; share of the cancer
deaths found in the tenth of people with the highest M1, M2 and M4
scores; hazard ratio of each routine test at fixed M1; A1 to A3 for the
pack-years estimate and the other clocks; mean acceleration by five
classes of years since quitting.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| B3 confirmed | the clock adds to ordinary blood tests for predicting cancer death in this cohort |
| B3 refuted, B1 confirmed | the clock adds to a questionnaire, but not beyond an ordinary blood sample |
| B1 refuted | the clock does not improve the prediction of cancer death here |

Part A is reported on its own. One run of `sim/clock_vs_blood.py`. No
change after seeing the output; any change goes to
`protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- **Not a screening test.** A higher concordance in a cohort says
  nothing of what happens to a person who is tested: no threshold, no
  false-positive rate, no benefit shown. Nothing here should guide a
  blood test or a decision about care.
- Death from cancer, all cancers together, not diagnosis.
- These clocks need a methylation array, which is not an ordinary blood
  test.
- Blood sampled once, 1999–2002, adults aged 50 or more, United States,
  unweighted.
- Not causal: "accelerator" here means an association with smoking.

Kill criterion: three hours.
