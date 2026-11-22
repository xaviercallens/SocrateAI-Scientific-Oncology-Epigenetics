# Pre-registration — E33, smoking-threshold: does the amount smoked act through a threshold at 15 cigarettes a day rather than through a graded effect?

**Registered 2026-11-22, before the step model was fitted on any real
death.** Loop iteration 59. Written by a language model; not
reviewed by a human. The question comes from an oral remark of the
physician co-author, recorded in
`docs/RELECTURE-Dr-Maurin-2026-11-22.md` (remark 6; "Test B" of its
section 4). Script: `sim/smoking_threshold.py`; log:
`results/smoking_threshold_log.txt`.

The remark is an expert opinion, not a source. The record of it was
written from an automatic transcription and has not been reread or
signed by the physician. The test asks whether **our model and our
data** can tell a threshold from a graded effect. It says nothing
about a person, and nothing about prevention, diagnosis or treatment.

## 0. What has been seen

- **The remark, as transcribed.** « On la situe (?) à 15 cigarettes
  par jour minimum. » One word is uncertain. We read it as: the amount
  matters at or above 15 cigarettes a day. The record does not say
  whether he meant all cancers or lung cancer (its question 3, not yet
  answered). No source for the value 15 has been read.
- **E16, already seen** (`results/mechanistic_model_v4_log.txt`; the
  corrected run of E21 in
  `results/zero_fix/mechanistic_model_v4_log.txt`, opened today).
  Among four ideas added one by one to the reference model v3, the
  graded intensity term (c/20)^gamma was the only one kept: likelihood
  ratio 5.40 for a bar of 3.84 (5.36 in the corrected run, which is
  the reference: 11,490 adults and 569 cancer deaths in 1999–2004,
  19,785 adults and 466 cancer deaths in 2005–2014). Corrected run:
  gamma +0.311; v3 has k 5.69 and theta 0.239; "40 cigarettes a day
  against 10, same years smoked: added time × 1.54". On 2005–2014 the
  graded model (v4) had observed/expected 0.951 (0.870 to 1.041) and
  did **not** predict better than v3 (log-likelihood +2.16, −3.00 to
  +7.39). E16 itself wrote that one idea in four would pass by chance
  about one time in five.
- **The 2005–2014 waves** have been read for other questions in E13 to
  E26. They have never been read for this one.
- **How cigarettes per day are coded** (headers and counts of
  non-missing values of the eight smoking files, read today; the
  definitions read today in the survey codebooks,
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SMQ.htm
  and
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/SMQ_C.htm).
  E16 takes, for a **current** smoker, SMD650 ("during the past 30
  days, on the days that you smoked, about how many cigarettes did you
  smoke per day?"; in the files from 2003–2004 on) and, where it is
  empty, SMD070 ("on average, how many cigarettes do you now smoke per
  day?"; files 1999–2006). For a **former** smoker it takes SMD057
  ("at that time [when quitting], about how many cigarettes did you
  usually smoke per day?"). Values from 1 to 95 are amounts (95 means
  95 or more); 777 and 999 are "refused" and "don't know" and are
  dropped. The 1999–2002 files hold SMD090, the same question as
  SMD650; E16 did not use it, and neither does this test.
- **Counts seen today, one variable at a time** (the E16 sample built
  by the E16 code; no death was tabulated against anything). In
  1999–2004: 5,040 smokers (years smoked above 0), 2,514 current and
  2,526 former. Amount given for 4,507; not given for 533 (10.6 %; the
  "7 %" of the E16 log is over all eight waves). Among the 4,507:
  under 5 a day 701; 5 to 9, 559; exactly 10, 759; 11 to 14, 93;
  exactly 15, 261; 16 to 19, 45; exactly 20, 1,245; 21 to 39, 351; 40
  or more, 493. Median 15. At or above 15: 53.1 % (at or above 10:
  72.0 %; at or above 20: 46.4 %). In 2005–2014: 8,347 smokers, amount
  not given for 389, median 10, at or above 15: 43.8 %. Also seen:
  quantiles of years smoked, of age and of follow-up, and the share of
  men, used only to shape the simulated people of the self-test.
- **A reproduction, declared.** The fitting code of this script was
  run once on the real 1999–2004 deaths for the two models E16 had
  already fitted (v3 and graded), and v4 was read on 2005–2014 as E16
  had read it. It gave k 5.689, theta 0.2387, likelihood ratio 5.360,
  gamma +0.3109, observed/expected 0.951: the numbers of the E16 log.
  **The step model was never fitted on a real death. The simulated
  worlds of section 3 were never run on the real people.**
- **Literature (tier L), existence checked on Crossref today, content
  from memory, unverified.** Doll and Peto 1978, "Cigarette smoking
  and bronchial carcinoma: dose and time relationships among regular
  smokers and lifelong non-smokers", J Epidemiol Community Health
  (doi 10.1136/jech.32.4.303): from memory, lung cancer in male
  British doctors rose smoothly with cigarettes per day, without a
  threshold. Vuong 1989, "Likelihood Ratio Tests for Model Selection
  and Non-Nested Hypotheses", Econometrica (doi 10.2307/1912557): from
  memory, a test that compares two non-nested models by their
  log-likelihoods. It is not used here (section 2 uses nested tests).

## 1. Harness (fixed)

**Sample, data path, likelihood.** Those of E16
(`sim/mechanistic_model_v4.py`), corrected sample of E21: adults
without a past cancer, death from cancer of any type, public mortality
follow-up to 2019, unweighted. Development waves 1999–2004; locked
waves 2005–2014. The files of the locked waves are opened, as in E16:
their covariates and follow-up windows shape the simulated worlds of
G2, and their numbers of adults and of cancer deaths are checked (K1).
Their deaths are set against a model only if T2 is read.

**Model.** With a the age, D the years smoked (both in decades), c the
cigarettes per day, Cd blood cadmium, I the inflammation composite,
tau the time since the examination:

    rate = c_sex × (a + θ·D·(c/20)^γ·exp(−δ·[c < 15]))^(k−1) × (1 + Cd/Cd0)^m × exp(p·I) × g(τ)

| Model | Free | Meaning |
|---|---|---|
| v3 | γ = 0, δ = 0 | the amount does not count (E15) |
| graded | γ | v4, the model kept by E16 |
| step | δ | below 15 a day, each year smoked adds exp(−δ) times the time it adds at or above 15 |
| both | γ and δ | |

The threshold **15 is fixed** from the remark and is not fitted.
"At or above 15" includes exactly 15. As in E16, a smoker whose amount
is not given receives the median, 15, and therefore counts as "at or
above 15". A person with no year smoked has no amount term.

**Fitting.** Maximum likelihood, same integral as E16 (two pieces, 8
Gauss nodes each). The search uses the exact gradient, then the
Nelder–Mead pass of E16, from several starts; γ and δ are searched
between −5 and +5. A larger model is always started from the best
smaller one.

## 2. The rule, the verdicts, the predictions

The graded and the step models are not nested. Both are nested in
"both". Two likelihood ratios, each on one added number, bar 3.84:

- **the step adds** if 2·(logL both − logL graded) > 3.84 and δ > 0 in
  "both";
- **the graded effect adds** if 2·(logL both − logL step) > 3.84 and
  γ > 0 in "both".

| The step adds | The graded effect adds | Label | Model retained |
|---|---|---|---|
| yes | no | THRESHOLD | step |
| no | yes | GRADED | v4 of E16 (nothing new) |
| yes | yes | BOTH | both |
| no | no | NEITHER | v4 of E16 stays (nothing new) |

- **T1** — the amount smoked acts through a threshold at 15 cigarettes
  a day rather than through a graded effect. CONFIRMED if the label is
  THRESHOLD; REFUTED if GRADED or BOTH; UNINFORMATIVE if NEITHER, or
  if the power gate G1 fails (section 4), in which case the step model
  is not fitted on the real deaths at all.
- **T2** — the model retained predicts the 2005–2014 waves better than
  v4. Read only if a new model is retained (label THRESHOLD or BOTH)
  and the power gate G2 passes. The retained model and v4, both fitted
  on 1999–2004, are read once on 2005–2014; the difference of
  log-likelihood is resampled over people 500 times (seed 33).
  CONFIRMED if the 95 % interval is above 0; REFUTED otherwise. If G2
  fails: UNINFORMATIVE, and the 2005–2014 waves are not read. If the
  label is GRADED or NEITHER: not applicable, no verdict, and the
  2005–2014 waves are not read (the reading of v4 is already in the
  E16 log).

**Predictions.** G1 is forecast near its floor (section 4): it may
pass or fail. If it fails, T1 and T2 are UNINFORMATIVE. If it passes,
the label is predicted NEITHER, so T1 is UNINFORMATIVE again. Reason:
the whole effect of the amount weighs 5.4 in likelihood ratio; telling
two shapes of it apart asks for much more. T2: UNINFORMATIVE or not
applicable.

**Under the rule of the loop.** The harness is fixed. The self-test
comes first. One run. A step term may enter the biological model only
if T1 and T2 are both CONFIRMED; otherwise v4 of E16 stays as it is.
An UNINFORMATIVE result is **not** evidence against the remark, and
not evidence for it.

**Read-outs without verdict** (printed only if G1 passes): the step
alone against v3; a complete threshold (δ fixed at 5) against the
fitted step; the same table with the step at 10 and at 20 cigarettes a
day; the table with the 533 smokers without an amount left out;
observed/expected of the retained model on 2005–2014 (only if T2 is
read). Always printed: the share of simulated worlds in which a
smaller step is seen (δ = 0.431 and 0.862), and the share in which the
graded effect as fitted is labelled GRADED.

## 3. Null loops

**Simulated worlds on the real people** (200 per kind, seed 33). Each
person keeps the real covariates and the real follow-up window; only
the deaths are drawn again from a model. Three kinds: no effect of the
amount (v3 as fitted); the graded effect as fitted; a complete
threshold planted (section 4). The two smaller steps of the read-outs
have 100 worlds each. The four models are fitted in each world and the
rule is replayed. In these worlds the integral uses 4 nodes per piece
instead of 8, and the interval of T2 is the normal interval of a sum
instead of 500 resamples (cost); the self-test checks that both
changes move nothing that matters.

**Permutation loops on the real deaths** (100, only if G1 passes, and
before the step model is fitted on the real data): the amounts are
permuted among the smokers, and the rule is replayed.

Safeguard **K4**: in the simulated worlds, "the step adds" is said in
at most 18 of 200 worlds with no effect, and in at most 18 of 200
graded worlds; "the graded effect adds" in at most 18 of 200 worlds
with no effect and at most 18 of 200 step worlds (18 is the 99th
percentile of a count at a rate of 5 %); and no search ends with a
larger model below a smaller one. Safeguard **K5**: in the permutation
loops each of the two signals is given in at most 11 of 100.

## 4. Power gates (binding, computed in the run before the step is fitted on real deaths)

**Planted effect: a complete threshold.** δ = 5, the edge of the
search: below 15 cigarettes a day a year smoked adds 0.7 % of the time
it adds at or above 15, that is, almost nothing. This is the remark
read literally ("from 15 a day"), and the largest effect the step
model can hold. The other numbers are those of v3 as fitted, with θ
rescaled so that the mean added time per year smoked, over the
smokers, is unchanged.

- **G1 (for T1).** The planted threshold must be labelled THRESHOLD in
  at least 80 % of 200 worlds. If not, T1 and T2 are UNINFORMATIVE;
  the step model is not fitted on the real deaths and the 2005–2014
  waves are not read.
- **G2 (for T2).** In at least 80 % of the same worlds, a new model
  must be retained and read as better than v4 on the simulated
  2005–2014 people. If not, T2 is UNINFORMATIVE and the 2005–2014
  waves are not read.

**What the gate does not cover, said now.** A threshold of the size
E16 saw for the amount (δ = 0.431: below 15 a day, a year smoked adds
0.65 times the time; this is the contrast between 10 and 40 cigarettes
a day in E16, 0.311 × ln 4) cannot be seen by this test. So if G1
passes, the test can confirm only a strong threshold; a label NEITHER
then speaks weakly against a complete threshold and says nothing about
a moderate one.

**Forecast, from the self-test of 2026-11-22** (simulated people with
the sizes and the one-variable shapes of the real sample; simulated
deaths; 80 worlds, 20 for the smaller steps):

- G1: the complete threshold is labelled THRESHOLD in 83.8 % of worlds
  (67 of 80). This is just above the floor: on the real people the
  gate may fall on either side. In earlier passes of the self-test,
  on other simulated samples and with strong steps (δ from 1.7 to 3),
  the share went from 40 % to 100 %.
- G2: 23.8 % (19 of 80). It is expected to fail: T2 will most likely
  be UNINFORMATIVE and the 2005–2014 waves not read.
- Smaller steps: δ = 0.431 is labelled THRESHOLD in 1 of 20 worlds
  (11 of 80 in an earlier pass); δ = 0.862 in 6 of 20.
- The graded effect as fitted is labelled GRADED in 21.2 % of worlds
  (17 of 80): if the truth is graded, the test will most often say
  NEITHER.
- False signals: at most 2 of 80 per kind (the limit of K4 for 80
  worlds is 9).

## 5. Limits stated beforehand

One threshold, taken from one oral remark, uncertain in its wording
and in its scope. All cancers together; deaths, not diagnoses. The
amount is told by the person, for one moment (now, or when quitting),
and is taken as constant over all the years smoked. The answers are
heaped: exactly 10, 15 and 20 hold half of the smokers, so "a step at
15" is in practice "10 or less against 20 or more", and it is nearly
the same variable as the graded term. Even with eight times the real
number of people, the self-test separates the two only when both are
strong. 533 smokers (10.6 %) have no amount and are placed at 15, on
the threshold itself and on its upper side; if the truth is a step
this blurs it. Current and former smokers answer different questions,
and the question changes between waves. The simulated worlds take the
imputed amounts and the fitted model as true, and give each person the
follow-up actually observed (cut at death for those who died of
cancer). The power gate is computed for the largest possible step; a
smaller true step is not seen (section 4). The likelihood-ratio bars
are nominal (3.84); K4 and K5 check them, they do not replace them.
The model is one mechanistic form among others; a threshold could
exist in a quantity this form does not have. Two verdict lines. Model output,
tier X. Nothing here bears on prevention, diagnosis or treatment, and
no amount of smoking is said to be without effect.

## 6. Safeguards

- `--selftest`, on simulated people only: the likelihood equals that
  of the E16 code to rounding, and the gradient is checked against
  finite differences; a planted step, a planted graded effect, both,
  and neither are each recovered and labelled in large worlds; the
  search finds the same optimum as the E16 code on the same simulated
  people; the whole run is played on simulated people of the real
  sizes with the registered gate (the forecast above), then on larger
  simulated samples with a very strong step (every line after the
  gate, T2 read), with a strong graded effect (no new model, later
  waves not read), and with no effect (not flagged); each stop path
  (K1 to K6, G1, G2, an error) is forced and must print no verdict it
  should not. Every line of the
  real run comes from a function exercised there. The self-test writes
  no log.
- **K1** the E21 flag is set; 11,490 adults and 569 cancer deaths in
  1999–2004; 19,785 and 466 in 2005–2014; median amount 15.
- **K2** v3 and the graded model reproduce the corrected E16 log:
  k 5.69 (± 0.01), theta 0.239 (± 0.002), likelihood ratio 5.36
  (± 0.02), gamma +0.311 (± 0.003).
- **K3** on the real deaths no larger model ends below a smaller one
  (tolerance 0.01).
- **K4**, **K5** above.
- **K6** (only if T2 is read) v4 on 2005–2014 gives observed/expected
  0.951 (± 0.002), as in the corrected E16 log.
- If a safeguard fails the script prints "E33: UNINFORMATIVE" with the
  name of the safeguard and no verdict line after it. A failed power
  gate prints "T1 (…): UNINFORMATIVE" and "T2 (…): UNINFORMATIVE". If
  the run stops on an error, the lines printed so far are written to
  the log with a line saying so.
- One run, one core (the script sets the numerical libraries to one
  thread), about 20 to 45 minutes (most of it the 800 simulated
  worlds). The log is not edited. No clinical statement.
  Downloaded files are not redistributed.

## 7. Choices the brief left open, and what was changed while preparing

1. **Comparison rule.** Of the two rules the brief allowed, the nested
   one was taken ("both" against each), with its false-signal rates
   checked in simulated worlds (K4) and permutation loops (K5).
2. **Direction of the step.** Written as exp(−δ·[c < 15]) rather than
   exp(+δ·[c ≥ 15]): the same model, but "no effect at all below 15"
   is then a finite corner of the search and not a ridge.
3. **Where the power is computed.** In the real run, on the real
   people with simulated deaths, before the step model touches a real
   death. The self-test gives only a forecast, because it may not use
   the joint distribution of the real covariates.
4. **Size of the planted effect, changed once before registration.**
   The first draft planted δ = 0.431 (the size E16 saw). On simulated
   people of the real sizes it was labelled THRESHOLD in 14 % of 80
   worlds: the gate would fail and no real death would be read. The
   gate now plants the complete threshold, the literal reading of the
   remark, and the smaller sizes are kept as read-outs. The change was
   made on simulated data only. Its cost is stated in section 4: the
   test is blind to a moderate threshold.
5. **T2 has its own gate**, and the locked waves are not read when no
   new model is retained: reading them again for v4 would repeat E16.
6. **Missing amounts** follow E16 (median 15), with a read-out that
   leaves these smokers out.
7. **A first version of the search** (bounded quasi-Newton, one start)
   sometimes stopped early in simulated worlds and gave false signals.
   It was replaced before any real fit of the step: unbounded search
   with the exact gradient, larger models started from smaller ones,
   and a check in every world. No rule, bar, threshold or seed was
   changed.

## 8. Changes made by the audit (2026-11-22, before the run)

A second language model audited the script before the single real run.
It did not read any real death against the amount smoked, and it did
not run the real analysis.

**No registered rule, bar, threshold, gate, seed, number of worlds or
order was changed.** The lines printed by the run are the same.

What was changed in `sim/smoking_threshold.py`:

1. Four small pieces of the run were moved, unchanged, into named
   functions so that they can be checked on hand-made numbers: the
   verdict of T2 (`verdict_t2`), the two power gates (`gates`), the
   four counts of K4 (`false_signals`) and the comparison with the
   limit of K4 and K5 (`within`).
2. The self-test gained checks on hand-made numbers (`hand_checks`):
   exactly 15 cigarettes a day counts as "at or above 15", and a
   person with no year smoked has no amount term; the planted step
   keeps the mean added time per year smoked; the gates pass at 80 %
   and fail just under; T2 is CONFIRMED only when the lower end of the
   interval is above 0; the rule reads "both" against the right
   smaller model; the four counts of K4; and the registered constants
   (bar 3.84, floor 80 %, planted step 5, threshold 15, seed 33,
   500 / 200 / 100 / 100, the E16 numbers and their tolerances).
3. The self-test now checks, in its four complete runs, that the
   shares of G1 and G2 are the counts printed on the line of the
   planted worlds (THRESHOLD alone for G1).

Why: before these additions, the self-test still passed when a copy of
the script counted "exactly 15" as below the threshold, dropped the
rescaling of the planted step, or left the label BOTH out of the
counts of K4 (judged by reading the self-test; the simulated people
are built with the same code, so the error cancels). With the
additions, each of nine such altered copies fails the self-test. A
tenth altered copy, in which the amounts are not permuted in the null
loops, was run in full and failed the self-test (runs B and C
stopped on K5), as it should.

Points left as they are, for the main session:

- If K6 fails, the line "E33: UNINFORMATIVE (K6 failed)" comes after
  the verdict line of T1, which is already printed. By section 6 no
  verdict line follows it; whether the T1 line above still stands is
  not said. K6 concerns T2 only.
- If the run stops on an error after the T1 line, the error line says
  "no verdict" although a T1 line may be above it. Such a log should be
  read as having no verdict.
- "Loop iteration 59" at the top is a placeholder to fill.
