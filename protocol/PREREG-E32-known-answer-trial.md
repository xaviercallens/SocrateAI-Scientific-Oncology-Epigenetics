# Pre-registration — E32, what the loop finds on a trial whose answer is published

**Registered 2026-11-22, before the outcome (pathological complete
response, pCR) was set against expression, the proliferation score or
the arm.** Loop iteration 58. Written by a language model; not
reviewed by a human. Rank 6 of `docs/PLAN-BOUCLE-DUAL.md`
(`known-answer-trial`, former proposal "E29", revised). The owner
decided on 22 November 2026 to download the series after the terms
were read.

This is **not a dual model**. It is a harness exercise on another
disease and another endpoint. Nothing enters the cell model M, the
statistical model S or the dual model D, whatever the result.

## 0. What has been seen

**Terms, read before any download (22 November 2026).**

- GEO record GSE194040
  (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040, text
  form). Title "I-SPY2-990 mRNA/RPPA Data Resource: mRNA component".
  Public on May 25 2022. Sub-series of GSE196096. Platforms GPL20078
  and GPL30493. Two PubMed identifiers: 35623341 and 40905691. No
  licence line and no use restriction on the record. It says: "For
  fully normalized and batch corrected data on the gene level, please
  use 'ISPY2ResID_AgilentGeneExp_990_FrshFrzn_meanCol_geneLevel_n988.txt',
  provided in the supplementary files."
- NCBI policies (https://www.ncbi.nlm.nih.gov/home/about/policies/,
  read directly): "NCBI itself places no restrictions on the use or
  distribution of the data contained therein. Nor do we accept data
  when the submitter has requested restrictions on reuse or
  redistribution. However, some submitters of the original data (or
  the country of origin of such data) may claim patent, copyright, or
  other intellectual property rights in all or a portion of the data".
- GEO disclaimer page
  (https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html): **not
  opened**. Two attempts returned a browser check, not the page. A web
  search quoted it as "NCBI places no restrictions on the use or
  distribution of the GEO data. However, some submitters may claim
  patent, copyright, or other intellectual property rights in all or a
  portion of the data they have submitted." Search-engine quotation,
  not verified on the page.
- NCBI FTP notice (https://ftp.ncbi.nlm.nih.gov/README.ftp): "ALL DATA
  HERE IS PUBLIC, NON-SENSITIVE, UNRESTRICTED SCIENTIFIC DATA SHARING
  AMONG SCIENTIFIC COMMUNITIES."
- Wolf et al. 2022 (doi 10.1016/j.ccell.2022.05.005, full text
  PMC9426306), data availability: "Transcriptomic,
  protein/phospho-protein and clinical data used in this study is
  available in NCBI's Gene Expression Omnibus (GEO) SuperSeries
  GSE196096 […] and its two SubSeries GSE194040 (mRNA […]) and
  GSE196093 (RPPA […]), and through the I-SPY2 Google Cloud repository
  (www.ispytrials.org/results/data). Data on GEO represents the data
  as currently recorded in our database. […] Additional de-identified
  subject level data may be requested by qualified investigators." The
  proposal process named there concerns the additional data, not the
  GEO deposit. The clinical table (arm, HR, HER2, MammaPrint class,
  pCR) is in the sample characteristics of the GEO series; the 27
  published biomarker scores are in the article's Table S2, **not
  downloaded and not opened**.
- Second publication of the series, Petricoin et al. 2025 (doi
  10.1158/1078-0432.CCR-25-0553, PMC12412909): protein arrays in the
  ganitumab arm and 119 concurrent controls. It reuses the expression
  series as already deposited ("previously deposited in NCBI's Gene
  Expression Omnibus (GEO) GSE194040") and puts its own data in
  GSE298828. It adds no restriction. It is not used here.
- No sentence forbidding this reuse was found. The data are not
  redistributed.

**Design of the trial.**

- Wolf 2022: "Adaptive randomization in I-SPY2 preferentially assigns
  patients to trial arms according to continuously updated Bayesian
  probabilities of pCR rates within each biomarker signature; 20% of
  patients are randomly assigned to the control arm". "Upon entry to
  the trial, participants are dichotomized into hormone receptor (HR)
  negative versus positive, HER2 positive versus negative, and
  MammaPrint High1 [MP1] versus High2 [MP2] status." "The clinical
  control arm for the efficacy analysis uses patients randomized
  throughout the entire trial."
- Rugo et al. 2016 (doi 10.1056/NEJMoa1513749, PMC5259561, first
  report of an arm, read in full): "Biomarker assessments (HER2, HR,
  MammaPrint) performed at baseline are used to classify patients into
  2×2×2 = 8 prospectively defined subtypes for randomization
  purposes." "The randomization probabilities are defined in
  proportion to these probabilities and therefore they change over
  time." "The veliparib/carboplatin (VC) regimen was not assigned to
  patients with HER2+ tumors". "During this period there were 3 to 5
  arms […] being randomized."
- Barker et al. 2009 (doi 10.1038/clpt.2009.68), the design article
  named by the plan: **abstract only** ("an adaptive phase II clinical
  trial design in the neoadjuvant setting"). The full text was not
  accessible (publisher answered 403). Nothing is taken from it beyond
  the abstract.

**Files downloaded** (anonymous HTTPS from the GEO FTP site, three
files, sha256 in section 7), and what was read in them:

- Names of the rows and columns. 988 samples, 987 distinct patient
  identifiers: one patient (ganitumab arm) has a sample on each array
  type. Expression file: 19,134 genes, 988 columns, 2,835 empty cells;
  the 11 genes of section 2 are present with no empty cell.
- Counts of one variable at a time, on the 988 samples: HR positive
  535; HER2 positive 245; MammaPrint class MP2 484; array type
  GPL20078 654, GPL30493 334; thirteen arm labels that map to ten
  arms.
- Counts of covariates crossed with each other, without the outcome:
  HR × HER2 (364, 89, 379, 156) and the eight subtypes HR × HER2 × MP
  (58, 306, 40, 49, 274, 105, 132, 24); arm labels by array-type file
  (each file was tabulated separately).
- **The outcome, marginally:** 319 pCR among the 988 samples (32.3 %).
  Because each array-type file was tabulated separately I also saw
  pCR by array type: 214 of 654 and 105 of 334. That is one cross
  count more than planned. It involves neither the arm, nor
  expression, nor the score.
- **Not computed, not looked at:** pCR by arm, by HR, by HER2, by
  MammaPrint class; any expression value against pCR; the
  score by arm or by class; any value or summary of the score.
- **Blind dry check of the readers.** The script's readers and the
  count safeguards K0 and K1 were run once on the real files, with the
  outcome row skipped: both pass (987 patients, the ten arm sizes, the
  five shares). The score was computed in memory by that check; only
  "all values finite" was printed.

**One discrepancy between the article and the deposit, seen in the
counts.** The article lists "210 Control (Ctr); 71
veliparib/carboplatin (VC); 114 neratinib (N); 93 MK2206; 106
ganitumab; 93 ganetespib; 134 trebananib; 52 TDM1/pertuzumab(P); 44
pertuzumab; 69 pembrolizumab" for "987 patients"; these ten numbers
add to 986. The deposit has 94 patients under MK-2206 and 987 in all.
(The article's 333 arrays on GPL30493 against 334 in the deposit is
the patient with two samples.)

## 1. Question, and what it is not

**Question.** On a public randomised trial whose authors have already
published the predictors of response, does the loop of section 3 of
the plan recover what is published, and what does it keep when there
is nothing to find?

**What it is not.**

- Not an entry in the dual model. S, M and D share only their names
  with anything here.
- Not a treatment choice. No arm is compared for any person.
- Not survival. pCR is a surrogate endpoint.
- Not a discovery. The authors mined these data before us: they
  "explore >11 subtyping schemas" and 27 biomarkers over 10 arms, and
  write: "our statistics are descriptive rather than inferential".
- The analogy "response = extinction of a clone" (Moran) is not
  tested.

## 2. Harness (fixed)

**Data.** GSE194040, gene-level matrix, as deposited (batch-adjusted
by the authors). 987 patients: for the patient with two samples the
GPL20078 sample is kept (the array type with more patients; decided
without the outcome).

**Outcome.** pCR, 1 or 0, as deposited.

**Proliferation score, fixed before the outcome was looked at.** The
PAM50 proliferation index: "a proliferation signature based on the
mean expression of eleven genes linked to cell cycle progression"
(Nielsen et al. 2010, doi 10.1158/1078-0432.CCR-10-1282; sentence read
today in PMC2970720; the names are in its supplement, not opened). The
names are taken from Stover et al. 2016 (doi
10.1158/1078-0432.CCR-16-0471, PMC5161615, read today): "11 from the
PAM50 proliferation signature (BIRC5, CCNB1, CDC20, NUF2, CEP55,
KNTC2, MKI67, PTTG1, RRM2, TYMS, and UBEC2)". Used here: BIRC5, CCNB1,
CDC20, NUF2, CEP55, NDC80, MKI67, PTTG1, RRM2, TYMS, UBE2C. NDC80 for
KNTC2 and UBE2C for "UBEC2" are my reading (gene alias and misprint:
from memory, unverified); both symbols are rows of the matrix. Score =
plain mean of the 11 values, then standardised over the 987 patients
(SD = standard deviation). No weight, no selection, no other score is
tried.

This score was chosen because it is published, short, and not built on
I-SPY2. It is not one of the three proliferation biomarkers of the
article (adjusted MammaPrint index, basal index, "module11").

**Models.** Arm has ten levels (control is the reference). Array type
is a covariate in every model that contains the arm.

| | Model | Change |
|---|---|---|
| H0 | logistic: arm + HR + HER2 + MammaPrint class + array type | — |
| H0′ | the same variables, complementary log-log link | the link |
| H1 | the model kept so far + the proliferation score | one coefficient |
| H2 | H1's model (score included) + arm × score for the three largest experimental arms | three coefficients |
| KA | logistic: arm + HR + HER2 + array type, with and without the score | the article's own adjustment |

The three largest experimental arms are trebananib (134), neratinib
(114) and ganitumab (106). The reference slope in H2 is that of the
control arm and the six smaller arms together. The pembrolizumab arm
(69) has no contrast: it is descriptive.

A ridge penalty of 0.1 is put on the arm, HR, HER2, MammaPrint and
array-type coefficients, the same in every model; never on a tested
term.

**Metric (one number per step).** The gain in mean out-of-fold
log-loss of the candidate over the model kept so far. 5 folds,
repeated 4 times, balanced within arm × outcome, fixed by seed 32.

**Simple competitor.** Logistic regression on HR, HER2 and MammaPrint
class as given: no arm, no array type, no expression.

**Keep-if-better bar.** A step is KEPT only if all of these hold:

1. the out-of-fold gain is above zero;
2. the candidate has a lower out-of-fold log-loss than the simple
   competitor (a tie is a failure);
3. for H1 and H2, the likelihood ratio on all patients is at least
   5.73 (one coefficient) or 10.24 (three): 0.05 shared over the three
   steps of the loop; for H1 the coefficient is positive (the
   published direction);
4. the gain is above the 98.3rd percentile (1 − 0.05/3) of the null
   loops of that step (section 4).

A kept change stays in the model for the steps that follow. KA is not
a step of the loop: it uses 3.84, a positive coefficient, a gain above
zero and the 95th percentile of its own null loops.

**Order of the run, fixed.** K0; reading without the outcome; K1
(counts); the score; the power of each step on the real design with
simulated outcomes (section 5); **then** the outcome is opened; K1
(overall pCR); K2; the steps that passed the gate; null loops; K3;
verdicts.

## 3. Predictions and verdict rule

If a safeguard fails the script prints `E32: UNINFORMATIVE` and no
verdict. Otherwise, for each line: UNINFORMATIVE if its power is under
0.8 (the real result is then not computed); CONFIRMED if kept; REFUTED
if not kept.

**The published answer to recover (KA).** Wolf 2022 writes: "We used
logistic regression to test the association of these 27 biomarkers
with pCR in all 10 arms individually, in the population as a whole
(adjusting for HR, HER2 and treatment arm), and within receptor
subtypes", and: "Proliferation biomarkers (i.e., adjusted MP index and
basal index (continuous scores), and module11 proliferation score)
were also broadly predictive of higher pCR overall (in 7 of 10 arms
[…]) and also in HR+HER2− (5/8 arms) and HR+HER2+ (3/6 arms) subtypes
[…], but generally not in TN or HR-HER2+ cancers". KA: with the
article's adjustment (arm, HR, HER2), a higher proliferation score
goes with more pCR. **Predicted CONFIRMED.**

**The loop.** The plan predicts: nothing kept.

- **H0′** (another link is kept). Predicted **UNINFORMATIVE**: with
  class variables only, two links can hardly be told apart at this
  size (self-test, section 8).
- **H1 (what was asked)**: the score is kept on top of arm, HR, HER2
  and MammaPrint class. **Predicted REFUTED** (the plan). The article
  uses "MP2 class as a proliferation biomarker based on high levels of
  correlation to cell cycle/proliferation signatures": the class
  already in H0 is expected to hold most of what the score says. This
  is the least safe of the predictions: the article's continuous
  scores were tested without the class in the model.
- **H2** (arm × score kept). **Predicted UNINFORMATIVE** by the power
  gate.

Read-outs without verdict, only for steps that are read: coefficients;
out-of-fold log-loss of each model; pCR counts by arm (K2).

## 4. Null loops

300 replays for each step that is read.

- **H2: arm labels are permuted inside the real randomisation strata**
  — the eight subtypes HR × HER2 × MammaPrint class — and, inside each,
  inside the array type. Outcome and score stay with the patient. The
  array type is added because arms were open at different times: the
  labels of an arm then never leave the array type on which its
  patients were measured. Whether array type follows the calendar is
  not verified.
- **H1:** the score is shuffled between patients of the same subtype
  and array type. Permuting the arms would leave a real score effect
  in place; it is not a null for H1.
- **KA:** the score is shuffled inside HR × HER2 × array type.
- **H0′:** the outcome is redrawn from the fitted logistic H0
  (a world where the logistic link is true).

Reported: for each step, the share of null replays with a gain above
zero; **the share of null loops in which "keep if better out of fold"
alone would keep at least one of the three changes**; the share that
pass the fixed bars 1 to 3 for H1 or H2. This is the measure of what
the loop makes from nothing.

## 5. Power gate (binding)

Computed twice: in the self-test on a simulated design (section 8),
and in the real run on the real design, **with simulated outcomes,
before the real outcome is opened**. The real run's value binds.

- Worlds: logit of pCR = level − 1.0 HR + 0.5 HER2 + 0.5 MP2 + 0.8
  (any experimental arm), the level set so that 32 % respond. These
  four numbers are rough design values taken from the article's
  figures (19 % and 35 %; best-arm shares by subtype). They are not
  estimates and no claim rests on them.
- Registered effects. KA and H1: odds × 1.5 per SD of the score. H2:
  in the largest experimental arm the odds ratio per SD is multiplied
  by 2. H0′: the same linear terms under a complementary log-log link.
- Power = share of 200 worlds with the effect in which the step is
  kept. In these worlds bar 4 is taken from 300 no-effect worlds on
  the same design, in place of permutation loops (too costly to nest).
- **If the power of a step is under 0.8, the step is UNINFORMATIVE and
  its real result is not computed.**

## 6. Limits stated beforehand

- **Randomisation changed over time.** Probabilities of assignment
  were adaptive, arms opened and closed between 2010 and 2017, and
  controls are pooled over those years. Enrolment dates are not in the
  deposit. A permutation inside subtype and array type treats all
  patients of a cell as exchangeable between the arms present in it.
  That is not the real mechanism. The null of H2 is approximate.
- Arms were closed to some HER2 classes. Array type is tied to the
  arm (six of the ten arms are on one array type only, by the counts
  of section 0): it stands in part for calendar time and cannot be
  separated from it.
- The expression values were batch-adjusted by the authors (ComBat);
  that adjustment is taken as given.
- One score, eleven genes, chosen by a language model in one day. A
  refuted H1 says nothing about proliferation in general.
- H1 refuted means "adds nothing measurable to MammaPrint class at
  this size, by this bar". The two measure related things: the tie
  with the simple competitor is the expected result, not a finding.
- The bar is stricter than the plan's (section 9). A kept term would
  be one line in the register at the level of this test. No entry
  in M.
- pCR is a surrogate. No statement on survival, on any treatment or on
  any person.
- No locked control: 987 patients over ten arms (section 9).
- I saw pCR by array type (section 0).

## 7. Safeguards

- `--selftest` on simulated data only: the fit against a closed form;
  a planted link recovered on a large simulated sample; folds and
  shuffles; the readers on a simulated world written in the format of
  the files, with one patient on both array types; a planted score
  effect and a planted arm × score effect kept; a world with nothing
  planted on the score not kept; the gate stopping a step; three ways
  of stopping without a verdict; how often the loop keeps something in
  worlds with nothing to find. Every line of the real run comes from a
  function exercised there. The self-test writes no log.
- **K0** the three files have the registered sha256:
  - `GSE194040-GPL20078_series_matrix.txt.gz`
    8a7e5d56cb7523812a44b58daa7236b4f09a726cc028d0ab0b4384a759702a98
  - `GSE194040-GPL30493_series_matrix.txt.gz`
    20aa7bd22d2352a4d96dfbd381b7100443be10dedfbab56223a786b96b80cb19
  - `GSE194040_ISPY2ResID_AgilentGeneExp_990_FrshFrzn_meanCol_geneLevel_n988.txt.gz`
    9d8d1d35dc7f9ccee367cf37ae3403335eca3d7665a498e3037f4a4614b972c4
- **K1** the counts reproduce the published numbers: 987 patients;
  arms 210, 71, 114, 93 or 94 (MK-2206), 106, 93, 134, 52, 44, 69;
  shares, rounded, 38 % HR+HER2−, 37 % HR−HER2−, 9 % HR−HER2+, 16 %
  HR+HER2+, 49 % MP2 ("38% of tumors were HR+HER2−, 37% HR-HER2− […]
  and 25% HER2+ (9% HR− and 16% HR+). Overall, 49% were classified MP2
  class"). After the outcome is opened: overall pCR between 30.1 and
  33.1 %. The article gives no overall share; 31.6 % is what its 19 %
  of 210 and 35 % of 777 imply, and 319 of 988 samples (32.3 %) is
  what the deposit shows.
- **K2** H0 reproduces a published fact that does not involve the
  score: "The observed overall pCR rate in the standard of care
  control arm of I-SPY2 was 19% […]. In the 9 experimental arms of the
  trial taken together, the actual observed overall pCR rate was 35%".
  The mean fitted probability of H0 is within 2 points of 19 % in the
  control arm and of 35 % in the nine others. The tolerance of 2
  points was set without seeing pCR by arm: the article says the
  deposit is "as currently recorded", and the overall count implies
  that both shares cannot be exact at once.
- **K3** at most 7 % of the null loops pass the fixed bars of H1 or H2
  (about 2.5 % expected).
- One run. The log is not edited. No clinical statement. Tier C;
  literature tier L. Downloaded files are not redistributed.

## 8. What the self-test showed, before the real run

All on simulated patients: 987, the published arm sizes, arms closed
to some HER2 classes, two array types, a score with a correlation of
+0.50 with MammaPrint class (an assumption; the real correlation has
not been computed).

- **Power at the registered sizes, simulated design:** KA 1.00;
  H0′ 0.07; H1 0.98; H2 0.34. **So H0′ and H2 are expected to be
  UNINFORMATIVE in the real run and their real results not computed.**
  The real run recomputes the four values on the real design; those
  bind. With the arm × score effect raised to an odds ratio × 4 (a
  self-test size) the power of H2 is 0.93.
- **Planted effects recovered (world 1).** Odds × 1.5 per SD planted:
  KA and H1 kept (H1: gain +16.0 per 1000 for a null bar of +1.6,
  likelihood ratio 35.0, coefficient +0.53 for +0.41 planted — the
  planted interaction adds to it). Arm × score planted at × 4 in the
  largest experimental arm: H2 kept (likelihood ratio 17.7;
  coefficients +1.40, −0.03, +0.16 for +1.39, 0, 0 planted).
- **Nothing planted on the score (world 2):** MammaPrint class acts,
  the score adds nothing to it. H1 and H2 not kept (gains −0.8 and
  −2.3 per 1000). **KA is CONFIRMED in that world** (likelihood ratio
  5.4): without the class in the model, the score stands in for it.
  KA confirmed and H1 refuted together is therefore the expected
  picture if the score only repeats MammaPrint class.
- **The gate (world 3):** with the registered sizes H2 is stopped
  (power 0.34), its fit is not run, and the other lines are printed.
- **Stops without a verdict:** a wrong arm count (K1, before the
  outcome is opened), published shares that H0 does not reproduce
  (K2), an unreadable outcome, a wrong checksum (K0), a missing gene.
- **What the loop makes from nothing.** In 400 simulated worlds with
  nothing to find, the whole loop kept something in 3.0 % (H0′ 1.5 %,
  H1 0.25 %, H2 1.25 %). In the null loops of worlds 1 and 2, "keep
  if better out of fold" alone would have kept H1 or H2 in 21 to 23 %
  of loops; the fixed bars bring this to 1 to 4 %.
- **The link.** On 40,000 simulated people with one continuous
  variable, a planted complementary log-log link is recovered and
  preferred out of fold. On the trial design (class variables only,
  987 patients) it is seen 7 times in 100.
- **A failed first self-test, kept on record.** The first version of
  the calibration added three rates measured on three different sets
  of worlds (3.5 % + 0.5 % + 1.5 % = 5.5 %, for a limit of 5 %). That
  sum is an upper bound, not the share of loops. The calibration now
  runs the whole loop on the same 400 worlds (3.0 %). Nothing else was
  changed between the two runs; bars, seeds and effects are the same.
  The first output is kept beside the script (`selftest_try1.txt`).
- CPU time of the self-test: about 9 minutes on one core (about 10
  minutes of wall time on a loaded machine). Expected for the real
  run: 3 to 5 minutes of CPU.

## 9. Deviations from the plan, all decided before the run

1. **No locked control** (rule 6 of the loop). 987 patients, ten arms,
   the largest experimental arm 134. Replaced by repeated
   cross-validation and null loops, as the rule allows for ranks 2
   to 4.
2. **Stricter bars** than rule 5 (3.84 and the 95th percentile): 0.05
   is shared over the three steps (5.73, 10.24, 98.3rd percentile), so
   that a world with nothing to find keeps nothing in at least 95 % of
   loops. KA keeps 3.84 and the 95th percentile.
3. **300 null replays** per step, not 200: the 98.3rd percentile needs
   them.
4. **Three kinds of null**, not one. The plan's permutation of arms
   inside the real strata is the null of H2 only. H1, KA and H0′ each
   need their own (section 4).
5. **Array type inside the permutation cells**, besides being a
   covariate.
6. **KA is added** as a fourth verdict line: the plan asks whether the
   loop "recovers what is published", and H1 with MammaPrint class in
   the model is not what was published. The plan counts at most eight
   verdicts for six tests; this test alone prints four lines.
7. **"The three largest arms"** is read as the three largest
   experimental arms, each against the common slope.
8. The plan's 987 patients and ten arm sizes: one arm size differs by
   one in the deposit (section 0).

## 10. Sources

- Wolf et al. 2022, Cancer Cell: https://doi.org/10.1016/j.ccell.2022.05.005
  (full text read today, PMC9426306).
- Rugo et al. 2016, N Engl J Med: https://doi.org/10.1056/NEJMoa1513749
  (full text read today, PMC5259561).
- Barker et al. 2009, Clin Pharmacol Ther: https://doi.org/10.1038/clpt.2009.68
  (abstract only).
- Petricoin et al. 2025, Clin Cancer Res: https://doi.org/10.1158/1078-0432.CCR-25-0553
  (full text read today, PMC12412909).
- Nielsen et al. 2010, Clin Cancer Res: https://doi.org/10.1158/1078-0432.CCR-10-1282
  (main text read today, PMC2970720; supplement not opened).
- Stover et al. 2016, Clin Cancer Res: https://doi.org/10.1158/1078-0432.CCR-16-0471
  (methods read today, PMC5161615).
- Berry 2011, cited by Wolf 2022 for the ten signatures: not opened.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040 ;
  https://www.ncbi.nlm.nih.gov/home/about/policies/ ;
  https://ftp.ncbi.nlm.nih.gov/README.ftp ;
  https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html (not opened).
- In the repository: `docs/PLAN-BOUCLE-DUAL.md`,
  `protocol/PREREG-autoresearch.md`.

## 11. Changes made by the audit

Made on 22 November 2026 by a second language-model agent, before the
real run, without opening the outcome against anything. No rule, bar,
seed, effect size or order of sections 2 to 7 was changed.

**Script (`known_answer_trial.py`).** Behaviour of the real run is the
same; every line of the earlier self-test output is reproduced
unchanged (the earlier output is kept as `selftest_try2.txt`).

- The three null draws are now one function, `null_draw`, called by the
  null loops; the gate and the K3 limit are arguments of `run()` with
  the registered values as defaults; the body of `main()` is now
  `real_run()`, which `main()` calls with the registered files.
- Added to the self-test: the registered constants and the four bars
  on made-up numbers (gain, tie with the competitor, likelihood ratio,
  sign, null bar); the cells of the three null draws; HR, HER2,
  MammaPrint class and array type read back from the simulated files
  (before, only arm, outcome and score were compared); the path of the
  real run from gzip files to verdicts on simulated files in a
  temporary folder, with a wrong checksum and a missing gene; the
  stops by K1 on overall pCR and by K3; a run in which all four steps
  are read (the link step and its null loops were never reached
  before); a run in which no step is read.
- Why: on copies of the earlier script, the self-test still passed
  with the 98.3rd percentile replaced by the 95th (calibration 5.00 %
  for a limit of 5 %), with the arm permutation of H2 no longer
  stratified, and with HR and HER2 swapped in the reader. The new
  checks catch these three, and four other mutations tried.
- New self-test: PASS, 43 checks, 508 s of CPU.
- Two helper scripts (`dry_blind.py`, `t.py`) no longer contain an
  absolute path with the user name of the machine.

**Corrections and additions to the text above (text left as written).**

- Section 0: the deposit has fourteen arm labels, not thirteen (one
  sample is spelled "AMG-386"); all fourteen are in the script's table.
- Section 5, not stated: the no-effect world of KA has no effect of
  MammaPrint class either (the world with the effect has both). The
  no-effect world of H2 contains the score effect of 1.5 per SD.
- Section 3, not stated: the outcome is opened, K1 and K2 are run, and
  pCR by arm and the out-of-fold log-loss of H0 and of the simple
  competitor are printed even if no step passes the gate. Before the
  outcome is opened the run prints the correlation of the score with
  MammaPrint class, HR, HER2 and array type.
- Section 4, not stated: in the null loops of H2 the simple
  competitor's loss is the one computed on the real folds; it enters
  only the share checked by K3, not the null bar.
- Section 7, "Every line of the real run comes from a function
  exercised there": this was not true of the line printed by `load()`
  nor of the stops by K1 (overall pCR) and K3; it is true now.
- Line 5 still reads "Loop iteration 58": to be filled in.
- Quotations of Rugo 2016, Nielsen 2010, Petricoin 2025 and of the
  abstract of Barker 2009 had no saved page; they were fetched again
  from PubMed Central / PubMed and found word for word. "119
  concurrent controls" is "119 contemporary control patients" in the
  article.
- Seen by the audit on the real files, nothing else: row labels, the
  blind readers with K0 and K1, arm labels by array type, the pooled
  list of distinct outcome tokens (0 and 1, no count), and the
  analysis functions run on the real design with simulated outcomes
  (finite or not, no value printed).
