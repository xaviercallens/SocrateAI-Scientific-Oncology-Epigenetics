# Unit U9b: C-reactive protein by age on NHANES 2005-2010 (plan and rule, frozen before the files are read)

Written 2026-11-29 by a language model, not reviewed by a human. Owner: "continue d'améliorer les modèles". U9 (C-097) was INCONCLUSIVE because the published tables could not be obtained; the per-person public files CRP_D, CRP_E, CRP_F (latex-enhanced nephelometry, mg/dL) are on the owner's disk. Script `sim/unitval_u9b.py`. Whether an earlier script of this repository opened these files is checked and stated in the log; I have not seen CRP values by age from them. Not blind to the literature's general statement that CRP rises with age. No clinical claim.

## Rule (frozen)
- People: examined adults aged 20 or over with a CRP value; values above 1.0 mg/dL (10 mg/L, the usual marker of acute inflammation) excluded. Unweighted, three cycles pooled.
- Series: median CRP by age band 20-29, 30-39, 40-49, 50-59, 60-69, 70-79, 80 and over (age is top-coded), separately for men and women.
- **Verdict:** SUPPORTED if in both sexes the oldest band is higher than the youngest and there is at most one downward step, of at most 10 %; CONTRADICTED if in either sex the oldest band is not higher than the youngest; INCONCLUSIVE otherwise.
- Reported, not a verdict: the same in people with body-mass index 18.5 to 25; without the 10 mg/L exclusion; the ratio of the rise (oldest over youngest median) to the between-person spread (interquartile ratio within a band).
- Limits declared: cross-section (cohort effects), no exclusion of chronic disease or of hormone or anti-inflammatory treatment, body weight not adjusted in the primary read, women's values affected by hormones at young ages.
