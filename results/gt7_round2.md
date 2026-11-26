# G-T7 round 2: three mechanisms against the published curves

Drafted 2026-11-26 by a language model, not reviewed by a human. Hypothesis generation only. No clinical claim, no treatment advice. All numbers are deterministic model calculations; no NHANES outcome data was read.

## Targets and intervals used

- Calibration intervals (published): rem1 64.1-98.2, rem5 45.7-67.3, rem10 28.3-47.9, rem15 20.2-34.3 (percent of the smoking excess remaining after stopping at age 50); aspirin incidence OR 0.66-0.88 (point 0.76); aspirin cancer-death OR overall 0.76-0.96 (point 0.85).
- Held-out targets: half-life of the excess for stop age under 50 (point 6.98 y, interval 4.886-9.074); half-life for stop age over 70 (point 12.99 y, interval 9.093-16.887); aspirin cancer-death OR from year 5 (point 0.63, interval 0.49-0.82).
- The two half-life intervals are +-30 % of a point value. This is a tolerance declared by the workflow, not a published interval, and it is not part of the fixed pass rule.
- Reference (round 1 and C2): growth-only action with a fixed lag gives about 80 % of the excess left at 10 years and an aspirin death OR of 0.925 from year 5.

## Summary table

| Mechanism | Calibration (6 targets) | Held-out (3 targets) | Extra numbers | Mechanical verdict |
|---|---|---|---|---|
| lethclass | 6 of 6 inside | 1 of 3 inside (year-5 OR only) | 2 (effectively 1) | REFUTED AS A DESCRIPTION |
| recolonise | 6 of 6 inside | 1 of 3 inside (year-5 OR only) | 2 (effectively 1) | REFUTED AS A DESCRIPTION |
| memory | 6 of 6 inside | 1 of 3 inside (half-life u50 only) | 2 | REFUTED AS A DESCRIPTION |

## 1. lethclass

**Reading.** Initiated clones fall into two classes: promoter-dependent clones (fraction f) that give aggressive malignancies, and autonomous clones whose malignancies are less often lethal (relative case-fatality eps). Withdrawing the promoter (stop smoking, start aspirin) removes the dependent class, so deaths fall by more than incidence does. Round 1 tied aspirin to the smoking lever or removed the same fraction from incidence and death, so this split had not been tried.

**Extra numbers.** f and eps (2). Fitted: f 0.2299, eps 1.0000 (on its upper bound; w = f/(f+eps(1-f)) = 0.2299). Aspirin c = 0.0297 (multiplier on g 0.9708). Loss 0.917.

**Calibration.** rem1 85.2, rem5 53.2, rem10 37.0, rem15 28.2; aspirin incidence OR 0.76; aspirin death OR overall 0.849. All inside.

**Held-out.** Half-life u50 3.30 y (interval 4.886-9.074): outside. Half-life o70 8.23 y (interval 9.093-16.887): outside. Aspirin death OR from year 5 0.802 (interval 0.49-0.82): inside, at the upper edge; the point value is 0.63.

**Verdict (mechanical).** REFUTED AS A DESCRIPTION: it calibrates and fails held-out targets.

**Critic's problems.**
- Reproduced byte for byte (log and selftest). Verdict robust: along the whole calibrated ridge the stop-40 half-life is 3.1-4.2 y and the stop-70 half-life 7.8-9.9 y.
- No hold-out leak in the fit. Soft contamination: the mechanism and the exponential lag (shape 1) were designed after round 1 showed depfrac failing a held-out half-life.
- The fit sits on eps = 1, where lethclass is identical to the depfrac-lite rival (loss difference 0.000, same held-out values). The 4 smoking shares depend on (f, eps) only through w (checked to 1e-14), so the "two extra numbers" are really one. The profile is flat along an f-eps ridge (20 of 20 and 18 of 20 points within 3.84); w is identified at 0.197-0.262.
- The aspirin incidence OR 0.76 is almost wholly instant removal of the dependent class (c 0.0297); the g lever is nearly unused.
- Structural artifact: at withdrawal all dependent clones in a former smoker are removed but never smokers keep theirs, so the former smokers' death rate falls below never smokers. The negative-share flag is True (stop 60: -11.9 %, stop 70: -32.9 %). The verdict is therefore for instant complete removal of dependent clones, not for the promoter-dependence idea in general. A variant removing only exposure-attributable dependent clones was not tried. The guard-constrained fit (f 0.2285, loss 0.924) had its held-out values not computed.
- Selftest gaps: planted swaps of the dependent and autonomous weights in asp_death at f > 0 were not caught; halflife() has no selftest; the fit has no recovery test. The critic checked the shipped code by reading and with an independent finer half-life crossing, so no reported number is wrong.
- The year-5 "inside" is weak: overall 0.849 to year-5 0.802 shows almost none of the published 0.85 to 0.63 time pattern. The calibration OR and the year-5 OR come from the same trials.
- The C2 numbers are not refitted under the exponential lag (never-smoker rate 1.087 times the fixed-lag rate at age 30, 1.005 at 90). The aspirin window sensitivity was not run (base window 8 only).

**Files.** sim/gt7_lethclass.py, results/gt7_lethclass_log.txt, results/gt7_lethclass_selftest.txt.

## 2. recolonise

**Reading.** After the exposure stops, healthy epithelium gradually replaces exposure-expanded clones: a fraction psi of the clones present is lost at rate lambda (graded, not instant as in depfrac, not a growth drop as in regrate). Aspirin is read the same way from randomisation, so the effect on cancer death deepens with time on treatment. That healthy epithelium replaces damaged clones after quitting is a reading to be sourced; no reference was retrieved and none is claimed.

**Extra numbers.** psi and lambda (2). Fitted: psi 0.2347, lambda 2.0000 per year (on the upper bound), aspirin multiplier on g 0.9837 (c 0.0164). Loss 1.559 (smoking 1.521, aspirin death 0.038).

**Calibration.** rem1 90.9, rem5 54.4, rem10 36.6, rem15 27.6; aspirin incidence OR 0.76; aspirin death OR overall 0.86. All inside; guard held.

**Held-out.** Half-life u50 3.68 y (interval 4.886-9.074): outside. Half-life o70 8.25 y (interval 9.093-16.887): outside. Aspirin death OR from year 5 0.808 (interval 0.49-0.82): inside, at the upper edge.

**Verdict (mechanical).** REFUTED AS A DESCRIPTION. Also not a survivor on other grounds: lambda is on its bound, and the one-number rival "instant" (psi 0.2299, loss 0.917) fits better than recolonise (1.559).

**Critic's problems.**
- Reproduced byte for byte. No held-out leak: loss and fit use only the calibration targets.
- Design caution: the mechanism was built after the round-1 report showed instant removal failing the u50 half-life, so graded removal looks like a response to a held-out failure.
- Degenerate fit: with the bound extended in scratch, the loss is 1.559 at lambda 2, 1.094 at 5, 0.942 at 20 and 0.917 at infinity. Lambda is not identified; the mechanism reduces to depfrac-lite. The profile flag "flat: False" is an artifact for lambda (one-sided, lower edge about 0.37, no upper edge). psi is sharply identified (about 0.24).
- The o70 half-life never reaches the lower edge at any stop age tried (8.25 at 70, 7.98 at 75, 7.46 at 80) and moves the wrong way with age. The u50 miss depends on stop age 40 as the representative (outside at 40 and 45, inside at 50 with 5.86).
- Aspirin year-5 "inside" is weak (0.808 against point 0.63, about 2.1 sd). The aspirin effect is almost entirely clearance at randomisation (c 0.0164), so the death-OR constraint adds almost no information, and reusing "after exposure stops" clearance for "treatment starts" is a stretch.
- Structural wart: clone-level clearance also removes baseline clones, so large psi pushes former smokers below never smokers; psi above about 0.8 is infeasible by construction, not by data.
- Selftest gaps: the loss scale and the c >= 0 branch were not caught by planted faults; check (h) is arithmetic on output, not a code perturbation. A free lag-mean, lag-only rival is not in the log; the critic fitted it in scratch (smoking-only loss 115 to 216), so the conclusion holds.
- C2 numbers are not refitted under the exponential lag.

**Files.** sim/gt7_recolonise.py, results/gt7_recolonise_log.txt, results/gt7_recolonise_selftest.txt.

## 3. memory

**Reading.** The exposure leaves a conversion-competence state in cells (an epigenetic priming) that raises the malignant-conversion rate of clone cells and relaxes back with rate xi after the exposure ends; the remainder of the exposure effect stays on growth and persists. Aspirin is the same state relaxing in the opposite direction from randomisation, so its effect appears with a delay. It was aimed at the round-1 failure of convert (half-lives 4.09 and 6.24 y).

**Extra numbers.** u and xi (2). Fitted: u 0.4971, xi 0.6319 per year (relaxation half-time 1.10 y), b_s 0.3884 (rho x1.475 while smoking, g x1.116), aspirin g x0.645 and rho x exp(-0.1179 M(t)). Loss 3.398. Step h = 0.25 y.

**Calibration.** rem1 94.4, rem5 55.6, rem10 34.7, rem15 28.1; aspirin incidence OR 0.76; aspirin death OR overall 0.8941. All inside.

**Held-out.** Half-life u50 5.10 y (interval 4.886-9.074): inside. Half-life o70 6.69 y (interval 9.093-16.887): outside. Aspirin death OR from year 5 0.8342 (interval 0.49-0.82): outside, marginally. Ratio 70/40 is 1.31 against 1.86 published.

**Verdict (mechanical).** REFUTED AS A DESCRIPTION (2 of 3 held-out fail).

**Critic's problems.**
- Reproduced byte for byte. No held-out leak in the fit; b_s and b_a are solved constraints. The failure is not an optimiser artifact: at fixed xi (0.3, 0.63, 2, infinity) a refit of u gives year-5 OR 0.828-0.838 and a stop-70 half-life 6.3-7.4 y; only xi below about 0.1 lengthens it, and those miss calibration (loss above 56).
- Design exposure: the class and the xi box [0.03, 2] were chosen knowing the earlier held-out results of convert.
- "Identifiable yes" is overstated: the profile passes the flatness test only because the box edge xi = 0.03 has loss 188. xi is bounded below (0.245) and open above (up to the box edge 2.0); R1 (instant step, u only) is within 0.50 of the loss (3.900 against 3.398, bar 3.84), so memory adds nothing over R1. R2 (conversion only, u = 1) fails calibration (loss 15.944).
- Selftest gap: halflife() and guard_min() are not exercised (a planted threshold change still passed). The critic checked the half-lives independently (crossings at 5.0-5.25 and 6.5-6.75 y), so the numbers are right. The ODE checks restate the same M(t) formula.
- The C2 numbers are not refitted under the exponential lag (current-smoker RR at 60 is 2.015 against 1.9753); the "C2 growth-only 0.925" printed beside the year-5 OR is the fixed-lag value, while the exponential-lag growth-only value is 0.845.
- Calibration and held-out aspirin targets share a source (the same trials), and the half-life tolerance is the workflow's. The verdict does not depend on it, since the year-5 OR is outside its published interval alone.
- Deviation disclosed by the builder: the half-life band check was first run on a log-ratio band, corrected to the declared arithmetic band and rerun; only the stop-40 half-life verdict changed. The stray empty file results/gt7_memory_err.txt was created by the first run, outside the permitted names, and could not be removed; the main session should delete it.
- The fit uses a coarse 21 x 13 grid plus Nelder-Mead.

**Files.** sim/gt7_memory.py, results/gt7_memory_log.txt, results/gt7_memory_selftest.txt (stray: results/gt7_memory_err.txt).

## Reading of the round

All three mechanisms reach the six calibration targets and all three are refuted by the held-out targets under the mechanical rule. None is a survivor. What the round says, with limits:

- Instant or fast removal of a fraction of clones (lethclass, recolonise) collapses to one number, the fraction removed (about 0.23), with the second number pinned to a bound. Both give half-lives of about 3.3-3.7 y at stop 40 and 8.2 y at stop 70, too short against 6.98 and 12.99, and an aspirin year-5 OR of about 0.80-0.81, far from 0.63. The published curves therefore do not support a fast removal of one pool of clones as the whole story.
- Memory (a relaxing conversion state with a persistent growth part) gives the best early half-life (5.10 inside) but the worst old-age one (6.69), because the calibrated persistent share is too small. Its ratio 70/40 of 1.31 is too flat against 1.86. The data seem to want a longer tail that grows with age at stopping, which none of the three produces.
- The aspirin year-5 OR is the same problem in all three (0.80-0.83 against 0.63). No mechanism here reproduces the published deepening from 0.85 overall to 0.63 from year 5; the incidence-to-death gap is reached mostly through the removal term, and the death calibration adds little information.
- A shared structural artifact: removal acting on all clones present also removes baseline clones, so former smokers can fall below never smokers (negative shares). A variant removing only exposure-attributable clones is untried and is a candidate for a later round.

Limits. Held-out targets are few (three), and two of them rest on a +-30 % tolerance the workflow declared, not on published intervals. The aspirin calibration and held-out targets come from the same trials, and the E17 S7 data are already seen, so this is not a clean out-of-sample test. The mechanisms were designed after earlier held-out failures were known. The C2 baseline was not refitted under the exponential lag. A refuted description here says only that these model forms with these fixed assumptions (exponential lag mean 5 y, single clone pool) do not fit; it is not evidence for or against any biological mechanism and carries no clinical claim.
