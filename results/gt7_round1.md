# G-T7 round 1: four mechanisms against the published curves

Drafted 2026-11-26 by a language model, not reviewed by a human. Hypothesis generation only. No clinical claim, no treatment advice. All numbers are deterministic model calculations; no NHANES outcome data were read.

Gap addressed (claims C-069, C-070): a growth-only action with a fixed lag leaves about 80 % of the smoking excess at 10 years after stopping (published 36.9 %) and predicts an aspirin cancer-death OR of 0.925 from year 5 (published 0.63).

Intervals used (fixed before any fit).
- Calibration: rem1 [64.1, 98.2], rem5 [45.7, 67.3], rem10 [28.3, 47.9], rem15 [20.2, 34.3] (percent of the smoking excess remaining 1, 5, 10, 15 years after stopping, stop age 50); asp_inc3 [0.66, 0.88]; asp_death_all [0.76, 0.96].
- Held-out: halflife_u50 [4.886, 9.074] (point 6.98 years, +-30 %); halflife_o70 [9.093, 16.887] (point 12.99 years, +-30 %); asp_death_y5 [0.49, 0.82] (point 0.63).
- The +-30 % on the half-lives is a declared tolerance chosen by the workflow, not a published interval. It is not part of the fixed pass rule.

## Summary table

| Mechanism | Calibration (6 targets) | Held-out (3 targets) | Mechanical verdict |
|---|---|---|---|
| lethal | 4 of 6 inside (rem1 and asp_death_all outside) | 1 of 3 inside | UNREACHABLE (calibration cannot be met) |
| regrate | 2 of 6 inside (all four shares outside) | 1 of 3 inside | UNREACHABLE (calibration cannot be met) |
| depfrac | 6 of 6 inside | 2 of 3 inside (halflife_u50 outside) | REFUTED AS A DESCRIPTION (calibrates, fails a held-out target) |
| convert | 6 of 6 inside | 0 of 3 inside | REFUTED AS A DESCRIPTION (calibrates, fails a held-out target) |

Every mechanism used at most two extra numbers. No mechanism passes. Reference: the growth-only C2 gives asp death OR from year 5 of 0.925.

## 1. lethal

Reading. The exposure changes how lethal a malignant cell is at the moment it arises (stage or aggressiveness at arrival), not only how fast initiated clones grow. Death follows after a spread of lags, so the lethality part of the excess disappears once malignancies that arose under exposure have all died or been diagnosed, while the clone-size part (g) persists. In the aspirin reading, lethality is tied to the same lambda as exp(-c)^lambda.

Extra numbers (2). lambda 2.9185, kappa (Gamma shape of the lag) 22.0944. The smoking e2 was re-solved (0.1156), so the smoking multiplier on g is 1.1226 against 1.2450 in C2, under the constraint current-smoker RR at 60 = 1.9753 (the model's own value; the task text said about 2.05). Loss 0.22780. Fit on stop age 50 only; a sensitivity fit on stop ages 40/50/60 gave lambda 2.7712, kappa 8.1524, loss 0.48759.

Calibration (value, interval, inside).
- rem1 100.0, [64.1, 98.2], no
- rem5 64.7, [45.7, 67.3], yes
- rem10 34.4, [28.3, 47.9], yes
- rem15 30.4, [20.2, 34.3], yes
- asp_inc3 0.76, [0.66, 0.88], yes
- asp_death_all 0.578, [0.76, 0.96], no

Held-out (read after the freeze).
- halflife_u50 5.43 y, [4.886, 9.074], yes
- halflife_o70 6.25 y, [9.093, 16.887], no. Ratio 70/40 is 1.15 against 1.86 published, so nearly flat by age.
- asp_death_y5 0.180, [0.49, 0.82], no (overshoots; C2 gave 0.925)

Mechanical verdict. UNREACHABLE: two calibration targets sit outside their intervals at the loss optimum.

Why. The smoking shares and the aspirin death OR pull the single lambda apart. Shares alone are fitted by lambda 3.056, kappa 1.285 (shares 88.1, 51.1, 35.4, 29.4), but then the aspirin overall OR is 0.429. Aspirin alone needs lambda 0.24 to 0.36 (OR 0.85), which leaves the shares near C2 (about 100, 88, 70, 58). The compromise misses both. The share at 1 year is structurally 100 % for any kappa above about 3.

Rival lagdist (kappa only, lambda 0). Kappa 1.0000 (at the lower bound), loss 1.45807 against 0.22780. Its 10- and 15-year points (74.6, 62.3) are outside the intervals and its half-lives are 16.89 and 26.26 y. It does not fit equally well.

Identifiability. Neither profile is flat by the script's test (lambda profile loss range 0.228 to 1.458; kappa profile 0.228 to 0.496). In practice kappa is weakly identified above about 6 (64 % of the kappa grid lies within 0.05 of the minimum), and the sensitivity fit moves kappa from 22.09 to 8.15. Lambda is identified; kappa is not.

Critic's problems (builder's result stands; critic found no leak and the log reproduced byte for byte).
- Verdict is robust: a 31x14 grid of (lambda, kappa) with e2 re-solved had 0 cells meeting all four share intervals and the aspirin interval. Rival with kappa below 1 gives loss 1.31 to 1.40, still far worse.
- The verdict is conditional on tying aspirin lethality to the same lambda. Decoupling it (lambda_a 0.358 at the frozen kappa) gives aspirin overall 0.85 and year-5 OR 0.70 (inside 0.49-0.82), but that is a third extra number and excluded by the two-number rule. The correct reading is "UNREACHABLE with one shared lethality exponent", not "lethality cannot work".
- Identifiability statement overstated (see above): "lambda identified, kappa not".
- Selftest gaps: the independent quadrature check does not cover the aspirin path with lambda above 0; no check of Gamma normalisation or variance; no closed-form limit at lambda above 0. Planted faults (Gamma shape in the pdf only, lethality persisting after stopping, aspirin sign flip, 2 % lag-scale error) were caught; dropping the sex factor passed, which is harmless.
- Not data-driven choices that should be stated as assumptions: e2 re-solved to a model-derived RR (1.9753), not a published number; the sensitivity fit applies the same pooled shares at stop ages 40 and 60 as at 50, forcing age flatness; the 25 % band the builder used on half-lives was invented (the round uses +-30 %).
- The aspirin death-OR calibration target is partly circular with the held-out year-5 OR (same trials).

Selftest. PASS. The exact path (lambda 0, kappa infinity) reproduces C2, gt2 and gt3 to 1e-9 or better; kappa 2000 within 1e-3; the spec's kappa 40 within 1e-3 is not met literally (differences 1.8e-3 and 2.7e-3, the real effect of a 0.79 y lag sd) and was tested at 5e-3, stated in the selftest.

Files.
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/sim/gt7_lethal.py
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_lethal_log.txt
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_lethal_selftest.txt

## 2. regrate

Reading. Initiated clones regress when the promoter level falls: the growth advantage added by the exposure is partly reversed at a rate proportional to the size of the fall (clearance of clones after smoking stops; aspirin read as a partial fall in promoter at randomisation), and death follows after a spread of lags.

Extra numbers (2). d = 0.0586 per year; kappa = 1.000 (at its lower bound). Aspirin multiplier exp(-c) = 0.6509 (c 0.4293, calibrated on incidence OR 0.76). The fit is on the edge of the biology guard (share must not go below 0) and at the kappa bound. Loss 62.965. The guard-off fit (d 0.1259, kappa 1.000, loss 20.697) was not accepted because its smallest share is -26.5 %.

Calibration.
- rem1 98.8, [64.1, 98.2], no (just outside)
- rem5 82.7, [45.7, 67.3], no
- rem10 59.3, [28.3, 47.9], no
- rem15 41.2, [20.2, 34.3], no
- asp_inc3 0.76, [0.66, 0.88], yes (exact by calibration of c)
- asp_death_all 0.9069, [0.76, 0.96], yes

Held-out (computed once, in the final run; calibration failed, so they do not rescue the mechanism).
- halflife_u50 9.77 y, [4.886, 9.074], no
- halflife_o70 15.40 y, [9.093, 16.887], yes
- asp_death_y5 0.8453, [0.49, 0.82], no (just outside)
- Half-life ratio 1.58 against 1.86 published.

Mechanical verdict. UNREACHABLE (calibration cannot be met). The critic notes the label should be "unreachable on calibration", not "refuted as description", because the latter is for a mechanism that does fit calibration.

Why. (a) The guard is infeasible for d of 0.1 or more at every kappa on the grid; the constant-rate regression overshoots below the never-smoker rate 15 to 30 years out. (b) With the guard off, the best fit still misses 1 y (98.3) and 5 y (75.5) (10 y 43.9 and 15 y 20.8 inside). (c) The 1-year share of about 81 cannot be reached with a 5-year mean lag; even an exponential lag gives about 99 %.

Rivals. lagdist (kappa only, d 0): kappa 1, loss 192.2, shares 99.3, 89.4, 74.3, 62.1. Post-stop growth drop with fixed lag: loss 130.9, shares 100, 100, 66.8, 44.7. regrate beats both on loss (by 129 and 68, above the 3.84 bar) without reaching calibration itself. Sensitivity mode "present" (only clones present at the fall regress): d 0.0599, kappa 1, loss 61.458, shares 98.8, 82.6, 59.0, 40.8; same failure.

Identifiability. Both numbers sit on a bound (kappa at 1; d set by the guard), so "not flat" is an artefact of the bound and a barrier on a 0.05 grid, not evidence of identification. d and c are strongly coupled in the aspirin calibration (c 0.871 at d 0, 0.463 at 0.05, 0.242 at 0.15, 0.091 at 0.5).

Critic's problems (builder's numbers reproduced byte for byte; no leak found).
- Structural: the aspirin side does nothing. With c recalibrated to incidence OR 0.76, the treated growth g_eff is fixed whatever d is. Death OR from year 5 is identical to 5 digits for d = 0, 0.05, 0.0586, 0.15, 0.5 (0.92527 fixed lag, 0.84533 at kappa 1, 0.88584 at kappa 3). The aspirin death OR is a function of kappa alone, the same as the lag-only rival. The claim that one regression term addresses both gaps is false; the aspirin gap is addressed only by the lag shape.
- The biology does not match the computation: at d 0.0586, g_eff after stopping is +0.0736, still positive, so no clone actually regresses. The calculation is a permanent growth drop of about 0.0147 per year for every clone alive after the stop, including clones initiated after it. This is effectively the second rival plus an exponential lag, which is why the guard binds.
- Bound dependence: lowering the kappa bound to 0.2 sends kappa to 0.2 (loss 28.9, d 0.054, shares 95.3, 73.8, 52.3, 36.7, still failing calibration) but moves the held-out year-5 OR to 0.776, inside 0.49-0.82. The kappa-only part of the result is bound-dependent.
- Selftest gaps: the aspirin on-period fall is never checked against an independent solution; removing d from the aspirin growth altogether still printed SELFTEST PASS; no test asserts that d changes any aspirin quantity.
- The d profile grid (step 0.05) is coarser than the feasible range, so the profile minimum (75.7) is 12.7 above the true minimum (63.0).
- The half-life stop ages 40 and 70 are proxies for age groups and arbitrary.

Selftest. PASS. d 0 with fixed lag reproduces C2 to 2.2e-16; the closed form for a period with negative growth matches the ODE to 1e-11; aspirin calibration at d 0 equals gt3 (c 0.871246, death OR from year 5 0.925274).

Files.
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/sim/gt7_regrate.py
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_regrate_log.txt
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_regrate_selftest.txt

## 3. depfrac

Reading. A fraction f of the initiated clones is promotion-dependent: it dies out when the promoter is withdrawn (smoking stops; aspirin begins). The rest is autonomous and keeps the g-lever behaviour of C2. Death follows after a spread of lags.

Extra numbers (2). f = 0.2484; kappa = 1.166. Aspirin multiplier on g exp(-c) = 0.9807 (c 0.0194). Loss 1.765 (smoking 1.764, aspirin death 0.001). Fit on stop age 50 only; loss is squared deviations scaled by interval width/3.92.

Calibration.
- rem1 86.8, [64.1, 98.2], yes
- rem5 52.1, [45.7, 67.3], yes
- rem10 36.2, [28.3, 47.9], yes
- rem15 29.2, [20.2, 34.3], yes
- asp_inc3 0.76, [0.66, 0.88], yes
- asp_death_all 0.849, [0.76, 0.96], yes

Held-out.
- halflife_u50 3.22 y, [4.886, 9.074], no (published point 6.98)
- halflife_o70 10.22 y, [9.093, 16.887], yes (published point 12.99)
- asp_death_y5 0.800, [0.49, 0.82], yes, but near the upper edge (point 0.63)

Mechanical verdict. REFUTED AS A DESCRIPTION: calibrates, fails a held-out target (halflife_u50 under the declared tolerance). The builder left the half-lives without a verdict because no published interval was retrieved; the critic (breaks = true) holds that a missing interval must not be read as a pass, and that under the declared tolerance this is a held-out failure.

Rivals. lagdist (kappa only, f 0): loss 192.208, shares 99.3, 89.4, 74.3, 62.1; extending it below the kappa bound only lowers its loss to 129. The critic computed the closer rival, f alone with the fixed 5-year lag: best f 0.25, loss 13.3 against 1.77 (9.8 with kappa 40), a difference above 3.84, so the second number is needed. The lethal rival was not built in this script, so depfrac versus lethal on aspirin is untested here.

Identifiability. f is identified from below (loss minus minimum 6.8 at f 0.20) but its upper side is bounded by a constraint, not the loss: all grid points with f of 0.30 or more are unreachable because incidence OR 0.76 would need c below 0 (boundary f about 0.256; the fit sits at 0.2484, so the aspirin effect is almost entirely the instant removal and the g lever is nearly unused). Kappa is weakly identified (within 3.84 for kappa 1.0 to 4.7; 9 of 20 grid points, the flat rule needs 10, so "not flat" hinges on one grid point). Optimum 1.17 is interior (loss rises below 1: 2.82 at 0.7, 4.5 at 0.5, 7.7 at 0.3).

Critic's problems (log reproduced byte for byte; no leak).
- The half-life miss is not a choice of proxy stop age: stop 30/35/40/45 give 1.32/2.23/3.22/4.28 y, none reaches 6.98; stop 70/75/80 give 10.2/10.5/9.9, none reaches 12.99. The model 70-versus-40 half-life ratio is 3.2 against 1.9 published.
- The held-out aspirin OR of 0.800 is inside only because the interval is wide on the upper side. Recalibrated with windows 6, 8, 10, 12 years it is 0.813, 0.800, 0.790, 0.783. The time pattern (0.85 overall to 0.80 from year 5) is far weaker than published (0.85 to 0.63).
- Selftest does not test the mechanism for f above 0: tests (a), (a2), (a3) run at f = 0. Planted faults (removal factor (1-f)^2; removal in start mode; controls given the removal) all passed; only a wrong Gamma scale was caught. The critic checked the implementation against an independent ODE with a jump at three points to 1e-8, so the code is right, but the selftest does not prove it.
- The code implements binomial thinning of every initiated cell, not removal of a fraction of whole clones as the docstring says. In expectation the hazard falls by about f in both readings, but f is not a clone fraction. Thinning also hits baseline clones, so shares go negative for f above about 0.3 (-58.5 % at f 0.8); at the fitted f the share stays positive.
- Kappa changes the death-age curve of everybody, but the other C2 numbers were fitted with the fixed 5-year lag and not refitted: never-smoker hazard with kappa 1.166 is 1.4 to 7.7 % above C2 at ages 30 to 90.
- Calibration is reached partly by structure: f from smoking alone (0.248) and from aspirin alone (0.226 at kappa 1) agree, a mild consistency point, not a held-out test. Aspirin death OR 0.85 is reachable only at kappa 1; no f works for kappa of 2 or more, so the common-f result depends on kappa sitting at its bound.
- Frozen fit at stop 40: shares 81.0, 36.1, 19.9, 14.4 (5, 10, 15 y outside the pooled intervals); at stop 60 only the 15 y share (38.7) is outside. Those intervals belong to pooled cohorts, so this is not a pass-rule item.

Selftest. PASS (f 0 and fixed lag reproduce C2, gt2_prediction and gt3 to 1e-9 or better; kappa 40 is close to C2 but not exact, max 1.6 points).

Files.
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/sim/gt7_depfrac.py
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_depfrac_log.txt
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_depfrac_selftest.txt

## 4. convert

Reading. The exposure also acts on the conversion of a clone cell to a malignant cell (rho), not only on clonal growth, so part of the exposure effect is a rate that stops at once when exposure stops. The lag is spread.

Extra numbers (2). u = 0.4604 (fraction of the action that persists in the growth lever); kappa = 1.2094. Smoking: g x 1.125, rho x 1.434 (b_s 0.3604, a 0.783), current-smoker RR at 60 held at the C2 value 1.9753. Aspirin: G-T3 lever c = 0.8712 (g x 0.418 at u = 0); at the fitted u, g x 0.625 and rho x 0.901, incidence OR 0.7600 exactly. Calibration loss 3.638 (C2 258.526; rival lagdist 192.270 at kappa 1.0000). Standard errors in the loss were taken from the published intervals, the builder's choice.

Calibration.
- rem1 86.6, [64.1, 98.2], yes
- rem5 50.1, [45.7, 67.3], yes
- rem10 35.2, [28.3, 47.9], yes
- rem15 30.2, [20.2, 34.3], yes
- asp_inc3 0.76, [0.66, 0.88], yes (exact by construction)
- asp_death_all 0.8889, [0.76, 0.96], yes

Held-out.
- halflife_u50 4.09 y, [4.886, 9.074], no (ratio to published 0.59)
- halflife_o70 6.24 y, [9.093, 16.887], no (ratio 0.48)
- asp_death_y5 0.8331, [0.49, 0.82], no (marginal; growth-only C2 gave 0.925)

Mechanical verdict. REFUTED AS A DESCRIPTION: calibrates, fails all three held-out targets. The order of the two half-lives is right.

Rivals. lagdist alone (u 0): loss 192.27 against 3.64, misses all four shares. A side fit with conversion only and kappa 40 (u 0.4841, loss 9.93) misses the 1-year share (100.0), so the early drop needs the wide lag. The critic notes the rival sits on the kappa bound at 1; below 1 its loss falls to 151.8 at 0.3, still more than 140 above the mechanism.

Identifiability. The profile in u is sharp (range 188.6; within 3.84 only for u 0.40 to 0.50). Kappa is weakly identified: the minimum sits on the lower bound and kappa 1 to 4 are all within 3.84; the exponential lag has sd about 4.5 years. A u-only model with kappa fixed at 1 has loss 3.88 against 3.64, so in substance the mechanism has one effective extra number plus a lag shape.

Critic's problems (log reproduced byte for byte; 28 selftest checks; no leak).
- Not circular: two free numbers fit five targets with the RR at 60 pinned to C2 by a constraint that does not look at the targets.
- Robust to the optimiser: across 27 grid points (u 0.30-0.65, kappa 1-40) where all calibration targets are inside their intervals, the minimum asp_death_y5 is 0.826 (still above 0.82) and the maximum half-lives are 5.44 (stop 40) and 8.00 (stop 70) against 6.98 and 12.99. Nothing calibration-feasible reaches the held-out targets.
- The aspirin miss is marginal (0.833 against 0.82) and could flip with a finer search or another weighting. The half-life miss is not marginal, but the 30 % tolerance is not in the fixed pass rule; the record should say so. The verdict does not depend on it.
- Selftest gaps: check 5c is weak (reads 100.0 for kappa 3, 10, inf); 3d has a 25 % tolerance and does not check the aspirin side at u = 1 or finite kappa; no independent check of aspirin death OR with a finite-kappa lag. The critic's independent quadrature check of the Gamma lag at the frozen fit (T 51, 55, 65) agreed to about 0.06 %, so these are test gaps, not bugs.
- Spec deviations: RR at 60 is 1.9753, not "about 2.05" (kept as computed); at u = 0 the RR constraint is not enforced; "C3 reproduces its own E17 fit" could not be re-fitted without NHANES outcome data, so the u = 1 limit was checked against the repository's C3 slot (1e-9) and ODE integration (1e-6). E17's logged C3 and C2 smoking multipliers imply RR 1.60 and 2.03 at age 60, so they are not interchangeable here.
- Part of the evidence (E17 C2 against C3) was already seen, so the test is not clean.

Files.
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/sim/gt7_convert.py
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_convert_log.txt
- /home/xavkal/SocrateAI-Scientific-Oncology-Epigenetics/results/gt7_convert_selftest.txt

## Reading of the round

What the round says. No mechanism passes the rule. Two (lethal, regrate) cannot reach calibration at all within two extra numbers. Two (depfrac, convert) calibrate on the smoking decay and the aspirin overall death OR, but both predict half-lives that are too short, particularly for the under-50 group (3.22 and 4.09 y against 6.98), and so fail a held-out target under the declared tolerance. The common feature of the two that calibrate is a component of the exposure effect that disappears at once on stopping (promoter-dependent clones, or the conversion rate) together with a wide, nearly exponential lag (kappa 1.2 in both). The two that cannot calibrate either tie a single lethality exponent to both smoking and aspirin (lethal) or reduce to a growth drop plus lag (regrate). Of the four, depfrac is the one closest to passing: it misses one held-out target on the age-under-50 half-life and sits inside the aspirin year-5 interval, though near its edge and far from the 0.63 point value. The curves published so far therefore support "a fast-vanishing part plus a wide lag" over "growth-only with a fixed lag", but do not select among the mechanisms, and do not show that any of them is the true description.

Limits.
- Held-out targets are few (three), and two of them are half-lives with a tolerance (+-30 %) chosen by the workflow, not published. The year-5 aspirin OR is wide and its upper edge decides several verdicts (0.833, 0.8453 and 0.800 against 0.82).
- The aspirin death OR (calibration) and the year-5 OR (held-out) come from the same trials, so they are not independent. E17 section 7 (C2 against C3) is already seen, so the convert test is not clean.
- In three of four mechanisms, kappa sits on or near its lower bound of 1, and lowering the bound changes results (regrate year-5 OR moves from outside to inside at kappa 0.2). Kappa is weakly identified in all four. The lag shape is doing much of the work and is a modelling choice, not a measurement.
- The aspirin leg is structurally weak in at least two mechanisms: in regrate it reduces to the lag-only model, and in depfrac the aspirin effect is almost entirely the instant removal, with f bounded by the constraint c at or above 0. In lethal, a separate aspirin lethality exponent would reach the aspirin year-5 interval but is a third number.
- Fits use stop age 50 only; the age-dependence of the half-lives (published ratio 1.86) is fitted by none of them (model ratios: lethal 1.15, regrate 1.58, depfrac 3.2, convert about 1.5).
- Verdicts are conditional on the model class, the loss weighting and the bounds. Hypothesis generation only; nothing here is a clinical claim or treatment advice.
