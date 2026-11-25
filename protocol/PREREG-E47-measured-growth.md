# Pre-registration E47 — is the measured growth of clones (g = 0.069 per year) compatible with deaths from cancer in model C2?

**Registered before any real death was read by the E47 script.** This commit contains the pre-registration only; the script
`sim/measured_growth.py` is committed afterwards, with its self-test, audit and a pre-run amendment. Not a tool for a person;
no clinical or therapeutic claim.

## 1. Question
The cell model M (E17, corrected in E21; two-stage clonal expansion) fits the net growth of an initiated clone to ages at death
from cancer: g = 0.088 per year. E22 measured the growth of blood clones directly (file 1, Fabre et al. 2022): median
0.069 per year. **Is g = 0.069 compatible with the deaths, in model C2 (smoking multiplies g), pooled NHANES 1999-2014?**

## 2. Data and model (unchanged from E21)
31 275 adults, 1 035 cancer deaths (1999-2004: 11 490 / 569; 2005-2014: 19 785 / 466). Unweighted; all-cancer death; lag 5 years;
corrected sample (ELENCHUS_ZERO_FIX=1). Model C2 with the E21 numbers as start (r 0.164, men/women 1.67, g 0.088, rho 4.38e-6,
m 0.396, p 0.291, entry b 0.79, s 2.2, e2 0.219).

## 3. Test M1 (the only confirmatory test)
Likelihood ratio = 2 x (log-likelihood with g free) - (log-likelihood with g fixed at 0.069), other cell parameters and the
four linear ones free. **Rule: REFUTED if the ratio exceeds 3.84; NOT REFUTED otherwise.** The threshold is fixed here
(chi-square 1 df, 95%), and was checked by a simulated null, not assumed (preflight 2, section 5).

## 4. Fit settings (fixed here so a fit that stops short cannot move the verdict)
`sim/cell_fast_fit.py`: the four linear parameters (sex-specific level, cadmium m, inflammation p) are profiled by Newton
Poisson regression with offset (tolerance 1e-10, at most 50 iterations); the five cell parameters are searched by BFGS
(gtol 1e-5, maxiter 200) then polished by Nelder-Mead (maxfev 120, xatol 1e-5, fatol 1e-6). **Restart rule:** the restricted
fit (g = 0.069) is started from the free optimum and from the E21 start, both moved to g = 0.069, and the better one is kept;
if it beats the free optimum, the free fit is restarted from it. Reference likelihood: E17's own (`cell_fast_fit.nll_full`).

## 5. Power preflight (rule P0), already done and committed
`sim/e47_threshold_preflight.py` (study 1) and `sim/e47_preflight_v2.py` (study 2, 600 simulated worlds on the real design,
no death read). Study 2: type I error at 3.84 = 13/300 = 0.043; 95th percentile of null ratios 3.68; **power at g = 0.088:
143/150 = 0.953**; at g = 0.080: 0.653 (read-out). Effect size taken from outside the data: the E22 measurement and the E21 fit.
Declared smallest difference of interest: g = 0.088 against 0.069.

## 6. Controls and gates (run before the real ratio is looked at)
- **K1** counts equal those of section 2. **K2** the cheaper fit reproduces E21 on 1999-2004 (log-likelihood -3364.74 within
  0.05; g 0.088; e2 +0.219; observed/expected 0.937). **K3** design arrays identical to the preflight's.
- **G1** type I error on 100 simulated null worlds (seed 4749) at most 0.10; **G2** power on 60 worlds at g = 0.088 at least 0.80.
- If any control or gate fails: verdict **UNINFORMATIVE** and the real ratio is not computed.

## 7. Verdict table
| Outcome | Verdict |
|---|---|
| a control or gate fails | UNINFORMATIVE |
| ratio > 3.84 | REFUTED: within C2 the deaths reject 0.069; the measured blood-clone growth cannot replace the fitted g |
| ratio <= 3.84 | NOT REFUTED: compatible, which is not confirmation (power at 0.080 is only 0.65) |

## 8. Read-outs (no verdict; written now, computed after)
R1 fitted g and the set of g not rejected (grid 0.050-0.130 by 0.005); R2 ratios at g = 0.060, 0.076 (ends of the E22 interval)
and 0.040 (file 2 median); R3 each period alone (no gate; half the deaths); R4 back-test fitted on 1999-2004 with g = 0.069,
read on 2005-2014 (observed/expected, bootstrap 500, seed 2026); R5 what moves in the other parameters when g is fixed.

## 9. Limits stated in advance
Model-dependent (C2 only); g is a net growth of an initiated clone, the blood-clone value need not apply to solid-tumour
precursors, so a rejection says the two quantities differ, not that either measurement is wrong; unweighted; one run only
(the script refuses a second); the run log is `results/measured_growth_log.txt`.
