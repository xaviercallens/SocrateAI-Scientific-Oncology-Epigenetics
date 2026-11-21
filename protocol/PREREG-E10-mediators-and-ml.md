# Pre-registration — E10, what lies between tobacco or obesity and death from cancer; and do more elaborate models handle "many factors" better

**Registered 2026-11-21, before any of the new measurements (cadmium,
lead, liver enzymes, uric acid, triglycerides, cholesterol, glucose,
neutrophils) was related to anything, and before any machine-learning
model was fitted.** Loop iteration 35. Written by a language model; not
reviewed by a human.

Question from the owner: cancer is multifactorial; look at the most
elaborate AI models for that; and treat tobacco and obesity as indicators
of biological disturbances, which are the things to find.

## 0. What has already been seen

- E9-b: pooled hazard ratios, among them CRP 1.17, red cell distribution
  width 1.23, albumin 0.80, HbA1c 1.00, white cells 1.08, haemoglobin
  0.88 at fixed tobacco; current smoking 2.88; obesity 1.23 (1.04–1.45).
  A combined linear score: only tobacco adds to age and sex; sixteen
  more variables lowered the concordance.
- E6: adjusting for a better measure of smoking removed the clock's
  link. **The same trap applies here**: blood cadmium is a carcinogen
  and also a long-lived marker of how much a person has smoked. If it
  "carries" part of the smoking effect, that may be biology, or simply a
  better measure of the dose. This analysis cannot tell the two apart.
- Literature, abstracts only (tier L): smoking raises the mutation load
  through several mutational signatures, one attributable to DNA damage
  by tobacco carcinogens (Alexandrov et al. 2016, doi
  10.1126/science.aag0299); a systematic review found no performance
  benefit of machine learning over logistic regression for clinical
  prediction in comparisons at low risk of bias (Christodoulou et al.
  2019, doi 10.1016/j.jclinepi.2019.02.004). The IARC viewpoint on body
  fatness and cancer (Lauby-Secretan et al. 2016, doi
  10.1056/NEJMsr1606602) has no abstract in PubMed; from the model's
  memory, unverified: sex hormones, insulin and IGF signalling,
  adipokines and inflammation are the proposed pathways.
- **None of the survey's files measures a mutation.** The step "damage
  to DNA" cannot be observed here; only blood measurements can.

## 1. Data

NHANES 1999–2014, adults aged 20 or more without a reported past cancer,
public-use mortality to 2019, unweighted (as E9). New columns: blood
cadmium and lead, neutrophil percentage, GGT, ALT, uric acid,
triglycerides, total cholesterol, glucose.

## 2. Part A — what lies between

Cox model with age, age squared, sex and wave. For an exposure X and a
blood measurement M, on the people who have both:
**share accounted for = 1 − (coefficient of X with M in the model) /
(coefficient of X without M)**. Interval: 300 bootstraps of people, seed
2026. This is a difference of coefficients, not a causal mediation.

- Tobacco: X = current smoker against never. Candidates: cadmium (log),
  lead (log), white cells (log), neutrophil percentage, CRP (log), red
  cell distribution width, albumin, GGT (log), haemoglobin, mean cell
  volume.
- Obesity: X = body-mass index 30 or more against 18.5–25, at fixed
  tobacco (status and cotinine). Candidates: CRP (log), HbA1c, glucose,
  triglycerides (log), uric acid, GGT (log), ALT (log), albumin, red
  cell distribution width, white cells (log), total cholesterol.
- Joint models use all candidates except CRP (measured in six waves
  only); a second joint model with CRP is reported on those six waves.

Predictions:
- A1: cadmium accounts for at least 20 % of the smoking coefficient,
  lower bound above 0. (Read with the caveat of §0.)
- A2: the inflammation set (white cells, neutrophils, CRP) accounts for
  a share above 0 of the smoking coefficient, lower bound above 0.
- A3: for obesity, the joint set accounts for at least 30 %, lower bound
  above 0. The model does not know.
- A4: CRP alone accounts for a share above 0 of the obesity coefficient,
  lower bound above 0.
- If the hazard ratio of an exposure does not have a 95 % lower bound
  above 1 on its analysis sample, its predictions are UNINFORMATIVE.

## 3. Part B — more elaborate models

Waves 1999–2008 (ten years of follow-up available for everyone).
Outcome: death from cancer within ten years; death from another cause
counts as "no". One split, 60 % to fit and 40 % locked, seed 2026,
stratified. About forty variables: age, sex, tobacco, body, income,
education, diet, blood count, biochemistry, CRP, HbA1c, cadmium, lead.

- L1: logistic regression on age, age squared, sex, tobacco status,
  cotinine.
- L2: logistic regression on all variables (median imputation with
  missing indicators, ridge penalty).
- G: gradient-boosted trees (scikit-learn
  `HistGradientBoostingClassifier`, 300 iterations at most, learning
  rate 0.05, 15 leaves, early stopping, missing values handled
  natively).
- N: a small neural network (two hidden layers, 32 and 16 units, early
  stopping).

Metric: area under the ROC curve on the locked part; differences by 500
bootstraps of people.

Predictions:
- B1 (**the hypothesis that elaborate models handle many factors
  better**): G beats L2, lower bound above 0.
- B2: N beats L2, lower bound above 0.
- B3: the best of L2, G, N beats L1, lower bound above 0.
The model expects B1 and B2 to fail and does not know for B3.

Descriptive, tier X: permutation importance of the ten leading variables
of G on the locked part; observed against predicted risk by fifth.

## 4. Controls

- K1: at least 600 cancer deaths within ten years in Part B.
- K2: G fitted on shuffled outcomes has an area between 0.45 and 0.55 on
  the locked part.
- K3: self-test: a planted share of one half is recovered within 0.15;
  a variable unrelated to the exposure accounts for a share within
  ±0.05 of zero; on synthetic data with a planted interaction, boosted
  trees beat logistic regression.

## 5. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| A1 or A2 confirmed | a blood measurement carries part of the link between smoking and cancer death (biology or better dose measurement: not separable here) |
| A3 confirmed | blood measurements carry a sizeable part of the link between obesity and cancer death |
| A1–A4 refuted | the measured blood disturbances do not carry these links |
| B1 or B2 confirmed | a more elaborate model ranks people better than a formula on the same variables |
| B1 and B2 refuted | on these data, elaborate models do no better than a formula |

One run of `sim/mediators_and_ml.py`. No change after seeing the output;
any change goes to `protocol/AMENDMENTS.md` with its direction.

## 6. What a pass would not mean

- Not a cause, and not a mechanism: a blood value measured once, at the
  same time as the exposure, can be a consequence of illness.
- Not the "initial biological cause": mutations, hormones in tissue and
  local inflammation are not measured.
- Death from cancer, all cancers together; United States; unweighted.
- No marker here detects a cancer; nothing here is advice.

Kill criterion: four hours.
