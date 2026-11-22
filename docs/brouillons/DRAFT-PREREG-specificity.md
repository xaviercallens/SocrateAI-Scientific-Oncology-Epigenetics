# DRAFT — not registered

# Pre-registration (draft) — is each factor of the statistical model specific to death from cancer, or does it go with other deaths too?

**Draft of 2026-11-22. Not registered, not committed, no code written,
nothing run on an outcome.** Written by a language model from a
proposal and a sceptical review; not reviewed by a human. No test
number is assigned: the owner decides.

This test touches the statistical model S only. The cell model M is
not used and not changed. It can detect that a factor is **not
specific** to cancer death. It cannot show that a factor causes
cancer.

## 0. What has been seen

- **Literature (tier L), abstracts or titles only.** Lipsitch et al.
  2010 (doi 10.1097/EDE.0b013e3181d61eeb): a negative-control outcome
  is one the exposure cannot cause; an association with it marks
  confounding or bias. Schuemie et al. 2018 (doi
  10.1073/pnas.1708282114; not verified): one control cannot calibrate
  intervals; many are needed.
- **Our data.** Seen: the number of records in the eight linked
  mortality files 1999–2014 (82,091) and the raw number of deaths by
  leading-cause field (001 = 2,306; 002 = 1,911; 003 = 484; 004 = 290;
  005 = 519; 006 = 333; 007 = 325; 008 = 203; 009 = 217; 010 = 2,238).
  Among adults aged 20 or more at examination: 275 deaths with code
  004, of which 123 were aged 65 or more at examination; 1,907 with
  code 002. **No death count was tabulated by any exposure.**
- **Known from earlier tests.** E26: 31,275 adults, 1,035 cancer
  deaths; 11,490 examined in 1999–2004 with 569 cancer deaths; the
  coefficients of S on cancer death (seen). E9, E18, E23: which
  factors pass the bar on cancer death (seen). E19-B2 used a
  negative-control exposure; no test has used another cause of death.
- **Not verified, to do before registration.** The meaning of codes
  other than 002 (002 = malignant neoplasm is confirmed in
  `sim/pooled_risk_factors.py`; 004 = accidents is from memory). The
  NCHS code list must be read and quoted here.
- **A fact about the file.** The NCHS page states: "For certain
  records, the follow-up time or underlying cause of death were
  substituted with synthetic values"
  (https://www.cdc.gov/nchs/data-linkage/mortality-public.htm).

## 1. Harness (fixed)

Sample: the adults of E26 examined in **1999–2004 only** (the fitting
waves of E26). The people examined in 2005–2014 are not read in this
test, for any cause of death. Unweighted, corrected sample of E21.

Model: the Poisson layer of `cellmodel/dual.py` (one-year intervals,
age spline, sex, time since examination, the tobacco terms of E26),
refitted once per outcome, deaths from other causes censored.

Outcomes:
- **C** death from cancer (code 002), the target.
- **O1** death from any other cause, the main comparison.
- **O2** death from accidents (code to be confirmed), secondary.
- **O3** death from chronic lower respiratory disease (code to be
  confirmed), positive control for tobacco.

Factors, fixed order, one at a time, each per standard deviation and
added to the model above: F1 current smoking, F2 former smoking,
F3 years smoked, F4 inflammation composite, F5 income ratio, F6 red
cell distribution width, F7 albumin, F8 lactate dehydrogenase,
F9 waist, F10 blood cadmium.

**Metric:** Delta = beta_C − beta_O1 per standard deviation, with a
person-bootstrap interval (500 resamples, 2.5th and 97.5th
percentiles).

**Declared before any fit — is "the factor cannot cause the
comparison death" credible?**

| Factor | For O1 (all other deaths) | For O2 (accidents) |
|---|---|---|
| Tobacco (F1–F3) | No: it causes heart and lung deaths | Weak: fires, alcohol |
| Income (F5) | No | No: work, housing, driving |
| Red cell width, albumin (F6, F7) | No: markers of general illness | No: frailty causes falls |
| Inflammation, LDH, waist, cadmium | No or unknown | Plausible but unproven |

Consequence, stated now: **no factor has a valid negative-control
outcome in this file.** The result is a specificity profile, not a
causal test.

## 2. Labels and predictions

One ordered rule per factor, first match wins:

1. **UNINFORMATIVE** if the half-width of the interval of beta_O1
   exceeds |beta_C|, or if the self-test power (section 5) to see a
   Delta equal to beta_C is below 0.8.
2. **SHARED** if the interval of beta_O1 excludes 0 with the sign of
   beta_C and the interval of Delta includes 0.
3. **STRONGER FOR CANCER** if the interval of Delta excludes 0 and
   |beta_C| > |beta_O1|.
4. **NOT SHOWN TO BE SHARED** otherwise.

No label "specific" exists.

Verdicts:

- **S1** income (F5) is SHARED. Predicted CONFIRMED.
- **S2** red cell width (F6) and albumin (F7) are both SHARED.
  Predicted CONFIRMED or UNINFORMATIVE.
- **S3** years smoked (F3) is SHARED on O1. Predicted CONFIRMED. This
  is the calibration of the label itself: tobacco does cause other
  deaths, so SHARED cannot be read as "not a cause".
- **S4** the gate: at least one of the ten factors gets a label that
  the plain reading (coefficient on cancer death passes its bar) would
  not have given. Predicted CONFIRMED, weakly.
- **S5** on O2 (accidents) at least one factor is not UNINFORMATIVE.
  Predicted REFUTED: about 80 accident deaths are expected in these
  waves (150 over all waves at the retention of E26).

**Read-outs without verdict:** every factor on O2 and O3 with
intervals; the same with the first five years of follow-up removed;
numbers of people and deaths per outcome; the share of deaths in each
cause group.

**Not part of this test:** a table of published Mendelian-
randomisation estimates. If made, it is a reading list with a
selection rule fixed before the search (one query per factor, first
study of overall or lung cancer, full text read), and is not a result.

## 3. Null loops

The cause labels are permuted among the dead of the development waves,
200 times, and the whole labelling is replayed. Reported: the share of
null loops in which any factor is labelled STRONGER FOR CANCER.
Safeguard **K4**: at most 5 % of null loops do so for a given factor.

## 4. Limits stated beforehand

No cause can be shown: a comparison outcome detects a shared
association, it does not remove confounding, and here no comparison
outcome is a valid negative control. Deaths, not diagnoses. Nine
cause groups, no organ. Some causes of death in the public file are
synthetic, which weakens every cause-specific contrast by an unknown
amount. One measurement on one day. Death from cancer and death from
another cause compete: a factor that kills early by another cause
lowers the number at risk of cancer death. The labels come from the
development waves only, and **must not be used to decide which
covariate may enter the cell model**: that would need a separate
registered test with the 2005–2014 people still unread. Ten factors
chosen by a language model from earlier tests. Nothing here bears on
prevention, diagnosis or treatment.

## 5. Safeguards

- `--selftest` on simulated people of the real sizes: a planted
  frailty acting on both causes is labelled SHARED; a planted
  cancer-only effect is labelled STRONGER FOR CANCER; no effect gives
  UNINFORMATIVE or NOT SHOWN TO BE SHARED; the power to see
  Delta = 0.15, 0.25 and 0.40 is printed for O1 and O2 before the
  real run, and rule 1 uses it. Every printed line comes from a
  function exercised in the self-test.
- **K1** the E21 zero-fix flag is set and the base sample has 11,490
  people and 569 cancer deaths. **K2** the coefficients of S on
  cancer death reproduce those of E26 on the fitting waves. **K3**
  years smoked has a larger coefficient on O3 than on C; otherwise the
  cause field is not doing its job and every label is UNINFORMATIVE.
  **K4** above.
- One run, one core, after the long jobs have ended (estimated 2 to
  3 hours). The log is not edited. No clinical statement. Tier C;
  literature tier L. Downloaded files are not redistributed.
