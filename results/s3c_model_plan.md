# S3c: a dedicated colorectal model for aspirin, plan and rule (frozen before the script is run)

Written 2026-11-27 by a language model, not reviewed by a human. Owner: "oui construit un modèle dédié" (option c of the P0 decision, C-083). Script `sim/s3c_colon.py` (self-test before any fit). No clinical claim.

## What it is
The two-stage clonal expansion engine of C2 (initiation r, clone growth g, conversion rho; ODE dz/ds = rho - g z - z^2, backward from attained age T, H(T) = integral of r(s)(-z) ds), with time-varying coefficients, **refitted to colorectal cancer only**: the base parameters (ln r, ln g, ln rho per sex) are fitted to SEER colorectum age-specific incidence 2013-2017 (`results/s3c_seer_colon_incidence.json`, 12 age groups, each sex). Aspirin multiplies one slot (initiation, promotion or conversion) by exp(-c) while it is taken.

## Why it can differ from C2
C2 was fitted to lung deaths of smokers and could not give a late-only aspirin effect (C-082). In a colon fit, initiation is expected to act with a long delay; whether it does, and how big the early part is, is read from the model, not assumed.

## Rule (frozen)
1. **Base fit acceptance:** maximum absolute log error between fitted and SEER rate over the 12 age groups under 0.15 for each sex. Otherwise the model is not usable and the run stops there (recorded).
2. **Self-tests before any fit:** no effect gives ratio 1 for the three slots; zero years of treatment gives 1; constant coefficients with g = 0 and small rho give H = r rho T^2 / 2; the fit recovers planted parameters from noise-free synthetic rates.
3. **Calibration (one number per slot):** c set so that the WHS colorectal ratio over years 0-17.5 equals its published point value 0.80. Design from `results/s3_round3_extracted.json` (women, mean age 55, minimum 45, 9 years on aspirin).
4. **Consistency reads (all numbers SEEN, so this is not a test):**
   - WHS after 10 years: published 0.58 (0.42-0.80); window years 10-17.5.
   - ASPREE-XT colorectal, 0-8.6 years: published 1.01 (0.84-1.21); ages from 70, mean 75.1, men 0.436, 4.7 years on aspirin.
   - A slot passes if both predictions are inside their published 95 % CI.
5. **Rivals:** constant effect (late = 0.80); no effect (1.0). If the model and the constant rival are both inside, the verdict is "NOT SEPARATED".
6. **Sensitivity:** calibration at 0.67 and 0.97 (CI ends of the WHS overall ratio); WHS years on aspirin 10 instead of 9; minimum age 40 and 50.
7. **Output for a future registered test, no target:** for each slot, the incidence ratio by 5-year period after 5 and 10 years of aspirin from age 55, scaled to a 0.80 overall ratio, and the control-arm events needed for 80 % power (Wald, alpha 0.05).

## Declared limits
All three colorectal numbers are seen (WHS from the literature review, ASPREE-XT likewise): this is a consistency read. WHS is women with every-other-day 100 mg and opt-in post-trial follow-up; ASPREE is age 70 and over with discontinuous exposure. Colorectum is treated as one site (colon and rectum together), no polyp stage, no screening or colonoscopy effect, no mismatch-repair or PIK3CA split, no competing death. SEER 2013-2017 is a recent cohort of rates applied to people born decades earlier. CAPP2 (Lynch) is excluded: a different base risk.

## Round 2 (added after round 1 failed rule 1; decided after seeing the fit residuals, no aspirin number involved)
Round 1 run (`results/s3c_colon_log.txt`): max |log error| 0.247 (men), 0.307 (women): rule 1 failed, the run stopped. Diagnostic (`results/s3c_colon_fit_diagnostic.txt`): the error is concentrated at ages 50-54 (-0.25 and -0.31); all other groups are within 0.14. SEER rates jump from 36 to 69 per 100,000 (men) between 45-49 and 50-54, the age screening starts, a detection artifact a smooth model cannot produce. **Deviation, disclosed:** this rule change follows a look at the residuals.
- **Round 2 rule 1:** the 50-54 group is left out of the base fit (11 groups per sex); acceptance unchanged: max |log error| under 0.15 on the groups kept. The error at 50-54 is printed as a known misfit.
- Rules 2 to 7 unchanged. Flag `--round2`. If round 2 fails, the model is not usable and the colorectal track stops with that recorded.

## Round 3, two variants run in parallel (owner: "fait a et b en parallèle", 2026-11-27; rules frozen before either run)
Round 2 failed for women (0.195, `results/s3c_colon_round2_log.txt`, claim C-084). Both variants are second and third changes of the fitting rule made after seeing residuals: **forking paths, disclosed**. The aspirin rules (3 to 7) are unchanged and run only if the variant's base fit is accepted.
- **Variant a (`--round3a`):** base fit on ages 55 and above only (7 groups per sex, 57 to 87), same 3 parameters, acceptance max |log error| < 0.15 on those groups. Limit: WHS enters at 45, so its early years use the model below the fitted range; the misfit at younger ages is printed.
- **Variant b (`--round3b`):** 4 parameters per sex, ln r linear in age (r(s) = r0 exp(k (s-50)/10)), 50-54 left out as in round 2 (11 groups), acceptance unchanged. Aspirin on initiation multiplies this age-dependent r.
- **Reading rule for the pair:** a variant that is accepted and passes both consistency reads is a candidate form, not a result; if both pass, they are reported as not separated (the data cannot choose between them). If the two give different verdicts on the aspirin reads, that is reported as dependence on the base form. If neither base fit is accepted, the colorectal model stops.
