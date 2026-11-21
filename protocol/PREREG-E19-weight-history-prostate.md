# Pre-registration — E19, weight in youth and greatest weight; the cell model on prostate cancer

**Registered 2026-11-21, before any of the quantities below was
computed.** Loop iteration 44. Written by a language model; not
reviewed by a human.

Request from the owner: add weight in youth and greatest weight; test
on the prostate, studied earlier.

## 0. What has been seen

- E18: waist at the examination is kept in the cell model (likelihood
  ratio 4.91, weak), and the data do not say on which cell property it
  acts, because it is measured once. Tobacco could be placed (E17)
  because its dates are known.
- E13: prostate cancer in a male relative goes with one's own prostate
  cancer (odds ratio 1.96, 1.36–2.72; men aged 40 or more, 2003–2008).
- For this registration, only column names and counts of answers were
  read: weight at 25 (WHD120), greatest weight (WHD140), age when
  heaviest (WHQ150, absent in 1999–2000), measured height; 655 men
  report a prostate cancer, 654 with the age at diagnosis (MCQ240U).
  No weight answer was read against an outcome.

## 1. Part A — a duration of obesity in the cell model (death from cancer)

**Weight history.** Body-mass index (BMI) at 25 and at its greatest,
from the reported weights and the height measured at the examination;
BMI measured at the examination. A line is drawn through (25, BMI at
25), (age when heaviest, greatest BMI), (age at examination, measured
BMI). If the age when heaviest is unknown: the age at examination when
the measured weight is within 3 % of the greatest, otherwise half-way
between 25 and the examination. Reported weights outside 50–700 pounds
are missing. The greatest BMI is at least the other two.

**Obesity period**: from the first age at which the line reaches 30
(age 20 if BMI at 25 is already 30 or more) to the age at which it
falls below 30 after its greatest (never, if the measured BMI is 30 or
more). People aged 27 or more, with the three weights known, in the
sample of E14–E18.

**Models**, fitted on waves 1999–2004. Base: the cell model of E17
(smoking on clonal growth; cadmium and inflammation on initiation),
refitted on this sample.

- O-r, O-g, O-ρ: during the obesity period, initiation, clonal growth
  or conversion is multiplied by e^a (as smoking in E17).
- Y-r, Y-g, Y-ρ: BMI at 25 (standardised within sex) as a lifelong
  factor on one site.

**Rule.** A term is kept on its best site if its likelihood ratio
against the base exceeds 5.73 (chi-square, 1 degree of freedom, 0.05/3,
because three sites are tried: the correction missing in E18) and
a > 0. A site is called decisive at a lead of 2 units of
log-likelihood. The evolved model has the kept terms together.

Predictions:

- A1: the obesity period is kept. **Expected to fail** (waist passed
  only at 4.91 without correction).
- A2: if kept, clonal growth is its best site (promotion, as the
  literature on obesity suggests). Expected not decisive.
- A3: BMI at 25 is kept. **Expected to fail.**
- A4: the base model plus waist at the examination (E18), on this
  sample: likelihood ratio above 3.84 (does E18 hold on this sample).
- If anything is kept: A5, observed/expected on 2005–2014 between 0.90
  and 1.10 with the interval containing 1; A6, log-likelihood on
  2005–2014 above that of the base plus waist (lower bound above 0);
  **expected to fail**.
- Reported without prediction: share of people with an obesity period,
  its median length; observed/expected of the base model by length of
  obesity (none, under 10 years, 10 to 25, 25 or more) on 2005–2014.

## 2. Part B — the cell model on prostate cancer (diagnosis told by the man)

**Data.** Men aged 20 or more, all eight waves, with a known answer to
"ever told you had cancer". Event: prostate cancer, at the age of
diagnosis told. Others are followed to their age at the examination.
Each man is followed **backwards**, from birth: only men alive and
examined are seen, so men who died of anything before are missing.
This is a retrospective reading, not a follow-up.

**Model.** The same three cell numbers (r, g, ρ), lag 5 years, no entry
effect, fitted on waves 1999–2006 and read on 2007–2014.

Predictions:

- B1: the fitted model reproduces the number of men with a prostate
  cancer in 2007–2014: observed/expected between 0.80 and 1.25. (Wide:
  screening by PSA changed over these years.)
- B2 (negative control): smoking on clonal growth is **not** supported
  for prostate cancer (likelihood ratio under 3.84), while it was at
  33.5 for death from all cancers.
- B3: BMI at 25 as a lifelong factor: not supported on any site (under
  5.73). Weight at the examination is not used: for the men with a
  cancer it is measured after the diagnosis.
- B4 (heredity; men aged 40 or more asked in 2003–2008; the three cell
  numbers held fixed, a level and one coefficient fitted): prostate
  cancer in a male relative is supported on initiation (likelihood
  ratio above 3.84, a > 0), as Knudson's reading suggests. The same on
  clonal growth and conversion is printed; a site is decisive at 2
  units. **Expected: supported, site not decisive.**
- Reported without prediction (tier X): g for prostate against 0.087
  for all cancers; the rate ratio for a family history at 55, 65, 75
  under each site.

## 3. Controls

- K1: self-test on synthetic lives: (a) with no obesity period the new
  code gives the same likelihood as the E17 code; (b) an obesity period
  planted on clonal growth (a = 0.25) is recovered within 0.12 and fits
  better on g than on r; (c) in the backwards design, a planted
  hereditary factor on initiation (0.7) is recovered within 0.2.
- K2: on the Part A sample the base model has g within 0.015 of 0.087.
  If not, Part A is UNINFORMATIVE.
- K3: at least 400 cancer deaths in each period in Part A; at least 200
  prostate cancers in the fitting waves in Part B. If not, that part is
  UNINFORMATIVE.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A1 confirmed | a duration of obesity enters the cell model; A2 says whether its site is told; A6 whether it predicts better |
| A1 refuted | reported weights do not make obesity placeable; waist at the examination stays (or not: A4) |
| B1 and B4 confirmed | the cell model carries over to one organ, and heredity is seen in it |
| B2 refuted | the negative control fails: the tobacco result of E17 is less specific than read |

One run of `sim/cell_weight_prostate.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.
All rates per year.

## 5. What a pass would not mean

- Weights at 25 and greatest weights are told from memory, decades
  later; heavier people under-report. The obesity period is drawn from
  three points.
- Part B: a diagnosis told by the man, not a registry; found by
  screening or not; men who died are missing; a man with a cancer may
  know his family's cancers better. An association there is not
  incidence, and not a cause.
- A site with the highest likelihood is not a mechanism shown. Nothing
  was measured in cells. Nothing for a person; nothing about children.
  United States, unweighted. Later waves read for the seventh time
  (Part A). Nothing here is advice.

Kill criterion: four hours.
