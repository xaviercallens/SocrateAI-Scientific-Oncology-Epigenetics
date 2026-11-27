# G-T7 round 3: three mechanisms against the published smoking-cessation and aspirin curves

Drafted 2026-11-27 by a language model, not reviewed by a human. Hypothesis generation only. No clinical claim and no treatment advice. All numbers are deterministic model calculations; no NHANES outcome data were read.

Gap being closed (claims C-069, C-070): growth-only action with a fixed lag leaves about 80 % of the smoking excess at 10 years after stopping (published 36.9 %) and predicts an aspirin cancer-death OR of 0.925 from year 5 (published 0.63).

Intervals used.
- Calibration: rem1 [64.1, 98.2]; rem5 [45.7, 67.3]; rem10 [28.3, 47.9]; rem15 [20.2, 34.3]; asp_inc3 [0.66, 0.88]; asp_death_all [0.76, 0.96].
- Held-out: halflife_u50 [4.886, 9.074]; halflife_o70 [9.093, 16.887]; asp_death_y5 [0.49, 0.82]. The half-life intervals are +-30 % of a point value (6.98 and 12.99); this tolerance is declared by the workflow, not published.

## Summary table

| Mechanism | Extra numbers | Calibration (6 targets) | Held-out (3 targets) | Mechanical verdict |
|---|---|---|---|---|
| logage | 2 | 6 of 6 inside | 3 of 3 inside | NOT A SURVIVOR (flat profile on theta, rival fits equally, critic) |
| freeze | 2 | 6 of 6 inside | 2 of 3 inside (o70 outside) | REFUTED AS A DESCRIPTION |
| durscale | 2 | 6 of 6 inside | 2 of 3 inside (u50 outside) | REFUTED AS A DESCRIPTION |

Values by target (model value; published point where known).

| Target | logage | freeze | durscale |
|---|---|---|---|
| rem1 (%) | 90.0 | 89.9 | 89.4 |
| rem5 (%) | 60.2 | 59.9 | 59.2 |
| rem10 (%) | 37.8 | 37.7 | 37.6 |
| rem15 (%) | 24.7 | 25.0 | 25.2 |
| asp_inc3 OR | 0.76 | 0.76 | 0.76 |
| asp_death_all OR | 0.85 | 0.85 | 0.85 |
| half-life stop 40 (y) | 5.55 | 5.44 | 4.52 (outside) |
| half-life stop 70 (y) | 9.72 | not reached in 60 y (outside) | 11.30 |
| asp_death_y5 OR (published 0.63) | 0.666 | 0.6656 | 0.8138 |

## logage

Reading. The exposure-attributable excess hazard relaxes with a clearance rate that falls in proportion to attained age, so the share left after stopping at age A is (A/T)^beta and the half-life grows in proportion to the age at stopping. The former smoker's hazard is h_never + w (h_current - h_never), so it cannot fall below a never smoker's, and the 5-year lag no longer forces a 100 % share at 1 year. The 1/age law is a stated assumption, not a retrieved result. The aspirin leg is a separate case-fatality module (aspcf).

Extra numbers: 2. beta = 5.3334 (bounds 0.5-15, interior); theta = 0.7194 (with c = 0.8712, multiplier on g 0.4184, window 8). Total loss 1.609 (smoking 1.609, aspirin death 0.000).

Calibration: all six inside. Held-out, read once after the frozen fit: half-life 5.55 y at stop 40 (inside), 9.72 y at stop 70 (inside, about 0.6 y above the lower edge), year-5 death OR 0.666 (inside; published 0.63). Half-life ratio 70/40 is 1.75 against 1.86 published.

Mechanical verdict: UNIDENTIFIABLE (profile flat), so NOT A SURVIVOR. The flatness comes from theta alone (10 of 20 grid points within 3.84; band 0.479-0.960), because the only constraint on theta is the wide death OR interval. beta is sharply identified (band 4.601-6.200). The rival constrelax (w = exp(-d t), d = 0.0959) calibrates equally well (loss 2.676, difference 1.067, below the 3.84 bar), so the rival fits equally on calibration. It fails the held-out step (7.23 y at both stops, o70 outside). The C2-only rival (no smoking numbers) fails all four shares.

Critic's problems (the critic found the mechanism breaks; no held-out leak into parameters; the log reproduces byte for byte):
- Design contamination at family level: the (A/T)^beta form was chosen after a scratch run had shown model-side half-lives. The exponent 1 on age makes half-life proportional to A, which is the qualitative feature of the held-out target (ratio 1.86; model 1.75 is an identity of the family). The half-life pass therefore tests beta only and carries little weight.
- The model share equals w to 1e-14, so the C2 hazards cancel. The smoking leg is a one-parameter descriptive curve fitted to four points, not a clone-level mechanism and not an extension of C2. Self-test (c) is tautological.
- The calibration-equivalent rival constrelax fits equally; only the contaminated half-life slope separates them. The pass rule's own null rival (a lag-only change) was not run.
- The aspirin held-out is not independent: year-5 OR = theta x 0.9253, with theta fixed by the overall 0.85. It depends on the window (W = 6 gives 0.25, outside; W = 10 gives 0.748, inside). Moving the theta onset from 5 y to 0 or 3 y gives 0.814 or 0.762, still inside.
- Self-test gap, confirmed by planted fault: moving the aspirin cut to 0.0 or 3.0 still gives SELFTEST PASS, because nothing checks that theta leaves the [0, 5] segment untouched.
- Half-life stop-age proxies (40 and 70) and the +-30 % tolerance are the workflow's. Stop 35 gives 4.86, just outside the lower edge; o70 sits 0.63 y above its lower bound.

Files: sim/gt7_logage.py, results/gt7_logage_log.txt, results/gt7_logage_selftest.txt. Self-test PASS (10 checks).

## freeze

Reading. Arrested progression of the exposure-attributable excess: after stopping, the absolute excess hazard stays where it was while the unexposed hazard keeps rising with age, so the former smoker's relative excess shrinks only because the reference curves keep climbing. A fraction epsilon of progression resumes. It acts on the whole pipeline, so the 1-year share can drop. It is a late-stage reading in the spirit of multistage reasoning; no reference was retrieved for it. The aspirin leg is the shared aspcf module (defined inside gt7_freeze.py, since no shared file existed when it was built).

Extra numbers: 2. epsilon = 0.3218 (loss 1.427); aspirin c = 0.8712 (multiplier on g 0.4184, exact on incidence OR 0.76), theta = 0.7194 (exact on death OR 0.85) at W = 8.

Calibration: all six inside. Held-out: u50 half-life 5.44 y (inside); o70 half-life not reached within 60 y (outside; "inf" in the log, entered as 999 only to satisfy the schema); year-5 OR 0.6656 (inside).

Mechanical verdict: REFUTED AS A DESCRIPTION. The profile in epsilon is not flat (set within 3.84 spans 0.139-0.476). The pure-freeze rival (epsilon = 0) is rejected (loss 11.833 against 1.427, gain 10.406 over the 3.84 bar; 15-year share 16.7, below 20.2). No epsilon passes both half-lives: the stop-40 lower edge needs epsilon >= 0.173 and the stop-70 upper edge needs epsilon <= 0.172, an empty window on a 0.001 grid.

Critic's problems (breaks: no; no leak; log and self-test reproduce byte for byte):
- The refutation is robust at the fitted epsilon: the stop-70 share bottoms at about 59 % near k = 15 and never crosses 50 %, so "inf" is a plateau followed by a rise, not a meaningful half-life. Part of it is an artefact of C2's current-smoker relative risk falling at old ages (2.23 at 70, 1.41 at 110), which shrinks the denominator. The log guards share >= 0 but not share <= 100, and the 60-year horizon (age 130) is outside any sensible domain.
- Near-miss structure: only epsilon 0.139-0.172 keeps o70 inside, and there the stop-40 half-life is 4.78-4.88, just under the declared lower edge. The two thresholds miss each other by 0.001. The refutation at the best fit is firm; a compatible window is razor-thin and depends on the workflow's tolerance.
- Rival coverage incomplete: only epsilon = 0 was run. In a scratch probe an age-free one-number hyperbolic curve 100/(1+k/tau) fits the four shares with loss 0.71, below the freeze's 1.43. Calibration alone does not separate the freeze from a shape-only rival.
- The aspirin held-out is not a test of the freeze: year-5 OR = theta x 0.9253 by arithmetic, and it depends on the window (0.25 at W = 6, 0.75 at W = 10). The aspirin gap is closed by a free number outside the mechanism.
- Self-test: check (b) is almost vacuous (passes for any difference in (1e-6, 30), observed 28.47). No planted-fault test that the fit touches only calibration shares, or that share <= 100. Other planted faults are caught.

Files: sim/gt7_freeze.py, results/gt7_freeze_log.txt, results/gt7_freeze_selftest.txt. Self-test PASS.

## durscale

Reading. The persistence of the excess scales with how long the exposure lasted, not with attained age: a long exposure builds a larger, slower-turning altered field (field cancerisation), so the excess relaxes as (D/(D+t))^beta with D = years smoked (stop age minus 20). Age and duration are collinear in the model because everyone starts at 20, so the proposal exists to ask which scale the published half-lives support. The aspirin leg is an aspcf module (here applying theta to all deaths from randomisation).

Extra numbers: 2. beta = 3.4020 (interior; within the loss bar [2.940, 3.948]); theta = 0.8795 (exact on death OR 0.85); aspirin c = 0.8712 (multiplier on g 0.4184). Calibration loss 1.184.

Calibration: all six inside. Held-out: u50 half-life 4.52 y (OUTSIDE, miss 0.37 y); o70 11.30 y (inside); year-5 OR 0.8138 (inside at the upper edge 0.82; published 0.63). The half-life ratio 70/40 is fixed at 2.5 by the duration scale against 1.86 published.

Mechanical verdict: REFUTED AS A DESCRIPTION. The profile in beta is not flat. Rivals fitted on calibration only are both within the 3.84 bar: logage-like (w = (A/(A+t))^beta, beta 5.3334, loss 1.609) and constrelax (H = 7.23 y, loss 2.676). The logage-like rival gets both half-lives inside (5.55 and 9.72 y); constrelax does not (o70 outside).

Critic's problems (the critic found the mechanism breaks; no leak; outputs reproduce byte for byte):
- The verdict is knife-edge. It rests on the least-loss beta (3.402). For beta 2.94-3.171 all four shares are inside, both half-lives are inside the declared tolerance (beta 3.0 gives 5.20 and 13.00 y) and the aspirin held-out is inside; beta 2.94 is within 3.84 of the minimum loss. Under an interval reading of the pass rule a calibration-consistent beta passes. The honest label is nearer "not identified against a rival" than a clean refutation, as the builder's own sensitivity line admits.
- A rival passes where durscale fails: the age-scale logage-like curve calibrates within 0.42 loss units and gets both half-lives inside. Durscale's hard-coded 2.5 ratio is its structural defect. The pass rule's lag-only rival was not run.
- The smoking leg is circular as a C2 extension: share equals w exactly, the C2 hazards cancel, and the form replaces C2's former-smoker hazard rather than nesting it (beta to 0 gives h_c, not C2).
- The aspirin held-out pass is not informative: year-5 OR = 0.85 x gt3(from year 5) / gt3(overall) = 0.8138 with theta cancelling; margin 0.006 to the edge; 0.829 at W = 6 (outside), 0.812 at W = 10. The 0.85 to 0.63 time pattern is not reproduced.
- Design-level information: the duration form was chosen after rounds 1-2 showed half-life ordering failures, so the ordering pass is not independent.
- Self-test: the planted-fault test D = A runs a lambda defined inside the test (vacuous); test (a) is near-tautological. The tests that matter caught three planted faults in a scratch copy.
- The shared-aspcf claim is not true across files: logage applies theta only to deaths from malignancies arising after randomisation plus 5 y; durscale applies it to all deaths from randomisation. The definitions are not matched.

Files: sim/gt7_durscale.py, results/gt7_durscale_log.txt, results/gt7_durscale_selftest.txt. Self-test PASS (18 of 18).

## Short reading

What the round says. Three one-to-two-parameter descriptions of the smoking-cessation curve all reach the four published share intervals; none is a survivor. Calibration at one stop age cannot separate an age scale, a duration scale and a constant half-life, since the rivals sit within the 3.84 loss bar of each other. The only separating information is the held-out half-life by stop age. There, a constant half-life (constrelax, 7.23 y at both stops) fails o70, the freeze fails o70 (no 50 % crossing), the duration scale fails u50 by 0.37 y at its best fit, and the age scale (logage) is the only one inside on both. The published half-lives therefore favour a half-life that grows with stop age at about the observed rate (ratio 1.86; logage 1.75, durscale 2.5) and exclude a flat one. Read narrowly: the published curves support "relaxation slower for older stoppers", with age and duration not separable here.

Limits.
- The held-out targets are few (three), two of them half-lives from the same source, and their intervals are the workflow's +-30 % tolerance, not published intervals. The stop ages 40 and 70 are proxies for "under 50" and "70 and over".
- The logage family was chosen with sight of model-side half-lives, so its half-life pass is not independent evidence; the durscale verdict flips for beta 2.94-3.171, so its refutation is fragile. Neither logage nor durscale is a C2 extension: the share equals w, so the C2 hazards cancel.
- The aspirin year-5 OR is theta x a constant fixed by the fixed lag, is window-dependent (W = 6, 8, 10 give 0.25, 0.67, 0.75 for logage/freeze), and is not a test of any smoking mechanism. The aspirin gap C-070 is closed only by a free case-fatality number, and the time pattern 0.85 to 0.63 is not reproduced. The three aspcf definitions are not identical across files.
- The lag-only null rival of the pass rule was not run in any of the three builds. E17 S7 is already seen. Nothing here is a clinical claim or treatment advice.
