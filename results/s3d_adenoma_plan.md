# S3d: an adenoma compartment for the colorectal model, plan and rule (frozen before any adenoma number is read)

Written 2026-11-28 by a language model, not reviewed by a human. Owner: "suit tes recommandations" (option 1 after C-087 screen, X-012). No clinical claim. Inputs being gathered by a separate agent (`results/s3d_adenoma_inputs.json`); this file is committed before it is read.

## Definition (a modelling choice, declared)
- **Not a size threshold.** With the fitted net growth g about 0.07 per year (variants a and b), a clone needs about 190 years to reach 10^6 cells: a size definition is impossible in this model. This is a finding about the model, not about adenomas.
- **Adenoma = an established initiated clone**: initiated at age s, still alive (not extinct) at age T. Birth-death clone with net growth g = b - d, death rate d fixed: survival to age T-s is S(t) = q / (1 - (1 - q) exp(-g t)), with q = g / b (one new number per sex, the establishment probability).
- Expected number of established clones at age T: A(T) = integral over s of r(s) S(T-s) ds (r and g from the accepted variant fits, **not refitted**). Prevalence P(T) = 1 - exp(-A(T)) (Poisson).
- Aspirin on promotion multiplies g by exp(-c) with d held fixed (so b falls and q falls with it); on initiation multiplies r; conversion leaves S unchanged (acts on cancer only).

## Rule (frozen)
1. **Self-tests before any fit:** q = 1 gives A = integral of r; P rises with age; the aspirin multiplier 1 gives ratio 1; zero treatment years gives 1; planted q recovered from noise-free synthetic prevalence; the established count under promotion falls with c.
2. **Base fit of q** (per sex, one parameter, variants a and b each) to adenoma prevalence at screening or autopsy in average-risk people by age, ages 50 and above only: acceptance max |log error| < 0.40 over the groups kept (prevalence data are coarse). Otherwise the compartment is not usable and the line stops (recorded).
3. **Control-arm check (no drug):** the model's expected new adenomas over 3 years in a surveillance cohort (mean age about 58) against the placebo-arm recurrence rates of adenoma trials (control arms only, no effect read): acceptance |log error| < 0.5. Otherwise recorded as a known misfit and the held-out read is NOT run.
4. **Held-out read, aspirin on adenoma endpoint (independent of the colorectal incidence numbers used to calibrate c):** the promotion multiplier calibrated on WHS (C-085: 0.501 in variant a; variant b to be printed) predicts the adenoma ratio at 1 to 3 years in randomised aspirin adenoma trials (candidates AFPPS, UKCAP, to be screened design-only first, P0 before extraction). Rule for that step, written in a later amendment before any effect is extracted: inside the published 95 % CI of the trial ratio counts as passing; the no-effect and constant-0.80 rivals are reported; the verdict is NOT SEPARATED if they are inside too. The celecoxib trials (APC, PreSAP, SECT) are a second tier that needs its own calibration and is not used to calibrate aspirin.
5. **Sensitivity:** d fixed at 0.5x and 2x the value implied by q; variants a and b both.

## Declared limits
Poisson independence of clones; no adenoma-carcinoma split into advanced adenomas; surveillance cohorts are people with a past adenoma (higher clone count, not average risk): the check in rule 3 must condition on that or be called rough; polyp detection depends on colonoscopy quality; screening and prevalence data come from other decades and populations than SEER 2013-2017.
