# Pre-registration — E27, specificity: does each factor of the statistical model go with death from cancer only, or with other deaths too?

**Registered 2026-11-22, before any factor below was set against a
cause of death other than cancer.** Loop iteration 53. Written
by a language model; not reviewed by a human. Rank 1 of
`docs/PLAN-BOUCLE-DUAL.md`. Script: `sim/specificity.py`; log:
`results/specificity_log.txt`.

This test touches the statistical model S only. The cell model M is
not used and not changed. The test can show that a factor is **not
specific** to death from cancer. It cannot show that a factor causes
cancer.

## 0. What has been seen

- **Literature (tier L).** Lipsitch, Tchetgen Tchetgen and Cohen 2010,
  "Negative Controls", Epidemiology (doi 10.1097/EDE.0b013e3181d61eeb;
  title, journal and year checked on Crossref today; content from the
  abstract only): a negative-control outcome is one the exposure
  cannot cause; an association with it marks confounding or bias.
  Schuemie et al. 2018, "Empirical confidence interval calibration for
  population-level effect estimation studies in observational
  healthcare data", PNAS (doi 10.1073/pnas.1708282114; title, journal
  and year checked on Crossref today; the statement that one control
  cannot calibrate an interval is **from memory, unverified**).
- **The cause-of-death field, read today in the official source.** The
  NCHS read-in program for the public-use linked mortality files with
  follow-up to 31 December 2019 (dated May 2022,
  https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/R_ReadInProgramAllSurveys.R)
  gives, for NHANES: SEQN columns 1–6, ELIGSTAT 15, MORTSTAT 16,
  UCOD_LEADING 17–19, PERMTH_EXM 46–48; and for UCOD_LEADING:
  1 diseases of heart (I00–I09, I11, I13, I20–I51); 2 malignant
  neoplasms (C00–C97); 3 chronic lower respiratory diseases (J40–J47);
  4 accidents (unintentional injuries) (V01–X59, Y85–Y86);
  5 cerebrovascular diseases (I60–I69); 6 Alzheimer's disease (G30);
  7 diabetes mellitus (E10–E14); 8 influenza and pneumonia (J09–J18);
  9 nephritis, nephrotic syndrome and nephrosis (N00–N07, N17–N19,
  N25–N27); 10 all other causes (residual); missing = "ineligible,
  under age 18, assumed alive, or no cause of death data available".
  These columns are the ones `sim/pooled_risk_factors.py` already
  reads. The public file therefore has ten cause groups, not nine.
- **A fact about the file.** The NCHS page
  https://www.cdc.gov/nchs/data-linkage/mortality-public.htm states:
  "For certain records, the follow-up time or underlying cause of
  death were substituted with synthetic values." (Read today through
  an automated page fetch; the page refused a plain request, HTTP
  403. Which records, and how many, is not stated there.)
- **Our data, counts only.** Seen in the draft: 82,091 records in the
  eight linked files 1999–2014 and the raw numbers of deaths by cause
  group over all waves. Seen today, by running the loader of this
  script on the 1999–2004 files alone and printing counts: 11,490
  adults, 569 cancer deaths, g = 0.088 per year (as E26); 183,432
  person-years; 2,801 deaths: heart 779, cancer 569, chronic lower
  respiratory 149, accidents 101, cerebrovascular 159, Alzheimer 114,
  diabetes 114, influenza and pneumonia 60, kidney 72, residual 684,
  no cause given 0. Non-missing values: income ratio 10,540; lactate
  dehydrogenase 11,486; all other factors 11,490. 38 data files were
  opened, none of the 2005–2014 waves. **No death was tabulated
  against any factor, and no coefficient on a cause other than cancer
  was computed.**
- **Known from earlier tests.** E26 (`results/dual_model_log.txt`):
  the twelve coefficients of S on death from cancer, fitted on these
  11,490 people (seen). E9, E18, E23: which factors pass their bar on
  cancer death (seen). E19-B2 used a negative-control exposure; no
  test has used another cause of death (E19-B2 checked in
  `protocol/PREREG-E19-weight-history-prostate.md`; "no test" is from
  the draft and a search of `sim/` for the cause field, where only
  code 2 is used).

## 1. Harness (fixed)

**Sample.** The adults of E26 examined in 1999–2004 (its fitting
waves), built by the same code (`e23.base`) after the 2005–2014 waves
are taken out of the list of waves: no file of those waves is opened,
for exposure or for death. Unweighted; corrected sample of E21.

**Model.** The Poisson layer of `cellmodel/dual.py`, exactly the S of
E26: one-year intervals since the examination; level; restricted cubic
spline of attained age (knots 45, 60, 70, 80); sex; former smoker;
current smoker; tobacco dose; years smoked; inflammation composite;
two indicators of time since the examination (under 1 year; 1 to 5
years). It is refitted once per outcome. A death from another cause
ends the follow-up without an event (cause-specific rate).

**Outcomes.**
- **C** death from cancer (code 2), the target.
- **O1** death from any other cause (codes 1, 3 to 10, and a death
  with no cause given), the main comparison.
- **O2** death from accidents (code 4), secondary.
- **O3** death from chronic lower respiratory disease (code 3),
  positive control for tobacco.

**Factors, fixed order.** Each is divided by its standard deviation
among the 11,490 people. Coefficients are logarithms of the rate
ratio per standard deviation.

| | Factor | How it enters |
|---|---|---|
| F1 | current smoker | term of S (joint model) |
| F2 | former smoker | term of S (joint model) |
| F3 | years smoked | term of S (joint model) |
| F4 | inflammation composite (white cells, red cell width, albumin) | term of S (joint model) |
| F5 | income-to-poverty ratio | added to S, people with the value |
| F6 | red cell distribution width | in place of the composite |
| F7 | albumin | in place of the composite |
| F8 | lactate dehydrogenase (log, as in E23) | added to S, people with the value |
| F9 | waist | added to S |
| F10 | tobacco dose (log of 1 + blood cadmium over the never-smokers' median) | term of S (joint model) |
| T | tobacco score = 0.011 × former + 0.172 × current + 0.445 × dose + 0.111 × years smoked per 10 (the E26 weights) | in place of the four tobacco terms |

T is not an eleventh factor: it sums up F1, F2, F3 and F10, which are
strongly tied to one another and poorly told apart one by one.

**Metric (one number per factor):** Delta = coefficient on C −
coefficient on O1. Intervals: the people are resampled with
replacement 500 times (seed 27); 2.5th and 97.5th percentiles; the
standard error of Delta is the standard deviation over the resamples.
The standard deviations of the factors and the weights of T are not
recomputed in a resample.

**Declared before any fit — is "the factor cannot cause the
comparison death" credible?**

| Factor | For O1 (all other deaths) | For O2 (accidents) |
|---|---|---|
| Tobacco (F1–F3, F10, T) | No: it goes with heart and lung deaths | Weak: fires, alcohol |
| Income (F5) | No | No: work, housing, driving |
| Red cell width, albumin, composite (F4, F6, F7) | No: markers of general illness | No: frailty goes with falls |
| Lactate dehydrogenase, waist (F8, F9) | No or unknown | Plausible but unproven |

Consequence, stated now: **no factor has a valid negative-control
outcome in this file.** The result is a specificity profile, not a
causal test.

## 2. Labels and predictions

One ordered rule per factor, first match wins. b_C, b_O are the
coefficients on C and on the comparison outcome.

1. **UNINFORMATIVE** if the half-width of the interval of b_O exceeds
   |b_C|, or if the power to see a Delta equal to b_C is below 0.80,
   that is |b_C| < 2.80 × standard error of Delta (two-sided 5 %).
2. **SHARED** if the interval of b_O excludes 0 with the sign of b_C,
   and either the interval of Delta includes 0 or |b_O| ≥ |b_C|.
3. **STRONGER FOR CANCER** if the interval of Delta excludes 0 and
   |b_C| > |b_O|.
4. **NOT SHOWN TO BE SHARED** otherwise.

No label "specific" exists. A label says nothing about cause.

**Plain reading (the simple competitor):** a factor "passes" if the
interval of b_C excludes 0.

Verdicts (comparison O1 unless said):

- **S1** income (F5) is labelled SHARED. Predicted CONFIRMED.
- **S2** red cell width (F6) and albumin (F7) are both labelled
  SHARED. Predicted CONFIRMED or UNINFORMATIVE.
- **S3** the tobacco score (T) is labelled SHARED. Predicted
  CONFIRMED, weakly. This calibrates the label: tobacco does go with
  other deaths, so SHARED cannot be read as "not a cause".
- **S4 — the gate; the one verdict counted by the loop.** At least
  one of the ten factors F1–F10 passes the plain reading and is
  labelled SHARED: the test then changes what the plain reading says.
  CONFIRMED if so; UNINFORMATIVE if no factor that passes the plain
  reading has a label other than UNINFORMATIVE; REFUTED otherwise.
  Predicted CONFIRMED, weakly.
- **S5** against O2 (accidents, rule above with O2 in place of O1) at
  least one of F1–F10 is not UNINFORMATIVE. CONFIRMED if so, REFUTED
  if not. Predicted REFUTED (101 accident deaths).

For S1, S2, S3: CONFIRMED if every named factor is SHARED; REFUTED if
any is STRONGER FOR CANCER or NOT SHOWN TO BE SHARED; UNINFORMATIVE
otherwise.

Predicted labels, for the record: F5, F6, F7 SHARED; T SHARED; the
others UNINFORMATIVE.

**Under the rule of the loop** (`docs/PLAN-BOUCLE-DUAL.md`, section
3): the harness is fixed; the self-test comes first and binds (gate G,
section 5); the locked control is the people of 2005–2014, who are
not read; nothing can be KEPT, because a label is not a term: no
label enters M, and none is a gate for M. One run, no second run with
other settings.

**Read-outs without verdict:** every factor against O2 with resampled
intervals; every factor on O3; the main table with the first five
years of follow-up left out (the last two with model-based
intervals; labels there are read-outs); people, person-years and
deaths per outcome; the share of deaths in each cause group; the
ratio of the resampled to the model-based standard error of Delta.

**Not part of this test:** a table of published Mendelian-
randomisation estimates.

## 3. Null loops

The cause codes are permuted among the dead, 200 times, and the whole
labelling is replayed. In a null loop the intervals are model-based
(Poisson information; the two cause-specific fits taken as
independent), because 200 × 500 refits cannot be run on one core.
Reported: for each factor, the number of loops labelled STRONGER FOR
CANCER; the share of loops with any such label. Safeguard **K4**: no
factor is so labelled in more than 18 of 200 loops (the 99th
percentile of a count at a rate of 5 %).

## 4. Limits stated beforehand

No cause can be shown: a comparison outcome detects a shared
association; it does not remove confounding, and here no comparison
outcome is a valid negative control. Deaths, not diagnoses. Ten cause
groups, no organ. Some causes of death and follow-up times in the
public file are synthetic, which weakens every cause-specific contrast
by an unknown amount. One measurement on one day. Death from cancer
and death from another cause compete: a factor that goes with early
death from another cause lowers the number of people at risk of
cancer death. "Any other cause" mixes causes that tobacco, income or
illness touch very differently; a SHARED label is an average over
them. The weights of T were fitted on cancer death in these same
people, which favours cancer a little in Delta for T. F6 and F7 are
parts of F4: the three labels are not three findings. F1, F2, F3 and
F10 are read from one joint model and are strongly tied; each alone
is expected to be UNINFORMATIVE. The null loops use model-based
intervals, the labels use resampled ones; their ratio is printed.
K4 bounds the false label factor by factor, not over the table: in
the simulated null loops of the self-test, at least one of the eleven
rows was labelled STRONGER FOR CANCER in 5 % to 20 % of loops. One
such label in the real table is therefore weak evidence.
The labels come from the 1999–2004 people only and **must not be used
to decide which covariate may enter the cell model**: that would need
a separate registered test with the 2005–2014 people still unread.
Ten factors chosen by a language model from earlier tests. Five
verdict lines are printed where the plan budgets about one per test;
S4 is the one to count. Nothing here bears on prevention, diagnosis
or treatment.

## 5. Safeguards

- `--selftest` on simulated people of the real sizes (11,490 people;
  569, 2,232, 101 and 149 deaths for C, O1, O2, O3): a planted factor
  acting on cancer and on other deaths is labelled SHARED; a planted
  cancer-only factor is labelled STRONGER FOR CANCER and its Delta is
  recovered; a factor with no effect is UNINFORMATIVE or NOT SHOWN TO
  BE SHARED; a world whose cause codes carry nothing fails K3 and
  prints no verdict; a null world is not flagged. Every line printed
  in the real run comes from a function exercised in the self-test.
- **G — power gate, binding, read in the self-test before the real
  run.** At the real sizes a cancer-only factor of 0.25 per standard
  deviation (under the 0.293 of the composite in E26) must be labelled
  STRONGER FOR CANCER in at least 80 % of simulated worlds. If not,
  E27 is UNINFORMATIVE and the real data are not read. The shares for
  0.15, 0.25 and 0.40, against O1 and against O2, are printed.
  **Read in the self-test of 2026-11-22 (40 simulated worlds per
  configuration, model-based intervals): G passes.** Against O1 the
  label is given in 78 %, 100 % and 100 % of worlds for 0.15, 0.25 and
  0.40; a factor of 0.25 on all causes but accidents is labelled
  SHARED in 93 % and 95 % of worlds; a shared or absent effect is
  labelled STRONGER FOR CANCER in at most 7 % of worlds. Against O2
  (accidents) a factor is other than UNINFORMATIVE in 0 %, 5 % and
  100 % of worlds: below about 0.40 per standard deviation the
  accident comparison cannot answer.
- **K1** the E21 zero-fix flag is set; 11,490 people and 569 cancer
  deaths; g = 0.088 per year; the cancer deaths of the cause field are
  those of E26, person by person; no file of the 2005–2014 waves was
  opened (checked by an audit of every file opened).
- **K2** the twelve coefficients of S on cancer death reproduce those
  printed by E26, each within 0.0006.
- **K3** positive control of the cause field: the tobacco score has a
  larger coefficient on O3 than on the deaths that are neither cancer
  nor O3, and the 95 % model-based interval of the difference is
  above 0. Otherwise the cause field is not doing its job.
- **K4** above. **K5** the real numbers of deaths for C and O1 are at
  least 90 % of those given to the simulated people, so that the power
  of the self-test applies.
- If K1, K2, K3 or K5 fails, the script prints "E27: UNINFORMATIVE"
  and fits nothing against O1 or O2. If K4 fails it prints the
  coefficients without labels, then "E27: UNINFORMATIVE". No verdict
  line in either case.
- If the run stops on an error, the lines printed so far are written
  to the log with a line saying so, and no verdict is printed.
- One run, one core, about 1.5 hours of processor time (loading and
  the cell-model fit of the base sample took 15 minutes when counted
  today; then 200 null loops and 500 resamples). The log is not
  edited.
  No clinical statement. Tier C; literature tier L. Downloaded files
  are not redistributed.

## 6. Corrections made to the draft (`docs/brouillons/DRAFT-PREREG-specificity.md`)

1. **Cause codes.** Read in the official program and quoted (section
   0). Code 4 is accidents and code 3 chronic lower respiratory
   diseases, as the draft supposed. There are ten groups, not nine.
2. **F10 was a duplicate.** The draft added "blood cadmium" as a tenth
   factor. In this harness the tobacco dose of S **is** blood cadmium
   (`e23.base`: log of 1 + cadmium over the never-smokers' median).
   Added again it would be collinear. F10 is the dose term itself.
3. **"Added one at a time" could not hold for all ten.** F1–F4 and F10
   are already in S: they are read from the joint model. F6 and F7 are
   two of the three parts of the composite: they take its place. Only
   F5, F8 and F9 are added.
4. **The label rule was wrong in one case.** As drafted, a factor
   going more strongly with other deaths than with cancer (Delta
   interval excluding 0, |b_O| > |b_C|) fell to "NOT SHOWN TO BE
   SHARED". It is now SHARED (rule 2).
5. **Rule 1 could not be computed as drafted.** "The self-test power
   to see a Delta equal to b_C" needs b_C, which the self-test does not
   have. The power is now computed in the run from the standard error
   of Delta (|b_C| < 2.80 standard errors), and the self-test carries a
   separate binding gate G at a fixed effect.
6. **S3 and K3 moved from "years smoked" to the tobacco score.** With
   four tied tobacco terms in the model, years smoked alone cannot
   stand for tobacco. K3 now compares O3 with the other non-cancer
   deaths (not with C, the target) and asks for an interval above 0.
7. **S4 made exact** (plain reading defined; three outcomes defined).
8. **K4.** Model-based intervals in the null loops (cost); the bar "at
   most 5 %" is given its sampling margin (18 of 200), otherwise a
   true rate of 5 % would fail the safeguard about four times in ten.
9. **K1 and K2 made exact; K5 added.** The 2005–2014 files are not
   opened at all, so the observed/expected of E21 on those waves is
   not recomputed here.
10. **Counts.** The draft expected about 80 accident deaths; the count
    is 101. Deaths with no cause given count in O1; there are none.
11. Schuemie 2018 is now verified for its existence; its content is
    still from memory. The synthetic-values sentence was re-read.

## 7. Changes made by the audit (2026-11-22, before the real run)

No registered rule, bar, factor or order was changed.

1. The script now writes the log even if the run stops on an error
   (last bullet but one of section 5). Before, an error left no log.
2. The self-test has four more checks, all on simulated or hand-made
   numbers: the label rule is given the right intervals by the two
   functions that call it; every branch of S1 to S5 on hand-made
   tables; the stop after a failed K1; the stop after a failed K4
   (coefficients printed, labels withheld, no verdict). The last two
   paths were not reached by the self-test before.
3. The simulated worlds and the power read for gate G are unchanged:
   the new checks come after them in the self-test.
4. Still open: the words "Loop iteration 53" at the top are a
   placeholder; the number must be written in before registration.
