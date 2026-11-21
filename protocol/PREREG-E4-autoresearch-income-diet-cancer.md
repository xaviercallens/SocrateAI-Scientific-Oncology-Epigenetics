# Pre-registration — E4, an autoresearch-style loop: income, diet and death from cancer

**Registered 2026-11-21, before any mortality record was related to
income, diet or anything else.** Loop iteration 29. Written by a language
model; not reviewed by a human.

Question from the owner: think of several hypotheses, with the
autoresearch approach, on high income, type of food and lower cancer
risk; and on the other side, low income, poor diet and more cancer.

## 1. Method

Same adaptation of karpathy/autoresearch as
`protocol/PREREG-autoresearch.md`: a **fixed** harness, **one** scalar
metric, hypotheses **fixed in advance** and tried in order, the rule
*keep the change if the metric improved, otherwise discard it*; plus a
**locked control sample** consulted once, and **null loops**. This is an
adaptation, not a run of that repository.

## 2. What has already been seen

- E2, E3: exposures by income and work; share of organic buyers by
  income; and, descriptive, that more high-income adults **report a past
  cancer** (+2.8 points). That is not the outcome used here.
- The mortality files were downloaded; **two lines were printed to see
  the layout** (two children, not eligible, no information). Column
  names and row counts of the other files were printed. Nothing was
  tabulated.
- From general knowledge: smoking is more frequent at low income and is
  the main known cause of cancer death. The model expects it to dominate.

## 3. Data

- NHANES 2005–2014 public files (adults aged 20 or more at examination)
  linked to the **public-use Linked Mortality Files** (follow-up to
  31 December 2019). The public files are slightly perturbed by the
  agency to protect confidentiality.
- **Outcome: death with a malignant neoplasm as the underlying cause**
  (UCOD_LEADING = 2). Other deaths and survivors are censored at their
  last follow-up month (PERMTH_EXM). People not eligible for linkage are
  left out.
- Income: family income to poverty ratio (INDFMPIR, 0 to 5).
- Diet: **one** 24-hour recall (DR1TOT, reliable recalls only).
- Unweighted. Missing values: median of the training fold plus a
  "missing" indicator.

## 4. Metric (fixed)

Cox proportional-hazards model (Breslow ties, small ridge penalty 1e-3 on
standardised covariates). Scores are obtained **out of fold** (5 folds,
stratified by the outcome; standardisation and imputation inside the
fold). The metric is **Harrell's concordance** for cancer death on the
development sample. Higher is better.

## 5. The hypotheses, in the order they are tried

Reference H0: age, age squared, sex, survey cycle, income.

| | Hypothesis | Variables added |
|---|---|---|
| H1 | Low income → tobacco | never / former / current smoker |
| H2 | … including smoke not declared or passive | log serum cotinine |
| H3 | Alcohol | log(1 + grams of alcohol on the recall day) |
| H4 | Obesity | body-mass index and its square |
| H5 | Too little fibre (few vegetables, whole grains) | fibre per 1,000 kcal |
| H6 | Too much sugar | share of energy from sugars |
| H7 | Too much saturated fat | share of energy from saturated fat |
| H8 | Few fruit and vegetables | vitamin C per 1,000 kcal (log) |
| H9 | Processed food | sodium per 1,000 kcal |
| H10 | Not enough food at all | adult food-security category |
| H11 | Education rather than money | education level |
| H12 | Access to care | health insurance yes/no |
| H13 | Environmental exposure | log blood lead |

A hypothesis is **kept** if the metric is higher than the best so far;
kept variables stay in the model for the next ones.

## 6. Protections

- **Locked control**: 40 % of people, stratified by cancer death, seed
  2026, used once after the loop.
- **Null loops**: 20 replays of the whole loop on the development sample
  with the 13 candidate blocks moved together to another person of the
  same sex, age band and cycle (so they carry no information beyond
  those). The real final metric is compared with these 20.

## 7. Controls

- K1: the mortality layout is read correctly: death from any cause
  within follow-up is more frequent after 70 than before 50 (at least
  five times), and between 300 and 3,000 cancer deaths are found.
- K2: self-test of the Cox code on synthetic data: a planted coefficient
  is recovered within 0.1, the concordance of a pure-noise score is
  between 0.45 and 0.55.
- K3: H0 concordance on the development sample ≥ 0.70 (age alone
  predicts cancer death).

## 8. Predictions (all on the locked control unless said otherwise)

- A1 (the gradient exists): in H0, the hazard ratio per unit of income
  ratio is below 1, upper 95 % bound below 1.
- A2 (the loop found something): the final development metric is above
  all 20 null loops, and on the locked control the final model has a
  higher concordance than H0 (500 bootstraps, lower bound of the
  difference > 0).
- A3: H1 (tobacco) is kept.
- A4 (**the owner's hypothesis, diet**): at least one of H5 to H9 is
  kept, **and** on the locked control the kept diet variables raise the
  concordance of the model that already has the other kept variables
  (lower bound of the difference > 0). The model does not know what to
  expect; one day of recall is a noisy measure.
- A5 (how much of the gradient is accounted for): the income coefficient
  shrinks by at least 30 % from H0 to the final model.

Descriptive, tier X: shrinkage of the income coefficient when each block
is added alone to H0; hazard ratios of the final model; cancer deaths per
1,000 by income class.

## 9. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| A1 refuted | no income gradient in cancer death in this sample; the question falls |
| A1, A4 confirmed | lower income goes with more cancer death, and the diet measures add to its prediction |
| A1 confirmed, A4 refuted, A3 confirmed | lower income goes with more cancer death; tobacco is found, the diet measures are not |
| A1 confirmed, A3 and A4 refuted | a gradient that none of these measures accounts for |

One run of `sim/autoresearch_income_diet.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 10. What a pass would not mean

- Nothing causal. A variable that predicts is not a cause, and a
  variable that "accounts for" the gradient may only travel with the
  real cause.
- Death from cancer is not cancer incidence: it mixes getting a cancer
  with surviving it (screening, treatment, stage at diagnosis).
- All cancers together; lung cancer dominates the deaths.
- One day of diet; short follow-up (5 to 14 years); United States.
- A diet variable that is **not** kept is not shown to be harmless: the
  measure may be too noisy.
- Nothing about endocrine disruptors or epigenetics.

Kill criterion: four hours.
