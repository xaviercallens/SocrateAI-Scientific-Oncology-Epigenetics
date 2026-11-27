# Targets, rule V2 (treatment track, after the reading of 2026-11-27)

Drafted 2026-11-27 by a language model, not reviewed by a human. Owner's go-ahead to prepare it: 2026-11-27 ("Oui continue").
Rule V1 (`program/TREATMENT-GOAL.md` section 9) stays fixed and still governs claims C-071 to C-073. V2 governs only work started after this file is committed.
Numbers in code: `sim/targets.py` (one source; self-test checks V1 against the workflow). No clinical claim.

## 1. Why a new rule

- The two V1 held-out half-lives (6.98 and 12.99 years "by age", PMID 23764305) have an undefined age, and their interval was our own +-30 %.
- Every published number the project can read openly has now been compared with a model output (V1 targets, the 20-year share, Pirie 2013 in C-074).
  None of them can be a held-out test any more. V2 therefore puts all of them in calibration or consistency, and fills held-out slots only by a blind procedure (section 3).
- Aspirin: the death ORs come from 34 trials (all doses), the incidence OR from six primary-prevention low-dose trials. V2 treats them as two trial populations.

## 2. Targets

| Group | Key | Value (interval) | Source | Interval |
|---|---|---|---|---|
| calibration | rem1, rem5, rem10, rem15, rem20 | 81.4, 57.2, 36.9, 26.7, 19.7 % | Reitsma 2020, abstract | published |
| calibration | halflife_all | 9.93 y (9.31-10.60) | Fry 2013, abstract (analysis S1) | published |
| calibration | pirie_stop29, 39, 49 | 3.65, 10.17, 21.35 % of the continuing excess | Pirie 2013, full text | declared (widest combination) |
| calibration | asp_inc3 | OR 0.76 (0.66-0.88) | Rothwell 2012, six primary-prevention trials | published |
| calibration | asp_death_all | OR 0.85 (0.76-0.96) | Rothwell 2012, 34 trials | published |
| consistency | asp_death_y5 | OR 0.63 (0.49-0.82) | same 34 trials | published; not a test |
| consistency | pirie_stop22 | 2.43 % | Pirie 2013; 24 deaths, unreliable per the authors | declared |
| held out | (empty) | | filled by section 3 | |

Definitions fixed now:
- Smoking shares: start at 20; Reitsma shares at stop age 50 (as V1); Pirie shares at the group's mean stop age and mean start age (17-19), attained age 63, with 58 and 68 reported as sensitivity.
- halflife_all: time to 50 % of the excess at stop age 50 (the Reitsma stop age), with 40 and 60 reported. The abstract does not give the stop-age mix, so this is a declared reading.
- Aspirin: two model trial populations, each with its own declared ages and window (incidence: ages 50-70, window 3 to 8 years; death: ages 50-70, window 0 to 8 years, from-year-5 split). The ages are declared, not read (texts unread).

**Tension inside the targets, known before any fit (published numbers only, no model):** the Reitsma shares cross 50 % between 5 and 10 years
(log-linear interpolation: about 6.5 years), while Fry's overall half-life is 9.93 (9.31-10.60). The two sources disagree unless their stop-age mixes differ.
A form that cannot meet both is reported as UNREACHABLE on V2, and that verdict says something about the targets, not only the form.
Also known before this rule: a constant-rate relaxation fitted to V1 (0.0959 per year) has a half-life of 7.2 years, and logage at stop 50 about 6.9 years; both are below 9.31.

## 3. Held-out slots: blind selection

1. An agent that reports no result numbers selects open full-text sources by design (lung cancer, former smokers by age at stopping or years since stopping, never-smoker and continuing-smoker groups in the same table; NHANES and every source above excluded).
2. The main session writes, in a commit, the source (PMID, table, rows), the share definition, the attained age and the interval rule, before anyone reports the numbers.
3. A second agent extracts the numbers into `results/targets_v2_holdout.json` and nothing else. Only then are frozen forms read on them, once.
4. A source that turns out not to fit the definition after extraction is dropped and recorded, not redefined.

## 4. Pass rule (V2)

Same as V1, plus the method changes of `docs/AMELIORATIONS-VUE-GLOBALE.md` section 3:
- **Family frozen first:** the list of candidate forms for a round is written to `results/gt7_round<n>_plan.md` before any build; a form not on that list is not judged.
- **Rival required:** a result without the rival's fit (loss and calibration values) is UNINFORMATIVE; the rival is a 1-number constant-rate relaxation unless the plan names a simpler one.
- **Sensitivity:** each held-out read is also printed at the declared sensitivity values; a verdict that changes across them is FRAGILE.
- A survivor needs at least two held-out targets from a source not used in calibration.

## 5. Held-out sources, frozen before their numbers are read (step 2 of section 3)

Selected blind on 2026-11-27 by an agent that reported design facts only (ranking and table locations; it saw some abstracts and states that none of their numbers were passed on).
The main session has read no result of the two sources below. Excluded on purpose: Wakai 2007 (pooled analysis that includes the JACC cohort below; its full text could not be fetched) and the unverified fallbacks.

**H1. Wakai et al. 2001, JACC study** (PMID 11509112, PMC5926829, doi 10.1111/j.1349-7006.2001.tb01167.x). Japanese men aged 40-79 who started smoking at 18-22; lung cancer mortality; mean follow-up 8 years.
- Rows: Table III, ex-smokers by age at cessation (overlapping ranges) x attained-age band: observed rate A and rate expected had they continued B. Non-smoker rate N: Table II at the same attained-age band.
- Share = (A - N)/(B - N). Model: start 20; stop age = midpoint of the cessation range; attained age = midpoint of the band; share computed as in `sim/pirie_agestop_check.py`.
- Interval: exact Poisson 95 % interval on the number of deaths behind A, carried through the share with N and B fixed; if that number is not reported for a row, or is below 5, the row is dropped (recorded, not redefined). Rows whose ranges overlap are all read but counted once each.
- Primary read: number of rows inside the interval for C2, logage (beta 5.3334) and the constant-rate relaxation (0.0959 per year), all frozen. Secondary read, the logage signature: among rows with about the same time since stopping (attained-age midpoint minus stop midpoint within 2.5 years of each other), does the published share rise with the age at stopping? logage predicts a rise, the constant rate none.

**H2. Park et al. 2024, Korea NHIS** (PMID 38319658, PMC10848071, doi 10.1001/jamanetworkopen.2023.54958). Men; lung cancer incidence; quitting during follow-up.
- Rows: Table 3, lung block: hazard ratios against continuous smokers for quit < 10 y, 10 to < 15 y, >= 15 y, and for never smokers.
- Share = (HR_k - HR_never)/(1 - HR_never); interval from the HR_k interval with HR_never fixed (declared). Model: start 20, stop age 50 (40 and 60 as sensitivity), years since quitting 5, 12.5 and 15.5 (follow-up ends at about 16 years).
- Differences not corrected: incidence against a model of death (relaxation forms do not depend on the lag; C2 keeps its 5-year lag), adjustment for pack-years, quitters during follow-up.

**Verdict rule.** For each form and source: inside / total eligible rows. A form "passes H1" if at least 70 % of eligible rows are inside at the central ages and the count does not fall below 50 % at the sensitivity values; same for H2. logage is preferred over the constant rate only if it passes where the constant rate fails, or if the secondary read shows the rise it predicts and the constant rate does not fit those rows. Otherwise: not separated. No clinical claim.

## 6. Status after the read (2026-11-27, iteration 91)

H2 (Park 2024) read once: no frozen form passes (claim C-075). H1 (Wakai 2001) dropped under section 3.4 (bands do not match). Both sources are now SEEN:
they move to calibration or consistency for any later round, and new held-out slots need a new blind selection. Next blind candidates named by the selection agent: Ordóñez-Mena 2016 (CHANCES, PMID 27044418) and the unverified fallbacks.

## 7. Held-out source for V2 round 1, frozen before its numbers are read

**H3. Ordóñez-Mena et al. 2016, CHANCES consortium** (PMID 27044418, PMC4820956, doi 10.1186/s12916-016-0607-5). 19 cohorts in Europe and the USA, both sexes, older adults; lung cancer incidence and mortality separately. Chosen blind (section 5); no result of it has been read by the main session.
- Rows: Table 2, lung cancer, incidence and mortality: hazard ratio of current against never smokers (HR_c), and hazard ratios against current smokers for years since cessation <= 9, 10-19, >= 20 (HR_k).
- Share = (HR_k x HR_c - 1)/(HR_c - 1). Interval: from the HR_k interval with HR_c fixed (declared). Model t: 5, 15 and 25 years (25 declared for ">= 20"); 3 and 7 for the first bin, 22 and 30 for the last as sensitivity.
- Disclosed: the years-since rows exclude some cohorts that the never/current rows include (stated by the selection agent); the HRs are pooled random-effects estimates; this is not corrected.
- Verdict: a form passes H3 if at least 4 of the 6 rows (2 outcomes x 3 bins) are inside at the central t and at least 3 of 6 at each sensitivity choice. A 2-number form is preferred over the constant-rate rival only if it passes H3 where the rival fails. No clinical claim.

## 8. Status after V2 round 1 (iteration 92)

H3 (CHANCES) is now SEEN. Results: lag-then-decay and constant rate pass H3, weibull fails, no two-number form preferred (claim C-076). Any later round needs a new blind source.

## 9. Status after S3 (iterations 95-100)

SEER Table 2.9 (time to death, input not target) and JPPP (PMID 30046729, held-out) are now SEEN. Results: C-079 (consistency, fragile at the edge), C-080 (F1 fails JPPP on new cancers: HR 1.24 published, 0.88 predicted). Any later aspirin round needs a new blind source.

## 10. Status after S3 round 2 (iterations 101-102)

ASCEND and WHS (trial period, new cancers) are now SEEN. F1 fails JPPP, ASCEND and WHS; the detection form D does not survive (C-081). The calibration target asp_inc3 (Rothwell, OR 0.76) disagrees with all three blind trials: a later rule should treat it as source-specific, not as a property of aspirin. Any later aspirin round needs a new blind source.

## 11. Status after S3 round 3 (iterations 103-104)

WHS post-trial (total cancer) is now SEEN; ASPREE extended follow-up was dropped (text not openable) and stays unread. C-082: C2 cannot give a late-only aspirin effect; WHS cannot separate the tied form from no effect.
