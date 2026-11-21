# Pre-registration — E2, do adults' exposures follow their work and income?

**Registered 2026-11-21, before any exposure value was related to work,
income or cancer.** Loop iteration 27. Written by a language model; not
reviewed by a human.

Question from the owner: extend the endocrine-disruptor question to
adults, and look for a relation between exposure and social level or type
of work (factory, hazardous places).

## 0. What has already been seen

- Abstract of Belova et al. 2013 (doi 10.1186/1476-069X-12-114), a screen
  of the same survey for 2001–2008: higher levels in low-income or
  minority groups for 12 chemicals, among them lead and three phthalate
  metabolites (mono-ethyl, mono-isobutyl, mono-n-butyl); lower levels
  for 25 chemicals, mostly PCBs. **The income contrast for mono-n-butyl
  phthalate is therefore not new.** Bisphenol A and the perfluorinated
  compounds are not named in that abstract.
- From the model's memory of the literature, not checked: perfluorinated
  compounds tend to be higher in higher-income groups; bisphenol A higher
  in lower-income groups.
- The files were downloaded and **only their column names and row counts
  were printed**. The occupation codebook was read.
- No analysis of exposure by occupation in this survey is known to the
  model.

## 1. Data and definitions

- US National Health and Nutrition Examination Survey (NHANES), public
  files, cycles 2005–06 to 2013–14 (D to H): DEMO, OCQ, EPH/EPHPP,
  PHTHTE, PFC (D to G only), PBCD, MCQ.
- Exposures: blood lead (LBXBPB, control); urinary bisphenol A (URXBPH),
  mono-n-butyl phthalate (URXMBP), a DEHP metabolite (URXMHH), each
  divided by urinary creatinine (URXUCR); serum PFOS and PFOA (LBXPFOS,
  LBXPFOA).
- Adults: age ≥ 20. Workers: age 20–64 with a current occupation group
  (OCD241) from 1 to 22.
- **Manual**: occupation groups 18–22 (farming, construction, repair,
  production, transport). **Office**: groups 1–10, 16, 17. Service
  groups 11–15 are left out of the contrast.
- **Factory**: industry group (OCD231) 5 or 6 (manufacturing).
  **Office industries**: 10, 11, 12, 13, 15, 16, 21.
- **Low income**: family income to poverty ratio (INDFMPIR) < 1.3.
  **High**: ≥ 3.5.
- Strata: cycle × sex × age band (20–34, 35–49, 50–64, 65 and over).
- Stratified AUC(A against B): probability that a person of A has a
  higher level than a person of B of the same stratum, pair-weighted over
  strata; strata with fewer than 10 in A or in B are left out. 0.5 = no
  difference.
- Intervals: 1,000 bootstraps of the survey's sampling units
  (cycle × SDMVSTRA × SDMVPSU), seed 2026.
- **Survey weights are not used.** The results describe the people
  examined, not the US population.

## 2. Controls

- K1 (the method sees a known occupational exposure): lead, manual
  against office, AUC ≥ 0.55, lower bound > 0.5.
- K2: lead, low against high income, AUC > 0.5, lower bound > 0.5.
- K3: group labels shuffled within strata (manual/office, lead):
  AUC between 0.47 and 0.53.
- K4: at least 300 people in each group for each contrast used; a
  contrast with fewer is UNINFORMATIVE alone.
- Self-test of the stratified AUC and of the bootstrap on synthetic data.

## 3. Predictions

- W1 (the owner's hypothesis, work): manual against office, AUC > 0.5
  with lower bound > 0.5 for at least two of the five disruptors
  (bisphenol A, MnBP, DEHP metabolite, PFOS, PFOA).
- W2: the same for factory against office industries.
- S1 (income): low against high, AUC > 0.5 with lower bound > 0.5 for
  bisphenol A and for MnBP.
- S2 (opposite direction expected): PFOS and PFOA are higher in the
  **high** income group (AUC < 0.5, upper bound < 0.5).

Descriptive, tier X, no prediction: each occupation group against all
others; education; **people who report a past cancer (MCQ220) against
the others**, for each exposure.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K1 or K3 fails | UNINFORMATIVE |
| W1 confirmed | in this sample, manual workers carry more of at least two disruptors |
| W1 refuted, S1 confirmed | exposure follows income but not manual work |
| S1 and S2 both confirmed | there is no single social direction: it depends on the chemical |
| W1, W2, S1 refuted | no social or occupational gradient seen for these chemicals |

One run of `sim/exposure_work_income.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Nothing causal, and nothing about cancer. The cancer line is
  descriptive only: the exposure is measured **after** the diagnosis,
  one urine or blood sample, in survivors. It cannot show that an
  exposure preceded a cancer.
- A single urine sample reflects the last day or two for bisphenol A and
  phthalates.
- Occupation groups are broad; "production" is not "exposed to a
  chemical". Diet, housing, smoking and consumer products differ with
  income and work and are not separated here.
- United States, 2005–2014. Not France.
- Nothing about epigenetics: the survey has no methylation data in these
  files.

Kill criterion: three hours.
