# Pre-registration — E9, a pooled analysis over eight survey waves: risk factors for death from cancer, diet included, and what a combined score can and cannot do

**Registered 2026-11-21, before the 2003–2004 wave was opened and before
any pooled estimate was computed.** Loop iteration 34. Written by a
language model; not reviewed by a human.

Question from the owner: add the analysis of food; then pool everything
done so far to estimate cancer risks by factor (tobacco, obesity, and
indirectly the epigenetic clock), and give markers that predict and
detect cancer in advance.

**Limits stated before any result.**
- Nothing in these data can *detect* a cancer. The outcome is death with
  cancer as underlying cause, years after one examination. A factor that
  goes with it is a risk association, not a detection marker.
- "Meta-analysis" here means pooling eight two-year waves of **one**
  survey (NHANES 1999–2014), each treated as a study. They share design
  and laboratory methods, so agreement between them is weaker evidence
  than agreement between independent teams.
- Food groups (fruit, vegetables, red and processed meat) are **not**
  included: the public food-pattern files are distributed as executable
  archives, which were not opened. Diet is described by nutrients.

## 0. What has already been seen

- E2–E8 used seven of the eight waves: 2005–2014 (E4: income, tobacco,
  one day of diet) and 1999–2002 (E5–E8: clocks, tobacco, routine blood
  tests, corpulence). **Only the 2003–2004 wave has never been opened**
  (column names only). Its estimates are reported apart, as the one
  out-of-sample check available.
- Seen in those subsets: current smoking, cotinine, income, mean cell
  volume (1.255), body-mass index (1.127, through 1), fibre (hazard
  ratio 0.876 per standard deviation in E4's final model), CRP and
  HbA1c at fixed tobacco (about 1.0 and 0.8).

## 1. Data and definitions

- Adults aged 20 or more, eligible for mortality linkage (public-use
  files, follow-up to 31 December 2019), **without a reported past
  cancer**. Unweighted.
- Outcome: death with a malignant neoplasm as underlying cause.
- In each wave, a Cox model with age, age squared and sex ("base"); for
  every factor other than tobacco, also smoking status and log cotinine
  ("at fixed tobacco"). Continuous factors per standard deviation
  (computed over all waves together).
- Diet: mean of the two 24-hour recalls when both are reliable
  (2003–2014), one recall otherwise (always in 1999–2002).
- Pooling: inverse-variance; **random effects** (DerSimonian–Laird) is
  the registered estimate, fixed effect printed beside it;
  heterogeneity I². A wave with fewer than 20 cancer deaths in a
  category is left out for that factor.
- 25 factors: intervals at 95 % and Bonferroni (99.8 %).

Factors: current smoker against never; former against never; cotinine;
body-mass index 30 or more against 18.5–25; 25–30 against 18.5–25;
under 18.5 against 18.5–25; waist; income ratio below 1.3 against 3.5
or more; no high-school diploma against college degree; fibre per 1,000
kcal; share of energy from sugars; from saturated fat; vitamin C per
1,000 kcal; sodium per 1,000 kcal; alcohol (log grams per day); CRP
(log; six waves); HbA1c; red cell distribution width; mean cell volume;
albumin; white cells; lymphocyte percentage; haemoglobin; platelets;
creatinine.

## 2. Controls

- K1: at least 1,200 cancer deaths in all, and at least 80 in each wave.
- K2: age: hazard ratio per ten years above 1.5 in every wave.
- K3: a pure-noise variable pooled the same way has a Bonferroni
  interval that includes 1.
- K4: self-test of the pooling code (a known common effect is recovered;
  planted heterogeneity gives I² above 50 %).

## 3. Predictions

Part 1 — pooled hazard ratios:
- R1: current smoker, at least 2.0, Bonferroni lower bound above 1.
- R2: former smoker above 1, Bonferroni lower bound above 1.
- R3 (obesity): body-mass index 30 or more against 18.5–25, above 1,
  95 % lower bound above 1. The model does not know.
- R4 (**diet, the owner's hypothesis**): at least one of the five diet
  nutrients has a Bonferroni interval excluding 1 in the expected
  direction (fibre and vitamin C below 1; sugars, saturated fat and
  sodium above 1), at fixed tobacco.
- R5: low income above 1 at fixed tobacco, 95 % lower bound above 1.
- R6: at least two of the ten blood tests have a Bonferroni interval
  excluding 1 at fixed tobacco.
- R7: the estimate for current smoking is consistent across waves
  (I² below 50 %).
- R8 (fresh wave): in 2003–2004 alone, current smoking has a hazard
  ratio above 1 with 95 % lower bound above 1.

Part 2 — a combined score (60 % of people to fit, 40 % locked, split
once, seed 2026, stratified by the outcome; concordance on the locked
part; 500 bootstraps):
- P1: tobacco adds to age and sex (lower bound of the gain above 0).
- P2: body, income, education and diet add to that.
- P3: the ten blood tests add to that.

Descriptive, tier X: the pooled table again leaving out deaths of the
first two years; share of the cancer deaths found in the tenth of people
with the highest score; observed share of cancer deaths in each tenth of
the score. The epigenetic clock is **not recomputed**: its figures are
those of E5 to E8 (one wave pair, 2,532 people).

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| R4 confirmed | a diet nutrient goes with death from cancer beyond tobacco in the pooled waves |
| R4 refuted | no diet nutrient is shown, with two days of recall |
| P2 or P3 confirmed | factors beyond tobacco improve the ranking of people on the locked part |
| P2 and P3 refuted | beyond age, sex and tobacco, nothing measured here improves the ranking |

One run of `sim/pooled_risk_factors.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- **No marker here detects a cancer, and none is a screening test.** No
  threshold, no false-positive rate, no benefit of testing is shown.
  Nothing here should guide a blood test, a diet or a decision about
  care.
- Not causal: a blood test that goes with later cancer death may only
  reflect illness already present, tobacco, or alcohol.
- Death, not diagnosis; all cancers together; lung cancer dominates.
- United States, 1999–2014, unweighted; recalled diet; one blood sample.

Kill criterion: four hours.
