# S3 round 1: survival module in place of the fixed lag (aspirin), plan and rule

Written 2026-11-27 by a language model, not reviewed by a human. Owner's choice: "3" (2026-11-27), option 3 of the report after C-077.
Rule V2 applies (`program/TARGETS-V2.md`). Script: `sim/s3_survival_aspirin.py`. No data read. No clinical claim.

## Question

G-T3 (C-070) showed that C2 with one multiplier on g, calibrated on the incidence OR 0.76, predicts a cancer-death OR of 0.925 from year 5
against 0.63 (0.49-0.82) published. Is the fixed 5-year lag from diagnosis to death the reason, or does the model also need an effect
of aspirin after diagnosis?

## Forms (frozen; a form not listed here is not judged)

- **R0, rival:** fixed lag of 5 years (G-T3 as it is).
- **F1:** time from diagnosis to death among fatal cases is exponential with mean m, the same in both arms. m is swept, not fitted: 0 (bound), 0.5, 1, 2, 3, 5 years.
- **F2:** F1 plus a factor k = 0.64 on the fatal fraction in the aspirin arm. k is declared from the distant-metastasis HR in the PMID 22440947 abstract, which is used as an input and therefore stops being a target.
  - Variant A: the factor applies only to cancers diagnosed after randomisation.
  - Variant B: it applies to every death in the aspirin arm after randomisation.

Conventions are those of G-T3:
- the lag-0 rate is diagnosis;
- the population is aged 50-70 at randomisation;
- the window W is 8 years (6 and 10 as sensitivity);
- cancers diagnosed before randomisation (from 40 years before) feed early deaths in both arms.

## Rule

1. **F1 bound:** if the year-5 death OR at m = 0 (window 8) is above 0.82, F1 is EXCLUDED: survival timing alone cannot explain the gap. Otherwise the log gives the largest swept m that reaches 0.82. Whether such an m is realistic is a question for an external survival source, the next step, which is not done here.
2. **F2 consistency:** the swept m values for which both death ORs (from year 5, and overall 0.76-0.96) are inside.
3. **Sensitivity:** windows 6, 8 and 10 at m = 2. A verdict that changes across them is FRAGILE.

## Status of this round

**Consistency read, not a held-out test.**
- Every aspirin number is SEEN, and incidence and death come from overlapping trial sets.
- A held-out test needs a blind selection of an aspirin source outside Rothwell's trial set.

## Known before the run (disclosed)

- G-T3 had already given a year-5 OR of 0.838 at lag 3.
- The self-test, run before this plan was committed, prints the m = 0 bound at window 8: **0.727**. The outcome of rule 1 was therefore known when this file was written: F1 is not excluded by the bound. The rule is kept anyway, so that the m threshold, F2 and the window sensitivity are read once from the full run.

## External m, frozen before the numbers are read (step 1 of the next step)

Source chosen blind by an agent that reported design facts only (it saw numbers and passed none on); the main session has read no value of it:
**SEER Cancer Statistics Review 1975-2017, Table 2.9**, all cancer sites (invasive), relative survival (%) by year since diagnosis (1 to 30), SEER 9, all races, both sexes, all ages
(https://seer.cancer.gov/archive/csr/1975_2017/results_single/sect_02_table.09.pdf). Other candidates (SEER*Explorer, NHS England) not used.
- A separate agent copies the columns 1990-1994 (primary: the decade of the trials, long follow-up) and 1985-1989 (sensitivity), years 1 to 20, into `results/s3_seer_survival.json`, nothing else.
- **m rule** (`seer_m` in the script): excess deaths F(t) = (1 - R(t))/(1 - R(20)); m = mean time to death among excess deaths within 20 years (trapezoid on whole years); the median/ln 2 as a second reading.
- Read once (`--seer`): F1 at that m (exponential) at windows 6, 8, 10; the empirical SEER distribution as a secondary form; the 1985-1989 period as sensitivity.
  **Verdict:** CONSISTENT if both death ORs are inside at window 8 with the mean m; FRAGILE if the verdict changes across windows, the median reading or the period.
- Not corrected, declared: relative survival is not cause-specific; all ages, not 50-70; US registry, not the trial populations; deaths beyond 20 years ignored; the plateau R(20) is read as cure.

## After the SEER read (log `results/s3_seer_read_log.txt`)

m 3.59 years (mean) and 1.87 (median/ln 2), from the 1990-1994 column.
- **Primary verdict: NOT CONSISTENT.** At window 8, the year-5 death OR is 0.825, just above 0.82.
- **FRAGILE.** The verdict changes with the window, the m reading and the period. Both the median reading and the empirical SEER distribution give both ORs inside.
- The exponential with the mean m is the form that fails. SEER's time to death is heavy-tailed (mean 3.6, median 1.3 years).

## JPPP held-out test, frozen before its numbers are read (V2 section 3)

**Source.** Yokoyama et al. 2018, JPPP cancer sub-analysis (PMID 30046729, PMC6055501, doi 10.1002/rth2.12097), chosen blind by an agent that reported design facts only.
- Not in Rothwell's 2012 trial sets: published 2018; this was checked by date, not against the appendix list.
- Design: open-label; aspirin 100 mg daily against no aspirin; Japanese adults aged 60-85 with vascular risk factors (mean age 70.6, about 58 % women); 14,658 randomised; median follow-up 5.0 years.
- The main session has read no result of it. It has general background knowledge of headline results of recent large aspirin trials, declared.

**Targets (2).**
- T1: new cancers, aspirin against no aspirin.
- T2: cancer-related death; JPPP counts only cancers newly diagnosed after randomisation.
- Value and interval: the published HR with its 95 % CI if given. Otherwise the ratio of counts, adjusted by the numbers analysed in each arm, with an exact conditional binomial 95 % interval (declared).

**Model, all frozen.**
- Ages: uniform grid 60-81 (mean 70.5); 42 % men.
- Multiplier on g: x0.418, calibrated on the Rothwell incidence OR at window 8. Sensitivity: x0.289 and x0.508 (windows 6 and 10).
- JPPP follow-up: 5 years. Sensitivity: 4 and 6.5 years.
- Primary time-to-death form: the empirical SEER distribution. It was chosen after the SEER read, and before any JPPP number. Exponential at mean m and at median/ln 2 are printed as sensitivity.

**Predictions (log `results/s3_jppp_predictions_log.txt`, written before extraction).**
- Central: incidence ratio 0.881, death ratio 0.901.
- Range over the sensitivity choices: incidence 0.820-0.918, death 0.845-0.939.
- Rival R0 (fixed lag 5): no cancer death predicted within 5 years among cancers diagnosed after randomisation (0.954-0.968 at 6.5 years).

**Verdict rule.**
- F1 passes JPPP if both central predictions are inside their published intervals. It is FRAGILE if the count changes across the sensitivity choices (follow-up, multiplier, m form).
- R0 fails T2 if JPPP reports any cancer death within 5 years.
- **Informativeness:** if the null ratio 1.0 is also inside both intervals, the verdict is "NOT SEPARATED FROM NO EFFECT", whatever F1 gives.

**Not corrected, declared:** Japanese population against a model calibrated on US NHANES; open-label design; vascular-risk population; C2 is all-site; 5 years of follow-up. No clinical claim.
