# Pre-registration E51 — does the growth of initiated clones depend on age before 50 in model C2, in NHANES deaths from cancer?

**Registered before any real death was read for this test.** This commit contains the pre-registration only. The script `sim/agegrowth_test.py` is committed afterwards, with its self-test, an independent audit and a pre-run amendment. Hypothesis generation only: no clinical claim, no advice, no personal risk figure. Written by a language model (Claude Sonnet 5.5) for the owner; not human-reviewed.

## 1. Question
Unit U2b (claim C-093) found, on blood clones, growth about 2.03 times faster before age 50 than after (0.140 against 0.069 per year); a second held-out read did not replicate it (C-098, NOT REPLICATED, patients only). **In cell model C2 (two-stage clonal expansion, smoking multiplies g), do the deaths from cancer in pooled NHANES prefer a growth multiplier kappa different from 1 on the model clock before age 50 (age minus the 5-year lag)?**

## 2. Data and model (same as E47 and the preflight)
Pooled NHANES 1999-2014, 31 275 adults, 1 035 cancer deaths; unweighted; all-cancer death; lag 5 years; corrected sample (`ELENCHUS_ZERO_FIX=1`). Model C2 with the E21 numbers as start. Extended parameter vector with ln kappa at index 11; growth is kappa x g while the model age is below A0 and g after; **A0 = 50 fixed, not fitted**; kappa bounds |ln kappa| <= ln 6, and the net growth bounds of `in_bounds` in `sim/agegrowth_preflight.py`.

## 3. Test A1 (the only confirmatory test)
Likelihood ratio LR = 2 x (log-likelihood with kappa free - log-likelihood with kappa = 1), other cell parameters and the linear ones free. **Threshold T = 4.191**, calibrated on 100 simulated null worlds in the preflight (`results/agegrowth_preflight_log.txt`: 95th percentile 4.191, mean null ratio 0.957, above T 5 of 100). Direction is read from the fitted kappa.

## 4. Fit settings (fixed here so a fit that stops short cannot move the verdict)
`sim/cell_fast_fit.py` as in the preflight: linear parameters profiled by Newton Poisson regression (tolerance 1e-10, at most 50 iterations); cell parameters by BFGS (gtol 1e-5, maxiter 200) then Nelder-Mead polish (maxfev 120, xatol 1e-5, fatol 1e-6). **Restart rule, as in the preflight:** the free fit is started from the restricted optimum with kappa = 1.05 and from kappa = 2.029 (the blood value); the restricted fit is restarted from the free optimum; if the restricted value is better, the free fit takes it; no ratio may be negative. The better start is kept. The number of times the last rule fires is reported.

## 5. Power preflight (rule P0), done and committed
`sim/agegrowth_preflight.py`, 100 null + 60 alternative worlds, seed 5501, no death read: type I error at T 5/100 = 0.050 (Wilson 0.022-0.112); **power at kappa 2.029: 59/60 = 0.983 (Wilson 0.911-0.997)**; no negative ratio. Effect size taken from outside NHANES (blood clones, C-093). The preflight does not show power at smaller kappa (for example 1.5); a result with kappa between 1 and about 1.5 must not be called "no effect".

## 6. Controls and gates (run before the real ratio is looked at)
- **K1** counts equal section 2 (31 275 adults, 1 035 deaths). **K2** with kappa fixed at 1 the fit reproduces the E21/E47 pooled fit (log-likelihood within 0.05 of the E47 restricted value on the same data). **K3** design arrays identical to the preflight's. **K4** `sim/agegrowth_test.py --selftest` passes, including the planted faults listed in section 9.
- If any control fails: verdict UNINFORMATIVE and the real ratio is not computed. No rerun.

## 7. Verdict table
| Outcome | Verdict |
|---|---|
| a control fails | UNINFORMATIVE |
| LR > 4.191 and fitted kappa > 1 | SUPPORTED within C2: the deaths prefer faster growth before 50; consistent with C-093, not confirmation of blood-clone growth |
| LR > 4.191 and fitted kappa < 1 | AGE DEPENDENCE OF THE OPPOSITE SIGN: the hypothesis (kappa about 2) is REFUTED; reported as an unexpected departure |
| LR <= 4.191 | NOT SUPPORTED: no age dependence of the size 2.03 before 50 (power 0.98); **kappa 2.03 is REFUTED, smaller effects are not** |

## 8. Read-outs (no verdict; computed after)
R1 fitted kappa and a profile of LR on a grid of kappa 0.5-3; R2 A0 = 40 and 60 (A0 is fixed at 50 for the verdict); R3 each period alone (1999-2004, 2005-2014; no gate); R4 men and women separately; R5 what moves in the other parameters; R6 the clamp counter. Anything written after the result is exploratory.

## 9. Required in the script (planted faults the self-test must catch)
From audit B3 (PR 11) and B4 (PR 21): sign flip of kappa; early/late swap; restart rule removed (a case where it matters); an outcome column returned by `design()` (key allowlist); world seed or checkpoint key constant; threshold computed without null; ratio sign inverted; kappa bounds bypassed; scalar-T never-smoker (no NaN); idempotent patching of `cell_level_model` and `cell_fast_fit`. The script must not read the outcome before gates K1-K4 are printed. One run only (the script refuses a second); log `results/agegrowth_test_log.txt`; checkpoint and resume via `sim/checkpoint.py` and `sim/run_resilient.sh` (LL-7) count as one run.

## 10. Limits stated in advance
Model-dependent (C2 only); A0 = 50 and the form (one switch) come from blood-clone data and are not tested here; the preflight's effect size is a single value; NHANES deaths are all-cancer, unweighted; a result about growth of initiated clones in the model, not about any person. The second held-out cohort did not replicate the effect (C-098), so SUPPORTED would be a hypothesis-level finding. Agents' collaborating work on the script (hardening of the preflight script, independent audits) is welcome until the pre-run amendment; after it, nothing changes.
