# G-T7 synthesis: ten extensions of cell model C2 against published cessation and aspirin curves

Drafted 2026-11-27 by a language model, not reviewed by a human. Hypothesis generation only. No clinical claim, no treatment advice. All numbers are deterministic model calculations; no outcome data were read.

## 1. Question
Cell model C2 (E17/E21: initiation r, clone growth g about 0.088, conversion rho, fixed 5-year lag; smoking multiplies g by 1.245) with the exposure acting on growth only fails two published curves (claims C-069, C-070): the smoking excess left 10 years after stopping (model about 80 %, published 36.9 %) and the aspirin cancer-death OR from year 5 (model 0.925, published 0.63). G-T7 asks for the smallest extension (at most 2 extra numbers) that reproduces the calibration targets and then the held-out ones.

## 2. Targets (fixed before any fit, `program/TREATMENT-GOAL.md` section 9)
| Role | Target | Value / interval | Source |
|---|---|---|---|
| Calibration | share of smoking excess left at 1, 5, 10, 15 y after stopping | 81.4, 57.2, 36.9, 26.7 % | PMID 32603182 |
| Calibration | aspirin incidence OR from year 3 / cancer-death OR overall | 0.76 / 0.85 | PMID 22440946 |
| Held out | half-life of the excess, stop under 50 / at 70 and over | 6.98 y / 12.99 y (+-30 % tolerance declared by the workflow) | PMID 23764305 |
| Held out | aspirin cancer-death OR from year 5 | 0.63 (0.49-0.82) | PMID 22440946 |
Pass rule: all calibration and held-out targets inside intervals, at most 2 extra numbers, identifiable, not matched by a one-number rival, critic finds no break.

## 3. Results by mechanism
| Round | Key | Idea | Calibration | Held-out | Verdict |
|---|---|---|---|---|---|
| 1 | lethal | lethality of arriving malignancies + lag spread | 4/6 | 1/3 | unreachable |
| 1 | regrate | clone regression | 2/6 | 1/3 | unreachable |
| 1 | depfrac | promotion-dependent fraction | 6/6 | 2/3 (u50 out) | refuted as description |
| 1 | convert | exposure acts on conversion | 6/6 | 0/3 | refuted as description |
| 2 | lethclass | two clone classes, different case-fatality | 6/6 | 1/3 | refuted as description |
| 2 | recolonise | graded replacement of clones | 6/6 | 1/3 | refuted as description |
| 2 | memory | conversion-competence memory | 6/6 | 1/3 | refuted as description |
| 3 | freeze | growth frozen after stopping | 6/6 | 2/3 (o70 not reached) | refuted as description |
| 3 | durscale | duration-scaled decay | 6/6 | 2/3 (u50 4.52 y) | refuted as description |
| 3 | logage | decay rate falls with attained age | 6/6 | 3/3 | not a survivor (descriptive, contaminated, flat profile, rival) |

## 4. Interpretation
- Removing or reprogramming one pool of clones after exposure ends collapses to about 23 % removed and gives half-lives too short (3.3-3.7 y at 40, 8.2 y at 70).
- The published half-lives grow with age at stopping (ratio 1.86). `logage` gets 5.55 and 9.72 y (ratio 1.75) and an aspirin year-5 OR of 0.666, but its smoking leg is a one-parameter curve (share equals weight w to 1e-14), the family was chosen after earlier half-lives were seen, theta is unidentified, a constant-rate rival fits calibration equally, and the aspirin held-out equals theta x 0.9253 so it depends on the window (6 y gives 0.25).
- Reading: the curves point to a decay that slows with attained age and to an aspirin effect that deepens with time. This says what a model needs, not which biology is true, and nothing here is a clinical statement.

**Caveat added 2026-11-27 (`docs/LECTURE-CIBLES.md`):** the abstract of PMID 23764305 gives the half-lives "by age" without saying which age; reading it as age at stopping is an unverified assumption, so the half-life targets and the logage signature are less certain than the table suggests.

## 5. For future work
1. (Done 2026-11-27: preflight on pooled NHANES 1999-2014 gives power 0.70, NOT REGISTRABLE there, claim C-073, `results/logage_preflight_log.txt`.) Pre-register a `logage`-type form on other data not yet seen: state window (8 y), onset (5 y), tolerance and the rival before the run; run rule P0 first (`.claude/skills/p0-preflight`).
2. Untried: remove only exposure-attributable clones; make half-life tolerance a published interval (retrieve full text of PMID 23764305).
3. Unblock G-T4/G-T5: later ATBC/CARET follow-ups and exposure variables.
4. Adaptation: `.claude/workflows/gt7-mechanism-loop.js` takes `{rounds, startRound, date, prior}`; targets are the `CAL` and `HOLD` constants at its top; swap them to apply the loop to another exposure.

## 6. Reproduce (seconds each, no data)
`python3 -P sim/gt7_<key>.py --selftest` then `python3 -P sim/gt7_<key>.py` for key in lethal regrate depfrac convert lethclass recolonise memory logage freeze durscale. Logs `results/gt7_<key>_log.txt`, self-tests `results/gt7_<key>_selftest.txt`, round reports `results/gt7_round1.md` to `gt7_round3.md`. Prerequisites: `sim/cell_level_model.py`, `sim/gt2_relax.py`, `sim/e47_threshold_preflight.py`. Ledger: C-069 to C-072 (`python3 sim/check_ledger.py`). Amendments: `protocol/AMENDMENTS.md` (G-T7 and round 3).

## 7. References
PMID 32603182 (smoking cessation, share of excess by years since stopping); PMID 23764305 (half-life of the excess by age at stopping); PMID 22440946 (aspirin trials, incidence and death OR). Abstract-level reading only for all three.

## Addendum (2026-11-27): open target by age at stopping

The three target articles are still unread in full. An open source with a defined age at stopping (Pirie et al. 2013, PMID 23107252, doi 10.1016/S0140-6736(12)61720-6) was read and checked without any fit (claim C-074, `results/pirie_agestop_log.txt`): C2 gives shares 3 to 5 times too high; logage and the constant-rate relaxation are both close and are not separated; the result moves with the attained age assumed. The logage "signature" is not supported by this source. Exploratory.

## Addendum (2026-11-27): survival module for aspirin (S3 round 1, C-078)

With the fixed 5-year lag replaced by an exponential time to death among fatal cases (mean m up to 3 years), one multiplier on g calibrated on incidence gives death ORs inside both published intervals (0.79 from year 5 and 0.87 overall at m 2). The G-T3 failure (C-070) was the lag. Adding the metastasis HR overshoots. This is a consistency read on seen numbers; m must still come from an external survival source.

## Addendum (2026-11-27): external time to death and a held-out aspirin trial (C-079, C-080)

With SEER's time to death (mean 3.6 years), the year-5 death OR lands at the edge of the published interval (0.79-0.83 against 0.49-0.82): fragile. On a trial chosen blind outside Rothwell's sets (JPPP, Japan, aged 60-85), the model predicted fewer new cancers with aspirin (0.88) while the trial reports more (HR 1.24, 1.06-1.46): the model fails. A growth-slowing effect cannot produce an excess, as with ASPREE.

## Addendum (2026-11-27): two more blind aspirin trials (C-081)

ASCEND (1.01) and WHS (1.00) show no fall in new cancers over 7-10 years, where the model calibrated on Rothwell predicted 0.83 and 0.76. With JPPP (1.24), three of three blind trials contradict the calibration. A "detection" rescue needs an implausible 97 % of cancers found 2 years early and still fails WHS. The problem is the calibration target as a general property of aspirin, before any mechanism.

## Addendum (2026-11-27): late aspirin effect (C-082)

C2 cannot produce a late-only effect: whatever cell property aspirin acts on, a late effect comes with an early one. WHS's post-trial period (0.93, 0.85-1.02) agrees with the model's 1.00 but also with no effect. The aspirin track now needs site-specific (colorectal) modelling or data with more events; adding parameters to C2 is not supported by these reads.
