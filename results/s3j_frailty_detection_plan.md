# S3j: subject-level risk and detection in the adenoma compartment (plan and rule, frozen before the script is run)

Written 2026-11-28 by a language model, not reviewed by a human. Owner: "continue sur a et c et après b" (aspirin angle 3, option (a) after C-087). Script `sim/s3j_frailty.py` (self-test first). No clinical claim. Not a drug test: it asks only whether the S3d rule 3 misfit (predicted 1-5 % new lesions in 3 years against 49-61 % observed) can be removed by a subject-level risk and a detection probability.

## Model (declared)
- Base (r, g, rho) of variants a and b from `sim/s3c_colon.py`, not refitted. Established-clone mean A(T) as in S3d. Two risk groups: weight 1-h with initiation multiplier k_lo, weight h with k_hi, constrained so the population mean multiplier is 1 ((1-h) k_lo + h k_hi = 1, k_lo >= 0.05): the cancer curve is unchanged by construction.
- Detection: each established clone is found at colonoscopy with probability p_d (per lesion). Observed prevalence P(T) = sum_g w_g (1 - exp(-p_d k_g A(T; q))). q is refitted per sex to the prevalence data (S3d inputs), acceptance max |log error| < 0.40 as in S3d rule 2.
- Surveillance cohort = people with at least one lesion detected and removed at baseline (age 58, sensitivity 55-62). Posterior group weight proportional to w_g (1 - exp(-p_d k_g A(58))). Recurrence at 3 years = detection of any lesion missed at baseline (probability 1 - p_d each) or newly established: R = sum_g post_g (1 - exp(-p_d k_g [(1 - p_d) A(58) + A(61) - A(58)])).

## Grid (a sensitivity axis, nothing fitted to rule 3)
h in {0.05, 0.10, 0.20}; k_hi in {2, 3, 5, 8, 12}; p_d in {0.7, 0.8, 0.9} (per-lesion sensitivity, an assumed axis, not read from a source here); cells with k_lo < 0.05 skipped.

## Rule (frozen)
1. **Self-tests before any fit:** h = 0 or k_hi = 1 reduces to S3d (same A, same recurrence formula with p_d = 1 gives the S3d number); weights sum to 1 and the mean multiplier is 1; p_d = 1 and no frailty gives P = 1 - exp(-A); recurrence rises with k_hi; a planted q recovered from noise-free synthetic prevalence for a given cell.
2. **For each cell and sex:** refit q, require prevalence acceptance (max |log error| < 0.40).
3. **Control-arm check (S3d rule 3 unchanged):** R within |log error| < 0.5 of both placebo values 0.607 (APC) and 0.493 (PreSAP) at age 58. A cell "reaches" rule 3 if both sexes pass.
4. **Reading rule:** if no cell reaches rule 3, the colorectal adenoma line stops (recorded, option (b) of the C-087 screen exhausted). If some cells reach it, they only show that the misfit can be removed by free structure with an assumed p_d and a risk split that is not identified; the held-out aspirin adenoma read stays NOT RUN until a design-only screen and P0 of AFPPS and UKCAP is done, and the claim is "reachable, not supported". No rule is changed after the numbers are seen.

## Declared limits
Two groups only; Poisson clones inside a group; surveillance cohort definition is a simplification (no history of multiple polyps, no family history, no polyp size); persistence of incompletely removed lesions is folded into p_d; the placebo arms are not aspirin-free in all participants; p_d is an assumed axis.
