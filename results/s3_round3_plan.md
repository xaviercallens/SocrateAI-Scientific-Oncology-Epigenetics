# S3 round 3: a late aspirin effect on long follow-ups, plan and rule

Written 2026-11-27 by a language model, not reviewed by a human. Owner: "Continue avec ta recommendation" (2026-11-27).
Script `sim/s3_late.py` (self-test PASS). No clinical claim.

## 1. Design-only result, before any long-term number (log `results/s3_round3_design_log.txt`)

Aspirin can act on one of three cell properties in C2 while it is taken:
- **Initiation:** less than 0.5 % effect at any time over 25 years, even with initiation almost switched off for 5 or 10 years.
- **Conversion:** the effect is immediate, then rebounds above 1 when aspirin stops.
- **Promotion (growth):** the effect starts during treatment, peaks after it, then fades. The late effect is tied to the early one. For 5 years of aspirin:
  - an early ratio (years 0-5) of 0.95 gives a ratio of 0.927 over years 10-20;
  - an early ratio of 0.90 gives 0.853.

**So C2 cannot give a "nothing for 10 years, then a fall" pattern.** A late effect implies a proportionate early effect.

## 2. Test of this tied prediction (held out)

The sources were chosen blind by an agent that reported design facts only (it saw some numbers and passed none on):
- **WHS, post-trial period** (Cook 2013, PMID 23856681, PMC3713531, Table 2).
  - The trial-period row (1.00, 0.93-1.07) is already seen (C-081) and is used here as the calibration, which is allowed.
  - The post-trial row has not been read by the main session.
  - Only women who opted in are followed post-trial.
- **ASPREE extended follow-up** (JAMA Oncol 2026, PMID 41609798, PMC12856742): trial period, then post-trial period.
  - It is shorter than 15 years (median about 8.6 years in total), so it is a second, weaker source.
  - The ASPREE stage results were seen in C-070; its all-cancer trial and post-trial rows were not.
- Not used:
  - Rothwell 2011, closed text;
  - CAPP2, Lynch syndrome and no all-cancer row;
  - Rothwell 2010, colorectal only.

**Rule (frozen in `tied_predict`):**
- **Design values** come from the article as extracted (mean and minimum age, share of men, years on aspirin, end of the trial period, end of follow-up). Ages are a uniform grid from the minimum to 2 x mean - minimum.
- **Calibration:** c on the promotion slot is set from the early (trial-period) all-cancer incidence ratio of the same source, using its point value and its two CI ends.
- **Prediction:** post-trial incidence and cancer-death ratios over [end of trial, end of follow-up], with ends 2.5 years earlier and later as sensitivity. The band comes from the early CI.
- **Pass:** every reported late target is inside its published 95 % CI at the central end. The form survives with both sources. It is FRAGILE if the verdict changes at the sensitivity ends.
- **Rival (one number):** late = early, a constant effect.
- **Reference:** late = 1, no effect.
- **Separation:** if both C2 and the rival are inside, the verdict is "NOT SEPARATED from the rival".

Not corrected, declared: women only and an every-other-day dose (WHS), age 70 and over (ASPREE), adherence after the trial, post-trial aspirin use in both arms, and opting in. C2 is all-site.

Known before the rule, declared: the main session has general background knowledge of the published headline conclusions of both trials. In C2 an early null forces a late null, so with WHS's early ratio at 1.00 the WHS prediction is near 1 whatever happens.
