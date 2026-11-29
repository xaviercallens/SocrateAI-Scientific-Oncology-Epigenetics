# Unit U2b: age-dependent growth of blood clones, tested on prevalence by age with a held-out younger cohort (plan and rule, frozen before the new data are retrieved)

Written 2026-11-29 by a language model, not reviewed by a human. Owner: "fais c et après b" (options of iteration 120). Follows `results/unitval_plan.md` and C-091 (constant growth equal to the late-life measurement fails). Script `sim/unitval_u2b.py` (self-test first). No clinical claim. Written before the search for age bands under 60 (option c) returns anything.

## Mechanism
Net growth of a clone depends on the attained age a of the person: s(a) = s_late + (s_early - s_late) w(a), w(a) = 1 / (1 + exp((a - A0) / 5)). Division rate alpha = 1 per year, death rate alpha - s(a). Size law of the time-varying birth-death process (Kendall 1948): P(size >= n at T, started at u) = (e^(-rho) / W) (1 - 1/W)^(n-1), rho = -integral of s from u to T, W = e^(-rho) [1 + integral from u to T of (alpha - s) e^(rho(u, t)) dt]. Prevalence = 1 - exp(-theta x integral over u of that probability), n = ceil(2 x VAF x N), N = 100,000.
- **Fixed, not fitted:** s_late = 0.069 (measured in old age, C-042; sensitivity 0.040). The late growth is therefore reproduced by construction and is not evidence.
- **Not identified, a sensitivity axis:** A0 in {40, 50, 60}; primary A0 = 50. No fit of A0.
- **Free:** theta and s_early (two numbers, the same count as the rival).
- **Rival:** constant growth, theta and s free (U2 Test B).

## What I already know (declared)
From C-091 and the agents' summaries: the Jaiswal bands; that constant growth of about 0.14 fits them; that one source states about 0.15 per year early against about 0.06 late; that a small cohort reports about 2.5 % in its youngest band. I have not seen band values under 60 from a large cohort.

## Rule (frozen)
1. **Self-tests:** s_early = s_late reproduces `cellmodel/clones.py` (relative difference under 1e-3); A0 very large gives constant s_early, very small gives constant s_late; the size law agrees with a simulation of the time-varying process; planted theta and s_early recovered from noise-free synthetic prevalence.
2. **Calibration** on the U2 primary cohort (Jaiswal 2014, bands 60 and over, as in C-091): theta and s_early minimising the maximum |log error|, for each A0; s_early searched in 0.07 to 0.60. Accepted if the maximum |log error| < 0.69. The rival is calibrated the same way (theta, s).
3. **Hold-out cohort:** among cohorts other than the primary with a stated detection threshold, at least two bands under 60 and at least one band at 60 or over, the one with the largest sample. If option c finds none, the fallback is the cohort already retrieved with the most bands under 60 (declared weaker: small, and its fit summary was seen).
4. **Hold-out read (shape):** growth numbers frozen from step 2; theta alone recalibrated on the hold-out cohort's band containing age 65 (nearest band at 60 or over if none); its detection threshold used. Predicted prevalence in every band under 60. Passes if all are within |log error| < 0.69. Same read for the rival.
5. **Verdict:** SUPPORTED AND SEPARATED if the mechanism passes steps 2 and 4 at the primary A0 and the rival fails step 4. NOT SEPARATED if both pass. FAIL if the mechanism fails step 2 or 4 at the primary A0 (said which). NOT ASSESSABLE if there is no hold-out cohort. Other A0 and s_late 0.040 are reported and do not change the verdict.
6. **Identifiability, reported:** the range of s_early with maximum |log error| < 0.69 in step 2; flagged "not identified" if its upper end is more than 3 times its lower end.
7. **Reported only, not a verdict:** s_early against the early-life growth stated by the sources (a seen number, itself model-based).

## Declared limits
One fitness class; age-dependence by attained age, not by clone size or clone age (a rival reading not tested here); cohorts differ in genes covered and depth, which a recalibrated theta absorbs only in part; band values extracted by agents, not human-checked; bands with zero prevalence or under 18 left out as in U2.
