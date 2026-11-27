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
