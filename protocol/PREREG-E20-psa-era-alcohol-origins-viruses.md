# Pre-registration — E20, the screening era in the prostate model; alcohol, origins, viruses

**Registered 2026-11-21, before any of the quantities below was
computed.** Loop iteration 45. Written by a language model; not
reviewed by a human.

Request from the owner: take into account that screening by PSA changed
over the years; propose other leads: alcohol, origins, viruses such as
the papillomavirus, and others.

## 0. What has been seen, and what the literature says

- E19: the cell model of prostate cancer (diagnoses told by the men),
  fitted on 1999–2006, expects 258.9 men with the disease in 2007–2014
  and 342 are seen (1.32, 1.19–1.46); in the fitting waves themselves
  the men examined under 70 are under-predicted (66 against 39.5) and
  those of 80 or more over-predicted (104 against 137.5). Heredity is
  supported (likelihood ratio 11.25 on initiation).
- For this registration only column names were read in the new files
  (alcohol questionnaire, hepatitis B and C, HPV serology) and in the
  demographic files (ethnic group as recorded by the survey, country of
  birth). No answer was read against an outcome.
- Literature (abstracts only, tier L): alcohol is causally linked to
  several cancers, about 4 % of new cancers worldwide in 2020 (Rumgay
  et al. 2021, doi 10.1016/S1470-2045(21)00279-5); infections account
  for about 12 % of cancers worldwide, mostly Helicobacter pylori, HPV,
  hepatitis B and C and EBV (Rumgay et al. 2026, doi
  10.1016/S1470-2045(26)00307-4). That the PSA test spread in the
  United States around 1990 is stated from general knowledge, without a
  source read here (tier X).

## 1. Part A — the screening era in the prostate model

Same men and same design as E19 Part B (read backwards from birth).
The calendar year of each age is known (year of examination minus age;
year of examination = middle of the two-year wave).

**Model.** A cell model cannot know that a cancer is looked for. One
number is added outside the cells: from **1990** on, the rate of
*diagnosis* is multiplied by M (detection). Before 1990 the rate is the
cell model's. Four numbers (r, g, ρ, M), fitted on waves 1999–2006.
The year 1990 is fixed here and not tuned.

- A1: M > 1, likelihood ratio above 3.84 against the E19 model.
- A2 (back-test): men with a prostate cancer in 2007–2014,
  observed/expected between 0.80 and 1.25, computed at the age at the
  examination.
- A3: in 2007–2014, in each band of age at the examination (under 60,
  60–69, 70–79, 80 or more) with at least 20 expected, the ratio lies
  between 0.67 and 1.50. **Expected to fail** in at least one band: the
  recommendation against routine PSA testing came during these waves
  and cannot be learnt from 1999–2006.
- A4: heredity (men aged 40 or more asked in 2003–2008; the four
  numbers held fixed; a level and one coefficient) stays supported on
  initiation (likelihood ratio above 3.84, a > 0).
- A5: ethnic group as recorded by the survey (five groups, non-Hispanic
  white as reference; four coefficients on the rate; all waves):
  likelihood ratio above 9.49 (4 degrees of freedom). Expected
  confirmed, with a higher rate among non-Hispanic Black men.
- Reported without prediction (tier X): g and the clone doubling time
  with the era term, against 0.227 and 3.1 years without it.

## 2. Part B — other leads, death from cancer, in the cell model

People and model of E17 (cell model with smoking on clonal growth,
cadmium and inflammation; numbers held fixed as fitted on 1999–2004).
For each lead, on all waves where it is measured, a level and the
coefficient(s) of the lead **on the rate** (initiation site: E18 showed
that a factor measured once cannot be placed) are fitted. This is not a
back-test.

| Lead | Measure | Prediction |
|---|---|---|
| Alcohol, lifetime | ever drank 5 or more a day almost daily (yes/no) | supported, a > 0 |
| Alcohol, now | drinks per week, log(1 + x), standardised | not supported (one question on the past year) |
| Hepatitis C | antibody or RNA positive | supported, a > 0 |
| Hepatitis B | core antibody positive (past infection) | not predicted |
| HPV 16 or 18 | antibody positive (2003–2010, ages 18–59) | UNINFORMATIVE (too few deaths) |
| Born outside the United States | yes/no | supported, a < 0 |
| Ethnic group as recorded | five groups, four coefficients | supported (likelihood ratio, 4 degrees of freedom) |

Bars, for seven leads: 7.24 for one coefficient (chi-square, 0.05/7),
14.1 for the four coefficients. A lead with fewer than 80 cancer deaths
among the people measured, or fewer than 10 among those positive (for a
yes/no lead), is UNINFORMATIVE. Uncorrected figures are printed.

- B1: at least one of the two alcohol measures passes.
- B2: hepatitis C passes.
- B3: country of birth or ethnic group passes.
- Each line of the table is printed with its own verdict.

**Other leads, listed and not tested here** (data exist in the survey
or elsewhere; each would need its own registration): Helicobacter
pylori (1999–2000 only), Epstein-Barr virus, HIV; reproductive history
and hormone treatments in women; diabetes and insulin; physical
activity; night work; aspirin and anti-inflammatory drugs; sun
exposure; radon and air pollution by place of residence (not public);
the PSA value itself (measured 2001–2010).

## 3. Controls

- K1: self-test on synthetic lives. (a) A planted detection factor
  M = 2 from 1990 is recovered within 0.25 on the log scale. (b) **The
  read-out is tested**: on those synthetic men the expected count
  computed at the age at the examination is within 5 % of the observed
  count. (c) A planted yes/no factor (0.5) and a planted five-group
  factor are recovered within 0.15 by the Part B fit, and a null
  factor has a likelihood ratio under 6.63.
- K2: Part A without M reproduces E19 (g 0.227, log-likelihood
  −1776.74); Part B base reproduces E17 (g 0.087, observed/expected
  0.946). If not, that part is UNINFORMATIVE.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A1 and A2 confirmed | a detection term outside the cells repairs the prostate model over time |
| A2 refuted | it does not: the change in screening after 2008 is not learnable from earlier years |
| B1, B2 or B3 confirmed | the lead is associated with cancer death at fixed age, sex, smoking history, cadmium and inflammation; not a cause shown |
| all of B refuted | none of these leads is visible in these data |

One run of `sim/cell_leads_model.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.
All rates per year.

## 5. What a pass would not mean

- **Origins.** Ethnic group is what the survey recorded from the
  person's own answer. A difference between groups reflects income,
  access to care, screening, exposures at work and at home, diet and
  discrimination as much as, or more than, biology; it says nothing
  about any person and is not a statement about genes.
- **Viruses.** An antibody shows a past contact, not when, nor whether
  the infection persisted. HPV serology misses most infections.
- **Alcohol.** Told by the person; heavy drinkers under-report; people
  who are ill stop drinking.
- **PSA.** M mixes screening, over-diagnosis and the survival of the
  men who are still there to answer.
- Nothing is a cause shown; nothing for a person; nothing about
  children. United States, unweighted. Nothing here is advice.

Kill criterion: four hours.
