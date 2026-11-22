# Pre-registration — E35, gamma-GT: does a routine liver enzyme in the blood go with later death from cancer, in the statistical model and in the cell model?

**Registered 2026-11-22, before gamma-GT was set against any death in
this test.** Loop iteration 61. Written by a language model; not
reviewed by a human. Script: `sim/gamma_gt.py`; log:
`results/gamma_gt_log.txt`.

The question comes from an oral remark of the physician co-author,
recorded in `docs/RELECTURE-Dr-Maurin-2026-11-22.md` (remark 18, and
"Test C" of its section 4): blood markers exist, and he named gamma-GT
for the liver and inflammation. His remark is an expert opinion. It is
not a source. It is turned here into a hypothesis, written beforehand
and run once. PSA and carcinoembryonic antigen are not held and are out
of scope.

This test can show that gamma-GT **goes with** later death from cancer
in these people. It cannot show a cause. **It says nothing on whether
gamma-GT detects or screens anything**, and nothing for a person.

## 0. What has been seen

- **File headers and counts, read today (one variable at a time).**
  Gamma-glutamyl transferase is the variable `LBXSGTSI` (U/L) in the
  eight biochemistry files held (`LAB18`, `L40_B`, `L40_C`,
  `BIOPRO_D` to `BIOPRO_H`). Rows / non-missing values: 6,758 / 6,230;
  7,445 / 6,891; 6,990 / 6,491; 6,980 / 6,432; 6,917 / 6,376;
  7,369 / 6,859; 6,549 / 5,974; 6,979 / 6,552. No value lies outside
  1 to 5,000 U/L. The eight alcohol questionnaires (`ALQ`, `ALQ_B` to
  `ALQ_H`) are held; each has `ALQ120Q`, `ALQ120U` (how often) and
  `ALQ130` (drinks per day on the days of drinking), with 2,656 to
  3,666 non-missing values of `ALQ130` per file.
- **The loader of this script, run today on the real files, counts
  only** (no gamma-GT value was set against a death): 31,275 adults and
  1,035 cancer deaths; 11,490 and 569 in 1999–2004; 19,785 and 466 in
  2005–2014; g = 0.0884 per year; observed/expected 0.9371 on
  2005–2014; nobody without follow-up; gamma-GT missing for 0 people;
  geometric mean by wave between 20.8 and 23.8 U/L, standard deviation
  of the logarithm between 0.65 and 0.69; 112 values beyond 4 standard
  deviations of their wave; drinks per week missing for 2,088 people,
  "ever five or more a day" for 2,053; 29,181 people with both answers,
  984 cancer deaths among them; 754 cancer deaths later than five
  years after the examination; 2,232 other deaths in 1999–2004. The
  loader took 15 minutes of processor time.
- **Survey documentation, read today.**
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/BIOPRO_D.htm
  and .../1999/DataFiles/LAB18.htm: label "Gamma glutamyl transferase
  (U/L)" / "GGT (U/L)". The two pages describe **different laboratory
  methods** (1999–2000: a carboxy-nitroanilide substrate; 2005–2006: a
  Beckman LX20 rate method with gamma-glutamyl-p-nitroaniline). Both
  pages say the measure is used mainly for liver and bile-duct disease
  and as a sign of heavy drinking. The methods of the six other waves
  were not read.
- **Literature (tier L; abstracts only, read today on PubMed).**
  - Kunutsor et al. 2015, Int J Cancer, doi 10.1002/ijc.29084
    (title, journal, year checked on Crossref): 14 cohorts; top
    against bottom third of gamma-GT, relative risk of cancer overall
    (new cases and deaths mixed) 1.32 (1.15–1.52).
  - Ruhl and Everhart 2009, Gastroenterology, doi
    10.1053/j.gastro.2008.10.052 (checked on Crossref): the earlier
    survey of the same family (NHANES III, 14,950 adults, 12 years);
    gamma-GT above 51 U/L (men) or 33 U/L (women): hazard ratio of
    death from neoplasms 1.5 (1.01–2.2), of death from all causes 1.5
    (1.2–1.8), of death from liver disease 13.0 (2.4–71.5).
  - Strasak et al. 2008, Cancer Res, doi
    10.1158/0008-5472.CAN-07-6686 (checked on Crossref): 79,279
    Austrian men; relative risk of a new cancer 1.19 at 60 U/L against
    25 U/L.
  - Conversions made by this model, not found in the papers: if the
    logarithm of gamma-GT is normal, top against bottom third is a
    gap of 2.18 standard deviations, so 1.32 is about **0.13 per
    standard deviation**; a yes/no threshold passed by 5 to 25 % of
    people is a gap of 2.17 to 1.70 standard deviations, so 1.5 is
    about **0.19 to 0.24 per standard deviation**. The share of people
    above the threshold in Ruhl and Everhart was not read (from
    memory, unverified: about one in seven).
- **Known from earlier tests of this programme — gamma-GT is not
  untouched.**
  - E10-b (`results/mediators_and_ml_b_log.txt`, all waves 1999–2014,
    seen): putting log gamma-GT in a Cox model takes away 3 % (2 to
    5) of the coefficient of smoking and 20 % (4 to 73) of that of
    obesity on death from cancer. A share above zero means that the
    coefficient of gamma-GT on cancer death, in that model and on
    **all waves, the control waves included**, was above zero. Its
    value was never printed. This is an indirect look at the locked
    control, declared here.
  - E10 also gave log gamma-GT, among 34 columns, to a boosted-tree
    model; no importance of gamma-GT was read for this registration.
  - E14 (`results/mechanistic_model_v2_log.txt`, seen): a "metabolic
    index" (waist, log gamma-GT, glycated haemoglobin) was not shown
    to act on clonal growth: 0.084 (−0.049 to 0.217) per unit.
    Because that index is needed to enter the sample, gamma-GT is
    known for every person of the sample.
  - E20 (`results/cell_leads_model_log.txt`, seen): alcohol on death
    from cancer in the cell model: ever five or more drinks a day,
    +0.152, likelihood ratio 3.76; drinks per week now, −0.039,
    likelihood ratio 1.49. Neither passed.
  - E23 (`results/cell_size_energy_log.txt`, seen): lactate
    dehydrogenase, the model of form for this test: +0.121 per
    standard deviation, likelihood ratio 15.34; with the first five
    years left out +0.092, likelihood ratio 6.21.
  - E26 (`results/dual_model_log.txt`, seen): the twelve coefficients
    of S on 11,490 people (569 cancer deaths); 19,785 people and 466
    cancer deaths in 2005–2014.
  - E27 (`results/specificity_log.txt`, seen): several blood measures
    go as much with other deaths as with cancer death (inflammation
    composite, red cell width); 2,232 other deaths in 1999–2004.
- **Not seen.** Gamma-GT as a single variable against death from
  cancer or from another cause, in S or in the cell model, on any
  wave. The people of 2005–2014 have been read for other variables
  (E9 to E26); for gamma-GT alone they are read here for the first
  time, with the reservation of E10-b above.

## 1. Harness (fixed)

**Sample.** The E14–E18 sample after the correction of E21
(`ELENCHUS_ZERO_FIX=1`), built by `e23.base`: 31,275 adults, 1,035
deaths from cancer, unweighted. **Development:** the 11,490 people
examined in 1999–2004 (569 deaths). **Locked control:** the 19,785
people examined in 2005–2014 (466 deaths), read once, in the same run,
after the development step and its null loops.

**Variable.** z = natural logarithm of gamma-GT, minus the mean of the
person's two-year wave, divided by the standard deviation of that
wave, then clipped at −4 and +4. The centring by wave removes the
change of laboratory method; it uses no outcome. Values outside 1 to
5,000 U/L would be set missing (there are none).

**Step S — the statistical model.** The Poisson layer of
`cellmodel/dual.py` exactly as in `sim/dual_model.py` (E26): one-year
intervals since the examination; level; restricted cubic spline of
attained age; sex; former smoker; current smoker; tobacco dose; years
smoked; **inflammation composite**; two indicators of time since the
examination. z is one more column. a is its coefficient: the logarithm
of the rate ratio of death from cancer per standard deviation of
log gamma-GT. The metric is the likelihood ratio of S with z against S
without. The simple competitor is the inflammation composite: it is in
both models, so gamma-GT is asked what it adds beyond it.

Four comparisons, each refitted on its own people:

| Clause | People and model | Bar |
|---|---|---|
| (a) development | 1999–2004 | a > 0 and likelihood ratio above the larger of 3.84 and the 95th percentile of the null loops (section 3) |
| (b) locked control | 2005–2014, fitted there alone | a > 0 and likelihood ratio above 3.84 |
| (c) reverse causation | all waves; only the intervals from five years after the examination; the two time-since-examination terms dropped | a > 0 and likelihood ratio above 3.84 |
| (d) alcohol | all waves; people with the alcohol answers; drinks per week now (log of 1 + x) and "ever five or more drinks a day almost every day" (yes/no), both built as in E20 from `ALQ120Q`, `ALQ120U`, `ALQ130`, `ALQ150`/`ALQ151`, in both models | a > 0 and likelihood ratio above 3.84 |

**Step M — the cell model.** The harness of E23 Part A
(`sim/cell_size_energy.py`): the cell model of E17 fitted on 1999–2004
and frozen; a free level and one coefficient of z on one site —
initiation r, clonal growth g, or conversion ρ. The coefficient is on
the logarithm of the rate of that site. Country of birth and ethnic
group, which E23 added for height, are **not** in the model here, so
that S and M hold the same information. Step M is read **only if G1 is
CONFIRMED**: the question "at which site" has no object otherwise, and
step M has no power computation of its own (section 4).

## 2. Predictions and verdict rules

- **G1 — log gamma-GT is kept in S.** CONFIRMED if clauses (a), (b),
  (c) and (d) all hold. REFUTED otherwise. *Predicted: REFUTED,
  weakly.* Reason: the published size is small (about 0.13); at that
  size the four clauses hold together in only 57 % of simulated worlds
  (section 4); the composite already in S takes a part.
- **G2 — log gamma-GT is kept in the cell model on one site.** Read
  only if G1 is CONFIRMED; otherwise the line reads UNINFORMATIVE (not
  read). The site s is the one with the largest likelihood ratio on
  development among the sites with a > 0. CONFIRMED if: on development
  the likelihood ratio at s is above the larger of 5.73 (0.05 over
  three sites) and the largest value of the 19 null loops of section 3;
  on the locked control, at the same site, a > 0 and likelihood ratio
  above 3.84; on all waves with entry five years after the
  examination, at the same site, a > 0 and likelihood ratio above 3.84.
  REFUTED otherwise. *Predicted: UNINFORMATIVE (not read).*
- **G3 — the site can be told.** Read only if G2 is CONFIRMED.
  CONFIRMED if the likelihood ratio at s is ahead of the next site by
  more than 3.84 on development and on the locked control, and s is
  also the best site on the locked control. REFUTED otherwise.
  *Predicted: not read; REFUTED if read* (E18: sites could not be told
  apart; in the self-test a term planted on clonal growth came out
  slightly ahead on initiation).

If a safeguard K1 to K5 or the power gate G fails, the script prints
"E35: UNINFORMATIVE" and no verdict line. K1, K4, K5 and G are checked
before any fit of gamma-GT against a death. If K3 fails, the
development line is already printed; the locked control is not read.
If K6 fails, G2 and G3 read UNINFORMATIVE.

**What REFUTED may be read as.** G1 REFUTED means "not kept under this
bar". The bar can see an effect of 0.20 per standard deviation or more
(section 4). It does **not** rule out the smaller published size of
0.13. The read-out on all waves gives the interval and says whether
0.13 and 0.20 lie inside it.

**Read-outs without verdict.**
- The coefficient of the composite on development, without and with
  gamma-GT; gamma-GT with the composite taken out of S.
- **Other deaths (the lesson of E27):** the coefficient of z on death
  from any cause other than cancer, development 1999–2004, same S; the
  difference "cancer minus other" with a model-based interval; the
  label of the E27 rule with model-based intervals. *Predicted: the
  coefficient on other deaths is above zero and at least as large as
  on cancer death (label SHARED or UNINFORMATIVE).*
- All waves together: a, its interval, the likelihood ratio.
- Mean and spread of gamma-GT by wave; number of values clipped;
  correlation of z with the composite and with drinks per week.
- In step M, if read: the three sites on development and on the
  locked control; the best site with entry at five years.

Three verdict lines at most. One run, no second run with other
settings. Nothing can enter the cell model from this test alone: a kept
term would be a lead for a separate registration.

## 3. Null loops

- **Step S.** z is shuffled between development people of the same sex
  and ten-year age band, 200 times (seed 35), and clause (a) is
  replayed. The 95th percentile of the 200 likelihood ratios enters the
  bar of clause (a). Safeguard K3: this percentile is at most 5.5 (3.84
  is expected for one coefficient; the percentile of 200 draws moves by
  about 0.5).
- **Step M.** z is shuffled the same way 19 times; each time the three
  sites are fitted and the best of the three (a > 0) is kept. The real
  best site must beat all 19: a rank test at 5 %.

## 4. Power gate (binding, read in the self-test before the real run)

Simulated people of the real sizes (11,490 and 19,785; 569 and 466
cancer deaths; other deaths competing; alcohol answers missing for
9 % (7 % in the real file); gamma-GT tied to drinking with a correlation of 0.3 and measured
by another method from 2005). In these worlds the bar of clause (a) is
the plain 3.84; K3 keeps the real bar close to it.

**G — at 0.20 per standard deviation, G1 must be CONFIRMED in at least
80 % of worlds.** 0.20 is the size read from the earlier survey of the
same family and the same outcome (Ruhl and Everhart, conversion of
section 0). If G fails, E35 is UNINFORMATIVE and gamma-GT is not set
against any death.

**Read in the self-test of 2026-11-22: G passes.** Share of worlds in
which G1 is CONFIRMED:

| Planted | Worlds | G1 CONFIRMED |
|---|---|---|
| nothing | 30 | 0 % |
| 0.13 per standard deviation (the published size) | 30 | 57 % |
| **0.20 per standard deviation (the gate)** | 50 | **100 %** |
| 0.30 per standard deviation | 10 | 100 % |
| gamma-GT acts in the first five years only (0.50) | 15 | 7 % (1 world) |
| alcohol alone acts (0.45) and raises gamma-GT (correlation 0.55), told almost without error | 15 | 7 % (1 world) |

Mean cancer deaths by clause in these worlds: 570, 475, 796 and 952.
The numbers of worlds are small: the 57 % is known to within about
±17 points, and the 100 % at the gate means "above about 94 %". At
the published size the power is **under 80 %**: this is why REFUTED is
given the narrow reading of section 2.

Safeguard K5: the real numbers of cancer deaths in each clause are at
least 90 % of the simulated ones, so that this power applies.

**Step M has no power gate of its own.** One fit of the cell model on
simulated people of the real size takes minutes, so many worlds cannot
be run. Step M is therefore read only when G1 is CONFIRMED. The
self-test shows on worlds made by the cell model itself that a planted
term is kept on its site, that nothing is kept where nothing is
planted, and that the likelihood ratios of S and M are close on the
same people (E26: the two constructions agree).

## 5. Limits stated beforehand

- **Reverse causation is the main threat.** A liver tumour or a
  metastasis not yet found could raise gamma-GT (from memory,
  unverified; the survey documentation read today says only that the
  measure is used for liver and bile-duct disease). Clause (c) leaves out the
  deaths of the first five years; a slow tumour can still act beyond
  five years. In the simulated worlds where gamma-GT acts only in the
  first five years, G1 was confirmed in 1 of 15 worlds.
- **Alcohol is the main confounder**, and it is told by the person:
  heavy drinkers under-report, and people who are ill stop drinking
  (limits of E20). Clause (d) removes only the part of alcohol that
  the answers carry: in the simulated worlds where alcohol alone acts
  and is told almost without error, G1 was still confirmed in 1 of 15
  worlds; with answers as noisy as real ones it would be more often.
  The answers are missing for about 7 % of people.
- **Other confounders are not in the model:** body weight and waist,
  diabetes, viral hepatitis, medicines that raise the enzyme (the
  survey documentation of section 0 names phenobarbital and phenytoin),
  income.
  Tobacco is in the model but imperfectly measured.
- **Not specific.** Gamma-GT goes with death from all causes in the
  literature. The read-out on other deaths is there to say so; it has
  no verdict. A blood measure that goes with all deaths is a marker of
  general ill health as much as of cancer.
- One measurement on one day. Death from all cancers mixed; the public
  file gives no organ, so liver cancer cannot be set apart. Some
  causes of death and follow-up times in the public file are synthetic
  (declared in E27).
- The laboratory method changed between waves. Centring by wave
  removes a shift of level and spread; it does not make two methods
  the same measure.
- The locked control is not untouched for gamma-GT (E10-b, section 0),
  and its people have been read for many other variables.
- A site in the cell model with the higher likelihood is not a
  mechanism (E18). The cell model is frozen: its numbers were fitted
  without gamma-GT.
- The bar is a conjunction of four clauses: it is strict, and weak
  against small effects (section 4).
- United States, unweighted. One variable chosen after an expert's
  remark, by a language model. No statement on prevention, diagnosis,
  screening, follow-up or treatment.

## 6. Safeguards

- `--selftest` on simulated people only; it writes no log. Planted
  effects recovered (0.13, 0.20, 0.30 in S; +0.30 on initiation and
  +0.05 on the logarithm of clonal growth in worlds made by the cell
  model); null worlds not flagged; power computed; every verdict rule
  on hand-made numbers; every stop path reached (K1, K2, K3, K4, K5,
  K6, G, an error in the middle of the run); the percentile of the null
  loops shown to enter the bar of clause (a); the people read by each
  comparison of step M checked against the simulated counts. Every line printed in the
  real run comes from a function exercised in the self-test.
- **K1** the zero-fix flag is set; 31,275 adults and 1,035 cancer
  deaths; 11,490 and 569 in 1999–2004; 19,785 and 466 in 2005–2014;
  g = 0.088 per year and observed/expected 0.937 on 2005–2014 (the
  numbers printed by E21, E23 and E26).
- **K2** the twelve coefficients of S on cancer death, development,
  without gamma-GT, reproduce those printed by E26, each within
  0.0006.
- **K3** section 3. **K4** gamma-GT is known for every person of the
  sample and its spread is not zero in any wave. **K5** section 4.
- **K6** (step M) the frozen cell model with a free level on
  1999–2004 gives level × 1.000, within 0.005 (printed by E26).
- **G** section 4. The powers read in the self-test are written in
  the script; the self-test fails if it no longer computes the same
  numbers.
- If the run stops on an error, the lines printed so far are written
  to the log with a line saying so, and no verdict follows.
- One run, one core: about 20 minutes of processor time if step M is
  not read, about 50 if it is (the loader alone takes 15). The log is
  not edited. Tier C; literature tier
  L; the physician's remark tier X. Downloaded files are not
  redistributed.

## 7. Choices the brief left open, made here

1. **Centring by wave** instead of one mean for all waves, after the
   documentation showed two laboratory methods.
2. **Clipping at ±4 standard deviations**, so that a few very high
   values (possibly from liver disease: from memory, unverified) do not carry
   the result, and so that the cell model stays inside its bounds.
3. **Clauses (c) and (d) on all waves together**, not on development
   and control separately: with 569 and 466 deaths, four clauses on
   each half would leave no power.
4. **Alcohol measures** taken as E20 built them (drinks per week from
   frequency × drinks per day; ever five or more a day), not
   `ALQ130` alone.
5. **Step M without country of birth and ethnic group**, and **read
   only if G1 is CONFIRMED**.
6. **The gate effect 0.20**, from the earlier survey of the same
   family; the smaller size 0.13 is printed beside it and the limit is
   written in section 2.
7. **G3** (can the site be told) added, with a margin rule that
   compares models that are not nested: a rule of thumb, declared.
8. The claim of the brief that gamma-GT "has never been tested in this
   programme" is corrected in section 0: it was a candidate mediator
   in E10, a feature in E10 and E11, and a third of the metabolic
   index of E14. It was never tested alone.

## Changes made by the audit (2026-11-22, before the real run)

A second language model audited the script against this text before
any run on real data. No registered rule, bar, seed or order was
changed. Nothing was read on real data by the audit beyond what
section 0 declares.

1. **Two checks added to the self-test of `sim/gamma_gt.py`** (the
   analysis code is unchanged). Mutated copies of the script showed
   that the self-test did not see two errors:
   - the bar of clause (a) set to the plain 3.84, the null loops
     ignored. New check "bar wired": simulated world A is replayed with
     null loops made by hand; clause (a) must then fail and G1 must be
     REFUTED.
   - the locked-control comparison of step M fitted on the development
     people. New check "A step M people": the numbers of adults and of
     cancer deaths printed by each comparison of step M must be those
     of the simulated people it is meant to read.
   Two other mutations were already caught: alcohol left out of the
   model of clause (d), and the first five years not left out in
   clause (c).
2. **Wording of sections 5 and 7** (limits, not rules): two medical
   statements that had no source are now marked "from memory,
   unverified"; the medicines are now tied to the survey documentation
   page of section 0, which says that raised values are found in people
   who take phenobarbital or phenytoin for a long time.
3. **Sources re-opened by the audit** (Crossref and PubMed abstracts,
   the two documentation pages): the numbers quoted in section 0 are
   those of the abstracts. Kunutsor et al. was published online in 2014
   and in print in 2015.
4. **A remark on the size of the gate, for the reader of the result.**
   The abstract of Strasak et al. gives 1.19 at 60 U/L against 25 U/L.
   Conversion made by the audit, not found in the paper: with a
   standard deviation of the logarithm of 0.67 (section 0), this gap
   is 1.3 standard deviations, so about 0.13 per standard deviation.
   Two of the three sources therefore point to about 0.13, where the
   bar confirms in 57 % of simulated worlds; only the conversion of
   Ruhl and Everhart, which rests on an unread share of people, gives
   0.20. The gate is left at 0.20 as registered. The narrow reading of
   REFUTED in section 2 is therefore the one to keep.
5. Not changed, noted: the words "Loop iteration 61" at the top
   are a placeholder for the main session. The simulated worlds of the
   power gate do not tie gamma-GT to sex or tobacco; the power at 0.20
   may be a little lower than printed. The wiring of the 19 null loops
   of step M into the bar of G2 is tested on hand-made numbers only.
