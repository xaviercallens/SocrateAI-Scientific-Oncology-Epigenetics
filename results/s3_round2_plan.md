# S3 round 2: two placebo-controlled aspirin trials held out (ASCEND, WHS), and one detection form, plan and rule

Written 2026-11-27 by a language model, not reviewed by a human. Owner: "Fais 2 et tente 1 aussi en faisant attention" (2026-11-27).
Script `sim/s3_round2.py` (self-test PASS). Predictions are in `results/s3_round2_predictions_log.txt`, written before any number of either trial was extracted. No clinical claim.

## Sources

Both sources were chosen blind by the selection agent of iteration 99, which reported design facts only. The main session has read no result of either. It has general background knowledge of the headline results of these trials, which is declared.
- **ASCEND** (NEJM 2018, PMID 30146931, open copy ora.ox.ac.uk uuid:766dc97c-90ef-49a1-8dc5-9c2c00734865). People with diabetes aged 40 and over; mean age 63.2; 62.6 % men; aspirin 100 mg daily against placebo; mean follow-up 7.4 years. The target is in main Table 2.
- **WHS**, extended follow-up (Cook 2013, PMID 23856681, PMC3713531). Women aged 45 and over; mean age 55; aspirin 100 mg every other day against placebo. The target is the **randomised-trial period** (median 10.3 years), main Table 2.

Both trials were published as outside Rothwell's daily-aspirin sets: ASCEND by date, WHS because Cook 2013 states it. Neither is part of the calibration.

## Targets (per trial)

- **T1, all new cancers:** the published ratio (HR or rate ratio) with its 95 % CI.
- **T2, cancer death:** the published ratio with its 95 % CI, if it is in the open main text. If it is only in a supplement or appendix, T2 is missing and recorded, not looked for elsewhere.
- A trial passes a form if every reported target is inside its interval at the central follow-up. If the count changes at the sensitivity follow-ups (ASCEND 6 and 8.5 years, WHS 9 and 11.5 years), the result is FRAGILE.

## Forms (frozen)

- **F1:** as in the JPPP test (C-080). The multiplier on g is 0.418; the time to death is the empirical SEER distribution; ages are a uniform grid at the reported mean (ASCEND 46-80, WHS 45-65); the shares of men are 0.626 and 0.
  - WHS's every-other-day dose is given the same multiplier. This is declared, and it probably overstates the effect.
- **D (the attempt the owner asked for):** F1 plus earlier diagnosis in the aspirin arm.
  - A fraction delta of cancers is diagnosed L years earlier. Death times are not changed.
  - delta is calibrated on JPPP T1 (HR 1.24, seen) at the declared lead time L 2 years, with 1 and 3 as sensitivity.
  - This is the "detection" explanation of JPPP's excess, applied to every trial alike: bleeding happens on aspirin whether or not there is a placebo.

## Caution, written before any read

- **D needs delta 0.97 at L 2 years.** Almost every cancer in the aspirin arm would have to be found 2 years early. At L 1 year JPPP cannot be reached at all; at L 3 years delta is 0.65.
- D therefore explains JPPP only with an implausibly strong detection effect. It is a rescue form, kept to see whether its prediction holds elsewhere, not a mechanism.
- D adds one parameter, fitted on a source already seen.

## Predictions (central follow-up)

| Trial | Form | New cancers | Cancer death |
|---|---|---|---|
| ASCEND | F1 | 0.829 | 0.852 |
| ASCEND | D (L 2) | 1.064 | 0.852 |
| WHS | F1 | 0.759 | 0.786 |
| WHS | D (L 2) | 0.928 | 0.786 |

The ranges at the sensitivity follow-ups are in the log.

## Verdict rule

- A form **survives** if it passes both ASCEND and WHS. That is two held-out sources, as V2 asks.
- **D is preferred over F1** only if it is inside where F1 is outside on one trial and is not worse on the other.
- **NOT SEPARATED FROM NO EFFECT:** applies to a trial if the null ratio 1.0 is inside all of its reported intervals.
- Not corrected:
  - diabetic population (ASCEND) and women only (WHS);
  - dose (WHS);
  - adherence below 100 %;
  - C2 is calibrated on US NHANES and on all cancer sites.
