# Pre-registration — E42, the low tail of the lymphocyte count and later death from cancer

**Registered 2026-11-23, before the lymphocyte count was set against any
death in this test.** Loop iteration 68. Written by a language model;
not reviewed by a human. Script: `sim/lymphopenia_tail.py`; log:
`results/lymphopenia_tail_log.txt`; power preflight:
`power_preflight.txt` (beside this file in the loop folder).
Origin: row E42 of `docs/PROPOSITIONS-MODELES.md`; the tail link of
R-pop (E38, line B2), the only lymphocyte link of R that survived.

This test can show that a low lymphocyte count **goes with** later death
from cancer in these people, at about the size of a published known
answer. It cannot show a cause. **Nothing here detects, screens or
predicts anything for a person.** A low count is common, has many
causes and is not a diagnosis.

## 0. What has been seen (this test is not blind)

**The known answer, read today on PubMed (abstract; PMC6957322 served
no full text).** Warny M, Helby J, Nordestgaard BG, Birgens H, Bojesen
SE. *Incidental lymphopenia and mortality: a prospective cohort study.*
CMAJ 2020;192(2):E25–E33. PMID 31932337, doi
[10.1503/cmaj.191024](https://doi.org/10.1503/cmaj.191024).
- Copenhagen General Population Study, 108,135 people, median age 68,
  median follow-up 9 years, 10,372 deaths; Cox regression,
  "multivariable adjusted" (the list of adjustments is not in the
  abstract and was not read).
- Three groups: under the 2.5th percentile, between the 2.5th and the
  97.5th, above the 97.5th. **Lymphopenia: a count under
  1.1 × 10⁹/L; reference range 1.1–3.7 × 10⁹/L.**
- Adjusted hazard ratios, lymphopenia against the reference range:
  **1.67 (1.42–1.97) for non-haematological cancers**; 2.79
  (1.82–4.28) haematological cancers; 1.63 (1.51–1.76) all causes;
  1.88 (1.61–2.20) cardiovascular; 1.88 (1.55–2.29) respiratory; 1.86
  (1.53–2.25) infectious; 1.50 (1.19–1.88) other causes. Above the
  reference range: 1.17 (1.04–1.31) for "increased mortality" (the
  abstract does not name the cause; read as all causes).
- These numbers match those transcribed in the pre-registration of
  E38 (section "Warny et al., CMAJ 2020;192:E25").

**Read in the logs of this programme (declared).**
- E37 (`results/biomarker_panel_log.txt`), the lymphocyte count alone
  in S as a straight line on the log scale, 1999–2004: −0.018
  [−0.101, +0.065] per SD, likelihood ratio 0.18. E37 did not read its
  locked control for this marker. E9 read the lymphocyte percentage on
  all waves (0.99, 0.93–1.05); E25 read the number on all waves in the
  cell model (−0.026, likelihood ratio 0.31). So the count, **as a
  straight line**, has been set against cancer death on every wave.
- **No log of this programme sets the indicator "under 1.1" against a
  death** (searched: the word "lymphopen" appears only in the E38 log
  and script, which use Warny's published numbers, not these people).
- E38 (`results/immune_known_answer_log.txt`): Γ specific, all cancer
  deaths 0.802 [0.761, 0.857]; deaths other than haematological 0.536
  [0.495, 0.591]; Γ generic 1.097 [1.058, 1.137]. W (Warny under the
  immune ceiling, SPECIFIC): deficit of E needed 1.250 [0.769, 1.804],
  UNINFORMATIVE. B1 (linear link) REFUTED: predicted −0.343 (specific)
  and −0.287 (generic) per SD. **B2 (tail link) SURVIVES: predicted
  −0.034 [−0.036, −0.028] (specific) and −0.030 [−0.040, −0.020]
  (generic) per SD**, inside E37's interval. The audit of E38 showed
  that B2 is fixed by Warny's interval and the algebra, not by data:
  consistency, not support.
- E26/E37: 31,275 adults, 1,035 cancer deaths (11,490 and 569 in
  1999–2004; 19,785 and 466 in 2005–2014). E27: 2,232 deaths from
  other causes in 1999–2004 (the only count of other deaths printed).

**Read today on the real files: the exposure only, no outcome (power
preflight, step 1).** The E37 loader was run; the cancer-death and
other-death columns were deleted from memory on the line after loading
and never saved; the real follow-up times (which end at any death) were
kept, as rule P0 allows. Read:
- 31,275 people, none without follow-up; a lymphocyte count and a red
  cell width for **31,167**; every count is on the 0.1 grid in every
  wave, so "under 1.1" means "1.0 or less" and "above 3.7" means "3.8
  or more".
- **809 adults under 1.1 (2.60 %)**: 294 in 1999–2004, 515 in
  2005–2014; by wave 94, 98, 102, 85, 124, 119, 132, 55. 738 above
  3.7. The 2.5th percentile of the count is 1.0 or 1.1 in every wave:
  Warny's cut-off is also near the 2.5th percentile here, although
  these people are younger (median age 46; 63 among the lymphopenic).
- Person-years: 8,214 among the lymphopenic, 376,577 in all.
- **No death of any cause was counted by lymphocyte group**, not even
  in total.
- `pooled_risk_factors.py` keeps only people never told they had
  cancer (`MCQ220 == 2`): prevalent cancer is already out.

## 1. Harness (fixed)

**Sample.** The base sample of E14–E18 after the correction of E21
(`ELENCHUS_ZERO_FIX=1`), built by `e23.base` through the loader of E37
(`biomarker_panel.load`), restricted to the 31,167 adults with a
lymphocyte count (`LBDLYMNO`) and a red cell width (`LBXRDW`, needed
for the positive control). Unweighted; public linked mortality to 2019.

**All waves together; no locked control.** Rule P0 decided it (section
4): split into 1999–2004 and 2005–2014 as in E37, and asking for p <
0.05 in each half, the power at Warny's ratio is **0.35**; pooled, it
passes the gate. The lock of the control waves protects against a look
that happened. For the indicator "under 1.1", no look happened on any
wave (section 0); for the straight line, every wave has been looked at.
So the split costs power and protects nothing that the pooling exposes.
Each half alone is printed as a read-out.

**Exposure, fixed from the paper.** `low` = count under 1.1 × 10⁹/L;
`high` = count above 3.7. Both enter the model, so that the contrast is
Warny's: lymphopenia against the range 1.1–3.7. The thresholds are not
NHANES percentiles: they are the published ones.

**Straight line (for P2).** z = the log count minus the mean of its
two-year wave, over the standard deviation of that wave, clipped at ±4:
**the scale of E37**, so that the line is the one E37 read.

**Model.** The Poisson layer of `cellmodel/dual.py`, as in E37:
one-year intervals since the examination; level; restricted cubic
spline of attained age (knots 45, 60, 70, 80); sex; former smoker;
current smoker; tobacco dose (blood cadmium); years smoked; two
indicators of time since the examination (under 1 year; 1 to 5 years);
**plus one period term** (examined in 2005–2014), because the waves are
pooled and E21 printed observed/expected 0.937 for the late waves. The
newton steps of E37 are kept; only the information matrix is computed
as W′W (W = X·√μ), four times faster; the self-test checks the
coefficients and the log-likelihood against `dual.poisson_fit`.

**Why this adjustment.** It is S of E26/E37: age, sex and four tobacco
terms are the confounders this programme measures best, and tobacco
raises the lymphocyte count and cancer death. **The inflammation
composite is out**: it is made of white cells (which hold the
lymphocytes), red cell width and albumin; adjusting for it adjusts for
part of the exposure. Warny's adjustments are not known here (abstract
only); they are likely wider. Not in the model: body weight, alcohol,
diabetes, kidney and liver disease, medicines, infections, income.

**Outcomes.** C: death from cancer (`UCOD_LEADING` 002). O: death from
any other cause (a death with code other than 002), cause-specific
(a death from the other cause ends follow-up without an event).
**C includes the haematological cancers**: the public file gives no
organ. Warny's 1.67 excludes them, and they have 2.79 there; if they
are about one tenth of cancer deaths (from memory, unverified), the
ratio on all cancer deaths would be a little above 1.67. The gates use
1.67: conservative.

## 2. Predictions and verdict rules

The models (each on all intervals of the 31,167 people unless said):
S + period + `high` (A); S + period + `low` + `high` (B);
S + period + z + `high` (C); S + period + z + `low` + `high` (D);
S + period + z (E). Likelihood ratios are two-sided chi-square; a
one-sided p in the registered direction is half the two-sided p if the
coefficient is positive, one minus half otherwise.

**Multiplicity.** P1 and P2 are a family of two: **Holm, one-sided in
Warny's direction, alpha 0.05.** P3 is a label, outside the family.

- **P1 — lymphopenia goes with later death from cancer at about
  Warny's size.** a₁ = coefficient of `low` in B; its likelihood ratio
  B against A. CONFIRMED if a₁ > 0, Holm rejects P1, and the upper 95 %
  limit of exp(a₁) is at least 1.42 (Warny's lower limit). REFUTED if
  that upper limit lies under 1.42: the ratio is smaller than the known
  answer, or there is none. UNINFORMATIVE otherwise, and if gate G1
  fails. *Predicted: CONFIRMED* (power 0.91 if Warny's ratio holds
  here; 0.51 at his lower limit 1.42; the people are younger and the
  adjustment shorter, so the guess is held weakly).
  A lower limit above 1.97 is still CONFIRMED; the log says so.
- **P2 — the excess sits in the low tail, not on a straight line (the
  tail link of R).** a₂ = coefficient of `low` in D; its likelihood
  ratio D against C. CONFIRMED if a₂ > 0 and Holm rejects P2. REFUTED
  if lymphopenia does not add to the line (two-sided p > 0.05 for a₂)
  **and** the line adds to the two cut-offs with a negative slope
  (coefficient of z in D below 0, likelihood ratio D against B above
  3.84). UNINFORMATIVE otherwise, and if gate G2 fails. *Predicted:
  CONFIRMED* if P1 is CONFIRMED (E37 saw no line; R's tail link
  predicts −0.03 per SD for the line, which this test cannot see).
- **P3 — specific to cancer death, or shared with other deaths.** The
  rule of E27 with model-based intervals (`specificity.rows_wald`):
  b_C = a₁, b_O = the coefficient of `low` in B fitted on O. CONFIRMED
  (the **specific** reading: immune control of tumours) if labelled
  STRONGER FOR CANCER; REFUTED (the **generic** reading: a marker of
  general ill health) if labelled SHARED; UNINFORMATIVE otherwise, and
  if gate G3 fails. *Predicted: UNINFORMATIVE by its gate* (section 4:
  0.59 in the preflight); the line is then a read-out. Warny's own
  numbers point to SHARED (other causes 1.50 to 1.88).

If a safeguard K1–K6 fails, the script prints "E42: UNINFORMATIVE"
and no verdict line. Three verdict lines at most. One run.

**What the verdicts may be read as.**
- P1 CONFIRMED: the known answer is found in these people, under this
  adjustment. It is an association. It does not separate immune
  control from frailty, from reverse causation (a hidden tumour, or
  its treatment, lowers the count; section 5) or from confounding.
- P1 REFUTED: no ratio as large as Warny's lower limit here. It would
  weigh against the tail link as calibrated on Warny (E38 B2), and so
  against the last lymphocyte link of R.
- P2 CONFIRMED with E37's null line: the count acts, if at all, in
  its low tail. That is what B2 said; it does not make R right, since
  frailty also concentrates in the tail.
- P3 SHARED would say lymphopenia marks general ill health at least as
  much as cancer (the generic reading). STRONGER FOR CANCER would favour
  the specific reading. Neither shows a cause.

**Read-outs without verdict, printed after the verdicts.** The line
alone (E) against E37's −0.018 and B2's interval [−0.040, −0.020]; P1's
model on 1999–2004 alone and on 2005–2014 alone; P1's model without the
first five years after the examination (the entry terms dropped);
the count in bands against 2.0–2.9 (under 1.1; 1.1–1.4; 1.5–1.9;
3.0–3.7; 3.8 or more); lymphopenia on death from any cause against
Warny's 1.63; R-pop's immune ceiling, rate ratio at most 1 + Γ (specific
1.80 [1.76, 1.86], generic 2.10 [2.06, 2.14], all cancer deaths, E_d =
0), against the lower 95 % limit of exp(a₁); the group above 3.7.

## 3. Null loops

Follow-up, cancer death and other death of each person, together, are
exchanged with those of another person of the same sex, ten-year age
band and wave, 200 times (seed 42, after the power worlds). The
exposure and the covariates stay with the person. Each time the three
rules are replayed (Holm included). **K4:** each verdict is CONFIRMED in
at most 18 of 200 loops (the 99th percentile of a count at a rate of
5 %), and the 95th percentile of P1's likelihood ratio is at most 3.84
+ 3. The exchange breaks the tobacco–outcome link inside a loop: the
loops test "no link at all given sex, age and wave".

## 4. Power (rule P0) and gates

**Preflight, done before this registration, on the real exposures
(`power_preflight.txt`).** The real people with their real count, age,
sex, tobacco, waves and real follow-up; **both causes of death
simulated**, never the real ones. The cancer rate has the shape of S
as printed by E26 (`results/dual_model_log.txt`), the composite term
set to 0; its level gives 1,035 × 31,167/31,275 = 1,031 cancer deaths;
other deaths have the same shape and 2,232/569 = 3.92 times as many
(E27; an assumption: real other deaths rise faster with age). Each
world: one-year intervals, cancer and other death competing, the first
ends follow-up; then the registered analysis.

**The gates are computed again in the run, by the same function, on
the same people, with the same seed, before any real outcome is
read**; the function is given the people without their outcome
columns (the self-test proves the numbers do not change if the
outcomes are removed or scrambled). The run should reproduce the
preflight numbers exactly; the gates bind on the run's numbers.

| World | Worlds | Gate |
|---|---|---|
| lymphopenia × 1.67 on cancer death, × 1.63 on other deaths ("shared") | 300 | **G1**: P1 CONFIRMED in ≥ 80 % ; **G2**: P2 CONFIRMED in ≥ 80 % ; SHARED share enters G3 |
| × 1.67 on cancer death, × 1 on other deaths ("specific") | 150 | STRONGER FOR CANCER share enters G3 |
| **G3** = the smaller of the two shares | | ≥ 80 % |
| nothing planted | 100 | read-out: P1 REFUTED share, any CONFIRMED |
| Warny's ratio stretched on a straight line, −0.287 per SD (E38 B1) | 60 | read-out: P2 REFUTED share |

1.63 for other deaths is Warny's all-cause ratio, standing for his
cause-specific ones (1.50–1.88).

**Numbers of the registered call (preflight, final design):**
seed 42, 18.5 minutes; mean simulated deaths 1,029 cancer and 4,039
other (targets 1,031 and 4,046).

| World | P1 CONFIRMED | P1 REFUTED | P2 CONFIRMED | P2 REFUTED | SHARED | STRONGER | mean a₁ |
|---|---|---|---|---|---|---|---|
| shared (300) | **0.910** | 0.000 | **0.863** | 0.010 | 0.593 | 0.040 | 0.511 (planted 0.513) |
| specific (150) | 0.880 | 0.000 | — | — | 0.000 | 0.640 | 0.508 |
| nothing (100) | 0.030 | 0.550 | 0.030 | 0.050 | 0.000 | 0.000 | −0.009 |
| straight line (60) | 0.983 | 0.000 | 0.083 | **0.900** | 0.000 | 0.967 | 0.656 |

**G1 0.910 PASS; G2 0.863 PASS; G3 0.593 FAIL** (SHARED 0.593,
STRONGER 0.640). In the worlds with nothing planted, some verdict is
CONFIRMED in 3 %. E37's split design in the first 60 shared worlds:
0.35. Read-outs after the registered call (100 worlds each, same
design): at 1.42 on cancer death, P1 CONFIRMED 0.51, REFUTED 0.02, P2
CONFIRMED 0.48; at 1.30, 0.43, 0.02 and 0.36. **P1 and P2 are
confirmatory; P3 will print UNINFORMATIVE by its gate unless the run's
G3, computed again, differs.**

**Design history (all on simulated outcomes).**
1. First design: two-sided Holm, 200 shared worlds, calibration on one
   world per round. Registered call: G1 0.815, G2 0.760, G3 0.560
   (SHARED 0.560, STRONGER 0.640); E37's split design 0.35 (60
   worlds); nothing planted: P1 REFUTED 0.52, any CONFIRMED 0.03; the
   straight line: P2 REFUTED 0.967. At 1.42 on cancer death (100
   worlds): P1 CONFIRMED 0.45, REFUTED 0.03; at 1.30: 0.26 and 0.06.
2. On 150 other shared worlds (seed 4242) and 80 null worlds, four
   rules for P1 and P2: two-sided Holm 0.887 / 0.853; **one-sided Holm
   0.913 / 0.887**; fixed sequence 0.913 / 0.860; no correction 0.913 /
   0.867; in the null worlds every rule confirmed 0 of 80. Mean a₁ in
   the shared worlds 0.514 (planted 0.513), mean standard error 0.145.
3. Changes, made before registration: **all waves pooled** (split
   0.35); **one-sided tests in Warny's direction** inside Holm (the
   known answer fixes the direction; a negative coefficient could not
   confirm anyway; the size clause keeps a two-sided 95 % interval);
   300 shared and 150 specific worlds (the first gates lay within one
   Monte Carlo error of 0.80); the calibration of the levels averages
   four worlds per round (one world left the simulated cancer deaths
   3 % under target).
4. **P3 cannot reach 0.80 here** under the rule of E27: rule 1 asks
   |b_C| ≥ 2.80 × the standard error of the difference, about 0.42 for
   a true 0.51. No design change within the E27 method fixes this, and
   the method was asked for. P3 is registered with its gate and is
   expected to print UNINFORMATIVE; its line is a read-out.

## 5. Limits stated beforehand

- **One count, one day.** Lymphopenia is often transient (infection,
  stress, drugs, from memory, unverified); one count misclassifies.
- **Reverse causation.** A tumour not yet found, or a cancer of the
  blood, can lower the count. Prevalent cancer is out of the sample
  (`MCQ220`), but not cancer that was not yet known. The read-out
  without the first five years is there for this; a slow tumour can
  act beyond.
- **All cancers together**, haematological ones included; Warny
  excluded them. No organ.
- **Death, not diagnosis**: survival after diagnosis is mixed in.
- **Younger people** than Warny's (median 46 against 68), another
  country, another laboratory; the same cut-off is not the same
  percentile in every population (here it is near the 2.5th too).
- **Few deaths in the tail.** Their number is not known before the run
  (it was not counted). In the simulated worlds the mean standard error
  of a₁ was 0.145, which implies about 1/0.145² ≈ 50 simulated cancer
  deaths among the lymphopenic (an inference about simulated worlds,
  not a count of real deaths).
- **The gates assume** Warny's 1.67 holds here. At 1.42 the power of
  P1 is 0.51 (preflight read-out). A REFUTED P1 is a strong
  statement only when the interval is narrow, which the rule demands.
- **Confounders not in the model** (section 1). Tobacco is in the
  model but imperfectly measured.
- **Other deaths in the simulation** have the age shape of cancer
  deaths; real ones rise faster with age. G3 may be slightly wrong.
- **P3 is expected to be UNINFORMATIVE** (section 4).
- The public mortality file holds some synthetic causes and times
  (declared in E27). United States, unweighted. **No statement on
  prevention, diagnosis, screening, follow-up or treatment.**

## 6. Safeguards

- `--selftest` on simulated people only; it writes nothing to
  `results/`. It covers **every kind of line the real run prints**
  (checked by the script from the lines themselves): hand-made numbers
  for every verdict rule, Holm and the one-sided p; every gate passing
  and failing; every stop path (K1 to K6, K4 by hand, K3 in a world
  without a positive control); a whole run on simulated people of the
  real sizes (shared world); positive and negative controls in worlds
  of the real sizes: a specific world (P3 CONFIRMED and P1 CONFIRMED in
  a share of worlds, no bias of a₁), a world with nothing (no
  CONFIRMED, P1 REFUTED in half or more), a straight-line world (P2
  REFUTED, never CONFIRMED), a hidden tumour (a ratio in the first five
  years only: the late read-out loses it); the order of the calls
  (power worlds, then null loops, then the positive control, then the
  exposure against an outcome); the power function reads no real
  outcome; the likelihood is that of `cellmodel/dual.py`; each clause
  reads the right people; the reader and loader of E37 on made-up
  tables (its own `check_reader`), and the two columns taken from its
  panel; the one-run guard (exit 3, log unchanged); strict arguments
  (exactly `--selftest`, or exactly one path; any other option or count
  refused with exit 2); the error path writes the log with no path of
  the machine (only file names).
- Self-test of 2026-11-23: **PASS, 45 checks**, 9.2 minutes of
  processor time (before the audit; after the audit: section 9,
  `selftest.txt` regenerated). Four earlier runs failed on the
  self-test's own expectations (a hand-made P3 case, thresholds set for
  a simulated world with too weak an age link, a check asking a
  40-world design to pass G2, a missing key in a hand-made table) and
  on one real defect, fixed: the error-path test wrote the whole
  self-test buffer into the log.
- **K1** zero-fix flag; 31,275 and 1,035; 11,490 and 569; 19,785 and
  466; g 0.088 and observed/expected 0.937 (the line of E37).
- **K2** the twelve coefficients of S on cancer death, 1999–2004,
  composite in, reproduce E26 within 0.0006 (the line of E37).
- **K5** the people with a count and a red cell width keep at least
  97 % of the adults and 95 % of the cancer deaths, in 1999–2004 and in
  2005–2014 (counts of all deaths of a period, not by group).
- **K7** (added by the audit, section 9) deaths from any other cause
  in 1999–2004, base sample, are the 2,232 printed by E27 (a count of a
  period, not by group); no person has both a cancer death and another
  death; both indicators are 0 or 1.
- **K6** the exposure is the one registered: 31,167 adults, 809 under
  1.1, 738 above 3.7; lymphopenic people in each of the 8 waves; at
  least 99 % of counts on the 0.1 grid in every wave.
- **K4** section 3. **K3** positive control, already seen: red cell
  width (log, wave-standardised) on cancer death, all waves, a > 0 and
  likelihood ratio above 3.84 (E9: 1.23 per SD).
- **G1, G2, G3** section 4. A failed gate is not a failed safeguard:
  the verdict it gates reads UNINFORMATIVE and its line is a read-out.
- **Order of the run:** K1, K2, K7, K5, K6, the exposure line, the
  gates, the null loops (K4), K3, then the exposure against the
  outcomes. K1, K2, K7, K5, K6 and the gates set no lymphocyte measure
  against a real death; K2 fits S with the composite on real deaths (as E37 did).
- **One run.** The log is created at the start ("THE RUN HAS
  STARTED"); a launch that finds it stops with exit code 3 and computes
  nothing. Before the log is created, the directory given must hold the
  demography, blood count and linked mortality files of the 8 waves (by
  name; audit), so that a wrong directory or an empty argument is
  refused with exit 2 and does not spend the one run. A killed run leaves two lines and needs a human decision.
  If the run stops on an error the lines so far are written, with a
  line saying so and no verdict; no rerun.
- One core, about 45 minutes (loader 15, gates 15–20, null loops 8).
  Tier C; literature tier L. Downloaded files are not redistributed.

## 7. Choices the brief left open, made here

1. **All waves pooled** with a period term, by rule P0 (section 4).
2. **Both cut-offs of Warny** in the model, so the reference is
   1.1–3.7; the group above 3.7 is a read-out.
3. **The size clause of P1** uses Warny's lower limit 1.42: "about
   Warny's size" is read as "not shown smaller than his interval".
4. **One-sided Holm** over P1 and P2 (section 4, point 3).
5. **P2 "tail versus linear"** as "the cut-off adds to the line, and
   not the reverse"; the line on E37's scale.
6. **P3 by the rule of E27** with model-based intervals, as E37; other
   deaths cause-specific.
7. **Outcomes simulated in the gates with an external rate shape**
   (E26's printed S) rather than a model fitted on real deaths, so that
   preflight and run use the same function and no real outcome.
8. **Red cell width as the positive control**, as in E37.
9. **No five-year clause in P1** (it is a read-out): Warny did not
   report one in the abstract, and it would cost about a quarter of the
   deaths.

## 8. Files

Script, pre-registration, self-test output (`selftest.txt`), power
preflight (`power_preflight.txt`) and the preflight scripts
(`preflight_step1_extract_exposures.py`, `preflight_step2_power.py`,
and, added by the audit, the two scripts of the design history,
`preflight_step3_design_worlds.py` and
`preflight_step4_rule_comparison.py`; they import the script from the
folder they sit in) are in the loop folder, to be copied
to `sim/`, `protocol/` and `results/` by the main session. Nothing was
written in the repository; nothing was committed.

## 9. Changes made by the audit

An independent audit (a language model with no part in the design) was done on 23 November 2026,
before the one run. It did not run the analysis and set no lymphocyte measure against any real
death; on the real files it only listed the file names of the survey directory and read the keys
and sizes of the exposure file of step 1 (`age, male, former, cur, dose, dur, infl, follow, wave,
lym, rdw`, 31,275 rows: no outcome column). **No rule, bar, gate, seed, sample, model term, Holm
direction, world count or verdict wording was changed**, and the power path (worlds, calibration,
rules, the order in which the random numbers are drawn) is untouched: the run's gates are still
expected to reproduce the preflight numbers exactly. The originals are kept beside this file as
`*_before_audit.*`.

**Known answer.** Warny et al. was retrieved again through the PubMed tools on 23 November 2026
(PMID 31932337, doi 10.1503/cmaj.191024, CMAJ 2020;192(2):E25–E33; PMC6957322 again served no
full text). Every number of section 0 matches the abstract: 108,135 people, median age 68, median
follow-up 9 years, 10,372 deaths, cut-off < 1.1 and range 1.1–3.7 × 10⁹/L, the seven adjusted
hazard ratios and the 1.17 (1.04–1.31) above the range. One wording was corrected: the abstract
does not name the cause for the 1.17 (section 0 and the script's read-out line now say so). The
numbers quoted from earlier logs (E26, E27, E37, E38) were checked against those logs: they match.
No other external source is cited.

**Rules against code.** Every bar, rule, gate, seed, sample definition, model term, Holm
direction, verdict wording and the order of the run match section 2–6. Not found in the code: the
sentence of section 2 "a lower limit above 1.97 is still CONFIRMED; the log says so". **Fixed**: the
P1 line now prints a note when the lower 95 % limit lies above 1.97 (no effect on any verdict).

**Safeguard added: K7** (section 6). Nothing in the run checked the second outcome (other
deaths), which P3, the gates' calibration and the any-death read-out use. K7 checks, before the
gates and on the base sample, that the deaths from any other cause in 1999–2004 are the 2,232
printed by E27 (a count of a period, not by group, as K5 already does for cancer deaths), that
nobody has both deaths, and that both indicators are 0 or 1. E27 built the same people through
the same `e23.base` and checked that its cause codes agree with the death flag, so a mismatch
would mean a loader defect; a failure stops the run (UNINFORMATIVE), as for every safeguard.

**Robustness (fixed).** (1) A wrong but existing directory, or an empty argument (`""`, e.g. an
unset variable in quotes, which Python reads as the current directory), used to pass the checks,
create the log and then fail on loading: the one run was spent. The script now refuses, with exit
2 and before the log exists, a directory that lacks any of the 24 expected file names (demography,
blood count and linked mortality files of the 8 waves) and an empty argument. (2) A launch that
finds the log now stops with exit 3 before anything else is looked at. Unknown options and a wrong
number of arguments were already refused with exit 2; the error path already wrote no machine
path. (3) A family name used as a folder name of the repository was in a comment of the script
(the source of Γ); the comment now cites the E38 log. The preflight scripts held two absolute paths
of this machine (the repository and the session folder): they now take the repository from the
environment or from their own place, and import the script from their own folder.

**Self-test.** 45 checks before, **65 after**, PASS (`selftest.txt`, regenerated; 28 minutes of
processor time on a loaded machine, against 9.2 before). Checks added:
the rules as wired together (`verdicts`, one-sided Holm and its sign), the boundaries of P1 (the
95 % upper limit just above and just under 1.42), the size note, the read-out comparisons (the
B2 interval, the immune ceiling), the bands, the null exchange, the registered constants (seed 42,
200 loops, the world counts, the registered exposure counts, E26's S, the columns of S), the scale
of the count against E37's own `standardise`, a gate exactly at 0.80, both wordings of the Holm
line, K6 and K7 by hand (count, wave without a lymphopenic person, missing wave, count off the
grid; other-death count, a double death, a non-binary indicator), every likelihood ratio and
coefficient that the rules read against fits made apart with `cellmodel/dual.py` (models A to E
and the other-death model), the people and deaths printed in each line of a whole simulated run
(P1, P3, any death, each half, five years left out) and the shares of the four kinds of power
worlds, the columns of each clause (the period term in, the entry terms out
after five years), the null loops (40 calls, each a permutation inside the sex × age band × wave
strata of the analysed people, not the identity, likelihood ratios not degenerate, the first loop
replayed apart), each verdict
read against its own gate (G1 passing with G2 and G3 failing, and G1 alone failing), K7 stopping
the run before the gates, refusals that must leave no log (no zero-fix flag, with and without the survey files; a directory without
the survey files, an empty argument, a missing directory), and `main` handing the analysis the
seed-42 generator untouched, E26's S as reference and the K1 result.

**Mutation testing.** 42 faults were planted in a sandbox copy of the original script and the full
`--selftest` run on each (cut-offs 1.1 and 3.7 moved, under 1.0 instead of under 1.1; the
reference model without the group above 3.7; the wrong pair of models for P2; Holm two-sided,
Bonferroni, the one-sided sign; the gate floor strict or at 0.75; the P3 gate read from G1; a
verdict that ignores its gate; the test fitted before the gates; the power function reading the
real deaths; any death taken as other deaths; P3 fitted on cancer death; null loops without
strata, empty, without their likelihood ratios; the E27 labels swapped and a wrong standard error;
the one-run guard opened in write mode; extra arguments accepted; the P1 limit at 90 % or the bar
at 1.40; no period term; the count on the raw scale; seed 43, seed 0 in `main`; K6 without its
every-wave clause; no zero-fix check; the ceiling, B2 and band read-outs; the Holm line wording;
K4 not stopping; K3 before the null loops; the P2 refutation slope sign; the specific world made
shared; the E37 split read-out switched off; other deaths at 1 in the shared world).
**Before the audit 21 of 42 were caught, two of them only by chance** (seed 43 and the specific
world changed the random stream and broke a fragile world check). **After the audit all 42 are
caught**, plus 7 faults planted in the code the audit added (K7 switched off, K7 accepting a double
death, K7 counted on the filtered people, no pool check, an empty argument accepted, the size note
at the wrong bar, the null exchange forgetting other deaths): **49 of 49**, one of them (K7 on the
filtered people) by a crash of the self-test rather than a named check. No equivalent mutant was
found. The six survivors of a first pass on the audited script, and one caught there only by
chance (any death and P3 on the wrong outcome; no zero-fix check once the pool check existed; the
P2 slope sign; capped null ratios; the specific world made shared; the split read-out) led to the checks named "A lines", "main wiring", "P2 rule" and "null
loops wired"; they were run again and caught.

**Preflight and rule P0.** The two preflight scripts and the session files were read. The outcome
columns are deleted on the line after loading and the saved exposure file has none (checked). The
two scripts of the design history (`explore.py`, `rules.py` in the session's work folder) use
simulated outcomes only; they were not among the deliverables although section 4 quotes their
numbers: they are added as `preflight_step3_design_worlds.py` and
`preflight_step4_rule_comparison.py`, unchanged but for the paths. **One point against P0,
declared here, minor:** the preflight printed person-years by exposure group (8,214 among the
lymphopenic, section 0). Follow-up ends at any death, so person-years by group carry a little
information on all-cause mortality by group (mean 10.2 years per lymphopenic person against 12.1
in all, mostly explained by age: 63 against 46). Rule P0 allows follow-up but forbids any
outcome "by group". It says nothing on cancer death against the count; it bears faintly on the
any-death read-out and on P3. It cannot be undone; it is declared.

**Design changes made after power on simulated outcomes (section 4), judged.** All three were
made before registration on simulated outcomes only, and are reported as such; none used a real
death. (1) Pooling: justified by the split's power (0.35) and honest about the cost (no locked
control); the indicator "under 1.1" had not been set against death on any wave, but the straight
line had, on every wave, which touches P2 a little (declared in section 0). (2) One-sided Holm:
chosen after comparing four rules on simulated worlds and keeping the most powerful; one-sided
5 % is two-sided 10 % in the other direction. It is defensible because the known answer fixes the
direction and the size clause keeps a two-sided interval, but it is a choice made for power. The
rule comparison itself shows it was not needed to pass G1 and G2: two-sided Holm gave 0.887 and
0.853 in the 150 worlds of seed 4242 (which calibration was in force then is not recorded). (3) More worlds and a
better calibration: these change the precision of the gate, not its target; section 4 attributes
part of the first shortfall to the one-world calibration, which left the simulated cancer deaths
3 % under target (996 against 1,031; not tested apart by the audit). Because the run recomputes the gates with the same seed on the same people, the gates are
known before the run: the run's gates are a reproduction, not an independent check (declared in
section 4). None of the three is judged a problem for the validity of P1; the one-sided choice
should be named when P1 is reported.
