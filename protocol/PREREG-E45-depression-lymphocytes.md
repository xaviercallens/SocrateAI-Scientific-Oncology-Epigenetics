# Pre-registration — E45, depressive symptom burden (PHQ-9) against the lymphocyte count, lymphopenia and the neutrophil-to-lymphocyte ratio

**Prepared 2026-11-23, before any lymphocyte count, lymphopenia or neutrophil-to-lymphocyte
value was set against any PHQ-9 score, and before any death was read (none is read in this
test).** Loop iteration 71. Written by a language model; not reviewed by a
human. Script: `sim/depression_lymphocytes.py`; log:
`results/depression_lymphocytes_log.txt`; power preflight:
`power_preflight.txt` and the two scripts `preflight_e45.py`,
`preflight_e45_final.py` (beside this file in the loop folder). Origin:
the stress and depression family of `docs/IMMUNITE-FACTEURS.md` (section 3:
"jamais testé"; section 5: PHQ-9 2005–2014 "à télécharger"); rule P0 of
`protocol/POWER-PREFLIGHT.md`.

**The question.** In NHANES adults 2005–2014, does a higher depressive
symptom burden (PHQ-9 total score; second, a score of 10 or more) go with a
**lower lymphocyte count**, **more lymphopenia** (under 1.1 × 10⁹/L, Warny's
threshold) and a **higher neutrophil-to-lymphocyte ratio** (NLR)? This is
link (b) of `IMMUNITE-FACTEURS.md` for the stress family: the family has a
solid animal mechanism (glucocorticoid and β-adrenergic exhaustion of tumour
T cells, doi 10.1016/j.immuni.2020.08.005 and 10.1158/2326-6066.CIR-20-0445,
both in `LITTERATURE-FACTEURS-IMMUNITE.md`) and no human immune evidence.

This test can show that a higher questionnaire score **goes with** a lower
or higher blood-cell measure in these participants. It cannot show a cause
(the arrow can run either way, and acute illness, sleep, medicines and
inflammation touch both). **A PHQ-9 score is a questionnaire score: nothing
here is about any person, a diagnosis, a screening, a prevention or a
treatment, and no clinical claim is made.**

Tiers: the computation is tier C; the literature is tier L; nothing is
borrowed from the logs of this programme except the harness (E43).

## 0. The second question (cancer death) is not registered

The brief allowed it only if P0 could be satisfied. It cannot, in this
test:
- P0 forbids setting any death against the exposure, "not even as a count by
  group". The mortality file ties the follow-up time of a decedent to the
  death itself, so a design with "real follow-up times" cannot be read
  without touching the outcome. No mortality file is opened, named or read
  by the script (a self-test check looks for it in the source).
- The literature side, read today (below), already says the answer expected
  from the cancer-death line: PSY-CA individual-participant meta-analysis,
  Cancer 2023, PMID 37545248, doi
  [10.1002/cncr.34853](https://doi.org/10.1002/cncr.34853): 18 cohorts, up to
  319,613 people, 25,803 cancers; **no association** with overall, breast,
  prostate, colorectal or alcohol-related cancer; lung and smoking-related
  cancers HR 1.06–1.60, **1.04–1.23 after adjustment** for smoking, alcohol
  and body-mass index. The aggregate figure (adjusted RR 1.13, 1.06–1.19 for cancer
  incidence, depression and anxiety, 51 cohort studies, Wang YH et al., Mol
  Psychiatry 2020;25:1487, PMID 31745237, doi
  [10.1038/s41380-019-0595-x](https://doi.org/10.1038/s41380-019-0595-x);
  re-read in PubMed by the audit, §9) is the one the individual data do not
  support.
- A rough power argument, no data read: the number of events needed for a
  hazard ratio h per SD at 80 % power, one-sided 5 %, is
  (1.645 + 0.842)² / (ln h)² = 6.2 / (ln h)²: about 410 for h = 1.13, about
  2,600 for h = 1.05. A death line at the effect worth knowing in view of
  PSY-CA (about 1.05 or below) is not reachable with a few hundred cancer
  deaths in these waves (the programme's own earlier logs, as quoted in
  `PREREG-E42-lymphopenia-tail.md`, E26/E37: 466 cancer deaths among 19,785
  adults of 2005–2014; this is a count of a period, not by group, and no
  PHQ-9 value was set against it). The formula is the per-SD, unadjusted
  one; adjustment raises the number of events needed. Recommendation: **do not register a PHQ-9 death line**.
- The R chain (model R × effect on a marker) is also not written: no log of
  this programme prints a PHQ-9 association with cancer death, so there is no
  upper limit U to compare with (E43, section 7, point 2).

## 1. What has been seen (this test is not blind)

**Files and people (power preflight, step 1; blind).** The loader of the
script was called with `blind=True`: every marker value (lymphocyte count,
lymphopenia, NLR, white cells) was replaced by a "known" flag at load; only
the marginal summaries of each marker alone were kept. Read:
- 24,875 people aged 20 or more, examined (`RIDSTATR = 2`), never told they
  had a cancer (`MCQ220 = 2`), cycles 2005–2006 to 2013–2014; 22,104 with a
  complete PHQ-9 (nine items 0–3; a refused, unknown or empty item makes the
  score missing); **19,466** with the PHQ-9, age, sex, ethnicity, body-mass
  index, serum cotinine, income-to-poverty ratio (alcohol is filled, see §2);
  by wave 3,595, 4,015, 4,125, 3,666, 4,065. **Blood-count sample: 19,382.**
- 2,199 of the 19,466 have no alcohol answer (kept, with an indicator).
  5,049 are smokers (cotinine ≥ 10 ng/mL).
- PHQ-9 score alone: mean 3.14, SD 4.23, median 2, 90th percentile 9, maximum
  27; **score ≥ 10: 1,672 (8.6 %)**. Share of the score explained by the
  covariates: R² 0.093 (score), 0.056 (≥ 10).
- Marker marginals (each alone, 23,591 people with a count before the other
  filters): log lymphocyte count mean 0.711, SD 0.331; **lymphopenia 2.73 %**
  (528 people in the analysis sample); log NLR mean 0.669, SD 0.464; log
  white cells mean 1.938, SD 0.291.
- **No marker was set against the score or any covariate, not even as a mean
  by group or a correlation. No mortality file was opened.**
- A coding error was found in the preflight, before any marker was read: the
  first run found only 220 PHQ-9 scores because the transport files store a
  zero item as about 5 × 10⁻⁷⁹; the loader now rounds items before testing
  that they lie in 0–3 (self-test: item sum 0, 27, 10, refused 7, unknown 9,
  empty). The first preflight (n = 166) was discarded and rerun.

**Downloads (the only ones).** The five public CDC files `DPQ_D`–`DPQ_H`
(PHQ-9, 2005–2014) from
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<2005|2007|2009|2011|2013>/DataFiles/`,
client "elenchus-lit-screen", into the new folder
`/mnt/data/xdev-cache/elenchus-geo/nhanes_e45/`, with a README (URL, size,
sha256). Sizes 471,760; 529,920; 562,000; 496,480; 523,680 bytes. The script
checks the sha256 of each (safeguard K5). Nothing else was downloaded:
demographics (including the income-to-poverty ratio `INDFMPIR` and ethnicity
`RIDRETH1`), body-mass index, cotinine, blood count, alcohol (`ALQ_D`–`ALQ_H`)
and the cancer-history file were already on disk.

**Literature (tier L), read today through PubMed, with DOI.** Never cited from
memory:
- *Published NHANES findings on depression and these markers* (the "known
  answers" of the question; they are mixed, so they are **not** used as a
  safeguard and give no registered size):
  - Association of NLR with depression among US adults, J Psychosom Res,
    PMID 36137489, doi
    [10.1016/j.jpsychores.2022.111041](https://doi.org/10.1016/j.jpsychores.2022.111041):
    PHQ-9; after full adjustment **not significant**, OR 1.06 (0.98–1.15),
    U-shaped for severity, inflection 1.78; significant only in some subgroups.
  - NLR, PLR and MLR with depression, J Affect Disord, PMID 35932936, doi
    [10.1016/j.jad.2022.08.004](https://doi.org/10.1016/j.jad.2022.08.004):
    34,324 participants, 3,009 with major depression; NLR associated with
    depression, **non-linearly**, after adjustment.
  - Sleep disturbance, NLR, CRP and depressive symptoms, Prog
    Neuropsychopharmacol Biol Psychiatry, PMID 37178815, doi
    [10.1016/j.pnpbp.2023.110786](https://doi.org/10.1016/j.pnpbp.2023.110786):
    32,749 participants; higher NLR in people with depression; non-linear.
  - NLR and depression in diabetes, Biomed Res Int, PMID 33102595, doi
    [10.1155/2020/8297628](https://doi.org/10.1155/2020/8297628): OR 1.57
    (1.13–1.87) in 2,820 people with diabetes (a different population).
  - No NHANES paper on **lymphocyte count or lymphopenia against PHQ-9** was
    found by the three searches of today ("depression neutrophil lymphocyte
    ratio NHANES", "PHQ-9 lymphocyte NHANES", "depressive symptoms white blood
    cell count lymphocytes National Health and Nutrition Examination Survey");
    the lymphocyte-to-HDL ratio paper (PMID 38468463, doi
    10.1002/brb3.3467) is not a lymphocyte count and is not used.
- *Size outside these data.* Zhou Y et al., Harv Rev Psychiatry 2025;33:289,
  PMID 41481888, doi
  [10.1097/HRP.0000000000000444](https://doi.org/10.1097/HRP.0000000000000444):
  37 studies, 88,019 people, NLR higher in depressive disorder, **SMD 0.73
  (0.51–0.94)**; categorical OR 1.57 (1.28–1.93). Earlier meta-analysis,
  Mazza MG et al., Prog Neuropsychopharmacol Biol Psychiatry 2018, PMID
  29535038, doi [10.1016/j.pnpbp.2018.03.012](https://doi.org/10.1016/j.pnpbp.2018.03.012):
  major depressive disorder SMD 0.670 (p = 0.028; 11 studies, I² 89.9 %). These
  are clinical case-control comparisons, heterogeneous (I² about 90 %) and not
  community samples; the community NHANES estimate above (OR 1.06, not
  significant) is far smaller. The meta-analysis of suicidality (Daray et al.,
  Mol Psychiatry 2024, PMID 38802507, doi 10.1038/s41380-024-02587-5) finds
  the NLR rise "primarily driven by neutrophils", with no lymphocyte-count
  difference. **No verified published effect of depression on the lymphocyte
  count in a community sample was found**; so the bar of P0 is the smallest
  effect worth knowing (§4), and the 0.73 SD figure is printed as an upper
  reference only.
- *Smoking raises the white-cell count, lymphocytes included* (KA1, KA2,
  reused from E43; re-read in PubMed today): Tollerud DJ et al., Am Rev Respir
  Dis 1989;139:1446, PMID 2786361, doi
  [10.1164/ajrccm/139.6.1446](https://doi.org/10.1164/ajrccm/139.6.1446): 282
  healthy adults, "nonspecific increase in the leukocyte count involving all
  major cell types (smokers 8.50 ± 0.15 versus nonsmokers 7.33 ± 0.12)";
  Higuchi T et al., Prev Med Rep 2016;4:417, PMID 27583199, doi
  [10.1016/j.pmedr.2016.08.009](https://doi.org/10.1016/j.pmedr.2016.08.009):
  37,972 adults, current smoking "significantly associated with elevated counts
  of neutrophils, lymphocytes, monocytes, eosinophils, and basophils".
- *Smoking goes with depressive symptoms* (KA3, the check of the PHQ-9 data):
  Wang Z-Y et al., BMC Public Health 2026;26, PMID 41680728, doi
  [10.1186/s12889-026-26604-0](https://doi.org/10.1186/s12889-026-26604-0):
  NHANES 2005–2018, 9,571 people aged 45 or more, depression by the PHQ-9 (the
  abstract says "based on DSM-IV criteria" and does not state a cut-off; the
  text above and §3 take it as the ≥ 10 of the present test; the known answer
  does not depend on it); serum cotinine > 3.08 ng/mL against < 0.05: OR 1.99
  (1.63–2.43); current smokers OR 2.03 (1.65–2.49).
  Cochrane review of smoking cessation and mental health (Taylor GMJ et al.,
  doi [10.1002/14651858.CD013522.pub2](https://doi.org/10.1002/14651858.CD013522.pub2),
  PMID 33687070) points the same way (cessation lowers depression symptoms,
  SMD −0.30, very low certainty).
- PHQ-9 cut-off 10: Kroenke K et al., J Gen Intern Med 2001;16:606, PMID
  11556941, doi
  [10.1046/j.1525-1497.2001.016009606.x](https://doi.org/10.1046/j.1525-1497.2001.016009606.x):
  a score ≥ 10 had sensitivity 88 % and specificity 88 % for major depression
  (primary care).
- Lymphopenia threshold: Warny M et al., CMAJ 2020;192:E25, PMID 31932337, doi
  [10.1503/cmaj.191024](https://doi.org/10.1503/cmaj.191024): count under
  1.1 × 10⁹/L; 108,135 people; HR 1.67 (1.42–1.97) for non-haematological
  cancers (not used here; no death is read).
- PSY-CA, as in §0.

## 2. Harness (fixed)

**People.** NHANES 2005–2014, examined, aged 20 or more, never told they had a
cancer (`MCQ220 = 2`; as E43: cancer treatment lowers lymphocytes and goes
with low mood, and an earlier cancer is a reverse-causation route), with every
covariate below (alcohol excepted) and a complete PHQ-9. Unweighted, as in the
rest of the programme. No mortality file is opened.

**Exposure.** `phq`: PHQ-9 total score (`DPQ010`–`DPQ090`, each 0–3), per SD
over the line's people; `dep`: score ≥ 10 (1/0). `DPQ100` (difficulty) is not
used.

**Markers.** `lym`: natural log of the lymphocyte count (`LBDLYMNO`); `low`:
lymphopenia, count under 1.1 × 10⁹/L (on the 0.1 grid: 1.0 or less); `nlr`:
natural log of the neutrophil count (`LBDNENO`) over the lymphocyte count.
**Direction of "weaker":** a lower count, more lymphopenia, a higher NLR. A
raised NLR can come from more neutrophils with no loss of lymphocytes; the NLR
line is therefore read with the count line (§5).

**Adjustment** (every line) and why: age and age squared (counts and
depressive symptoms both vary with age); sex; **ethnicity** (`RIDRETH1`, five
levels; **added to the brief's list**: blood neutrophil counts differ by
ancestry, which moves the NLR, and the prevalence of depressive symptoms
differs by group); **smoking**: log serum cotinine, standardised (the measured
dose, so no self-report; smoking raises leukocytes — the known answer — and
goes with depression — KA3); body-mass index (raises white cells, goes with
depression); **alcohol**: a drinker indicator (`ALQ101 = 1`), log(1 + drinks
per day on drinking days, `ALQ130`, 1–25), and an indicator of "no alcohol
answer" (those are set to 0, 0 and kept; **changed after the preflight**: complete cases lost
2,199 people, mostly older, who carry most of the lymphopenia); **income**:
income-to-poverty ratio (`INDFMPIR`, complete cases: it is missing in about
8 %; low income goes with depression, with smoking and with counts); survey
wave (assay and analyser changes). Not in the model, by choice: education,
chronic disease, medicines (steroids, antidepressants, anti-inflammatory
drugs), sleep, infection in the last days, kidney function (§5).

**Model.** Least squares with an HC1 standard error for `lym` and `nlr`;
logistic regression (model-based SE) for `low`. b = coefficient of the
exposure: log units per SD of the score (or per person with a score ≥ 10);
printed in marker SD (b over the marker's SD in the line) or as an odds ratio.
Test: one-sided, in the direction of "weaker".

## 3. Predictions and verdict rules

α = 0.05 one-sided, **Holm over the confirmatory markers of each exposure**
(two families: `phq` and `dep`, two markers each). A registered line whose gate
fails in the run keeps its place in its Holm family with p = 1 and reads
UNINFORMATIVE. Printed beside every line: the opposite-direction p, the 95 %
interval, and whether a weakening of the smallest effect worth knowing is
**EXCLUDED** (upper limit of the interval in the weak direction below it).

### Known answers (safeguards; any FAIL → "E45: UNINFORMATIVE", no verdict line)

Smoker = serum cotinine ≥ 10 ng/mL; adjustment as above without cotinine; the
sample of the analysis.
- **KA1** — smokers have a higher white-cell count (log `LBXWBCSI`), one-sided
  p < 0.001 (Tollerud; Higuchi).
- **KA2** — smokers have a higher lymphocyte count (log). Same rule.
- **KA3** — smokers more often have a PHQ-9 score ≥ 10 (logistic, b > 0, one-sided
  p < 0.001; Wang 2026; checks that the PHQ-9 files are read and scored).
- Each has its gate (power ≥ 0.80 at the literature size; §4); a failed gate is
  a failed safeguard.

*Predicted: PASS, PASS, PASS* (KA2 is the weakest: Higuchi gives no size for
lymphocytes alone).

### Lines — 6; 4 confirmatory (P0)

| Marker | `phq` (per SD) | `dep` (≥ 10) |
|---|---|---|
| log lymphocyte count | **confirmatory** | **confirmatory** |
| log NLR | **confirmatory** | **confirmatory** |
| lymphopenia | read-out: no gate, no verdict, label READ-OUT (power below 0.80 in the Holm family, said in advance) | read-out (same) |

(Six lines in all: two exposures × three markers.) For a confirmatory line: **CONFIRMED** (the
score goes with a weaker marker) if it passes Holm; **REFUTED** (not shown)
otherwise; **UNINFORMATIVE** if its gate fails in the run. A read-out prints
the same numbers with the label READ-OUT; its verdict is never used.

**What CONFIRMED and REFUTED mean (added by the audit, §9).** CONFIRMED says
only that the linear coefficient is distinguishable from zero in the weak
direction after Holm. It does **not** say that the smallest effect worth knowing
(0.05 or 0.10 SD) was reached: with about 19,400 people a coefficient of 0.02 SD
can be CONFIRMED. The printed "weakening of 0.05 SD or more EXCLUDED / not
excluded" and the interval give the size; the text of the result must quote
them beside the verdict. REFUTED says that no linear weakening was shown, with
the power stated in §4; it is not "no association" (the shape may be
non-linear, §5). The count and the NLR lines are not independent (the ratio
contains the count): a CONFIRMED count line makes a CONFIRMED NLR line likely,
and the Holm family of two is then conservative, not exact.

*Predictions (written before any look; confidence low).* NLR: **even odds**
(the community NHANES estimate is null after adjustment, OR 1.06, while three
other NHANES papers report a non-linear association; a linear term can miss a
U shape). Lymphocyte count: **REFUTED** is the likelier (the clinical NLR rise
is "primarily driven by neutrophils", Daray 2024). Lymphopenia: read-out; a
null is expected. If a line is CONFIRMED, the size is expected to be a few
hundredths of a marker SD, far below the 0.5 to 1.6 SD that E43 §1 computed
for model R to need.

## 4. Power (rule P0) and gates

**Preflight, quoted (`power_preflight.txt`).** Simulated markers on the real
people, real PHQ-9 scores and covariates; the marker in SD units with residual
SD 1 (conservative: covariates and the real residual variance lower it);
lymphopenia from a latent count below the 2.73 % quantile; each line carries
the effect alone, Holm over its family; 200 worlds.

**The effect planted.** No verified community estimate of depression on a
lymphocyte count exists (§1), so the bar is **the smallest effect worth
knowing, stated beforehand: a weakening of 0.05 marker SD per SD of the PHQ-9
score, and of 0.10 SD for a score ≥ 10** (about a correlation of 0.05; a
score ≥ 10 is roughly two score-SD above the rest). Reasons: below this, the
association explains under 0.3 % of the variance of the marker, and the
fully adjusted NHANES NLR odds ratio of 1.06 (not significant) already sits
at or under that size; and far below the 0.5–1.6 SD that E43 computed as
necessary for model R. The external size (NLR SMD 0.73, 0.51–0.94, doi
10.1097/HRP.0000000000000444) is printed as an upper reference.

| Line (people) | Power at 0.05 SD (`phq`) / 0.10 SD (`dep`), Holm, 200 worlds | At half | Status |
|---|---|---|---|
| `lym:phq` (19,382) | 1.00 | 0.92 | confirmatory |
| `nlr:phq` (19,382) | 1.00 | 0.90 | confirmatory |
| `lym:dep` (19,382; 1,672 with a score ≥ 10) | 0.96 | 0.54 | confirmatory |
| `nlr:dep` | 0.97 | 0.48 | confirmatory |
| `low:phq` (528 lymphopenic) | **0.69** with Holm over three (0.82 alone, no Holm) | 0.20 | **read-out**: under the floor in a Holm family of three; in the run it prints READ-OUT, no gate is computed for it and no verdict is drawn |
| `low:dep` | **0.31** (0.52 alone) | 0.10 | read-out, same (0.52 alone is also under the floor) |

First step (three markers in each family): `phq` 1.00, 0.69, 1.00 (lym, low,
nlr); `dep` 0.94, 0.31, 0.94. Because lymphopenia fell below 0.80, **the design
was changed before registration** (P0 rule 3): lymphopenia left the Holm
family and became a read-out (not "UNINFORMATIVE by its gate": the run computes
no gate for it and prints READ-OUT; the preflight power is quoted as information), and the preflight was repeated for the final
families (step 2, seed 46). At the external size (0.73 and 0.51 SD for a score
≥ 10) power is 1.00 on every line. Nothing planted, 1,000 worlds, Holm over the
two confirmatory markers: share of worlds with a CONFIRMED line `phq` 0.053,
`dep` 0.041 (nominal 0.05; step 1, per line, 500 worlds: 0.014 to 0.028).
Known answers at the literature size (200 worlds): KA1 1.00, KA2 1.00, KA3 1.00.

If nothing is there, about 0.1 of a CONFIRMED line is expected by chance over
the two families together (two families at about 0.05 each).

**Gates in the run** (binding; computed before any real marker is read, same
functions, seed 45, 200 worlds): each confirmatory line at 0.05 / 0.10 SD, Holm
over its family (floor 0.80); KA1 at +0.148 log units for smokers (Tollerud,
ln(8.50/7.33)), KA2 at half of it (+0.074), KA3 at an odds ratio of 1.5 (a
discount of the 2.0 of Wang 2026), noise from each marker's own marginal, 200
worlds, floor 0.80.

**Null loops (K4).** The PHQ-9 score of each person is exchanged with that of
another person of the same wave, sex and ten-year age band, 200 times; markers
and covariates stay. The number of loops with at least one CONFIRMED line must
be at most 18 in each exposure family (99th percentile of a count at 5 %).
Otherwise no verdict. By chance alone a family exceeds 18 of 200 in 0.6 % of
cases if its chance of a CONFIRMED line is 0.05, in 1.0 % if it is 0.053 (the
preflight's 1,000-world estimate for `phq`), about 1.2 % for either of the two
(binomial, computed by the audit).

## 5. Limits stated beforehand

- **Cross-sectional, one blood sample.** An association on the same day: no
  direction. Illness can lower mood and shift counts together; a hidden
  disease, sleep loss or a recent infection touches both.
- **The NLR is a ratio.** A higher NLR can come from more neutrophils (stress
  raises neutrophils through cortisol) with the lymphocyte count unchanged; a
  CONFIRMED NLR line with a REFUTED count line is read as a **neutrophil**
  effect, not as lymphocyte loss. Only the count and lymphopenia lines speak of
  lymphocytes.
- **Linear terms.** Published NHANES work finds a U-shaped or non-linear NLR
  link; a linear coefficient can miss it. No non-linear model is registered.
- **Not adjusted:** education, chronic disease, medicines (steroids,
  antidepressants, anti-inflammatory drugs, which can move counts), sleep,
  recent infection, kidney function, pregnancy. Residual confounding by
  tobacco beyond cotinine, and by income, is likely.
- **Lymphopenia is rare** (528 people): its lines are read-outs; no verdict is
  drawn from them.
- **A questionnaire score.** The PHQ-9 is a symptom count over two weeks, not
  a diagnosis; ≥ 10 is a screening cut-off; nothing is said about a person.
- **Alcohol** is self-reported and filled with an indicator for the 2,199 who
  were not asked or did not answer; income is complete-case.
- **Unweighted** NHANES; associations describe these participants.
- **Not blind:** the published NHANES papers (§1) were read; their results do
  not set the registered bar.
- The cancer-death side comes only from the literature (§0); a null here does
  not say that depression has no link with cancer, and a CONFIRMED line does
  not show that any immune effect reaches cancer. Model R is not applied.
- Written by a language model; **no statement on prevention, diagnosis,
  screening, follow-up or treatment**.

## 6. Safeguards and order of the run

- `--selftest` on simulated people and made-up tables only; writes no log. It
  covers every printed comparison line with a positive and a negative control:
  the estimators (sandwich SE by hand, logistic recovery), the one-sided
  direction of each marker, Holm and the verdict rule on hand-made numbers
  (gate floor at exactly 0.80 and 0.7999, Holm family excluding read-outs),
  the coding by hand (PHQ-9 sum and missing items, alcohol, stored zeros), the
  loader on made-up survey tables (exclusions, lymphopenia coding, the NLR,
  alcohol filling, the blind mode), the design matrix, K1, K2, K5, the gate
  machinery (planted seen, nothing planted not seen, opposite direction not
  seen, line gates, known-answer gates positive and negative), the null-loop
  exchange and null loops, whole runs on simulated worlds (planted world:
  the right CONFIRMED, every kind of printed line, the order of the run; null
  world: REFUTED; the "EXCLUDED" read-out; failed K1, K2, K5, KA1, KA3, K4, a
  failed gate → UNINFORMATIVE), strict arguments (exit 2, nothing written),
  the error path (log ends with "E45: UNINFORMATIVE (the run stopped on an
  error …)", no directory printed), the one-run guard (exit 3, log
  unchanged), and that the script names no mortality file. Output:
  `selftest.txt`, **SELFTEST PASS (69 of 69 checks)** after the audit (52 before).
  Mutation testing: done by the audit, 87 planted faults, §9.
- **K1** sample sizes: 19,466 analysis sample, 19,382 per line, within 1 %.
- **K2** coding: lymphopenia between 0.5 and 8 % of the sample; PHQ-9 score
  within 0–27; a score ≥ 10 in 2 to 20 %.
- **K5** the five PHQ-9 files have the registered sha256 (`nhanes_e45/README.txt`).
- Order: K5, K1, K2, gates (simulated markers), known answers KA1–KA3 (the
  first real markers read), K4 null loops, the six lines.
- **One run:** the log is created at the start ("THE RUN HAS STARTED") and
  rewritten at the end; a second launch stops with exit code 3. Strict
  arguments: exactly `POOL DPQDIR` (two existing directories) or `--selftest`;
  anything else exits with code 2 and writes nothing. A run that stops on an
  error prints "E45: UNINFORMATIVE (the run stopped on an error …)" with no
  directory, and any earlier verdict line is void.
- Command, from the repository root (to be placed as `sim/depression_lymphocytes.py`):
  `PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/depression_lymphocytes.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes_e45`.
  Time (corrected by the audit): the preflight's 21 minutes came from the
  lymphopenia logistic fits, which the run does not make in its gates; the
  whole run (gates, known answers, 200 null loops, six lines) took 23 s wall
  clock on simulated people of the real size (19,466), so about 1 to 3 minutes
  are expected on the real files, which add the reading of about 40 survey
  files. Not measured on the real files.

## 7. Design changes made before registration, with reasons

1. **Second question (cancer death) not registered** (§0): P0 and the brief
   forbid reading the death; PSY-CA is null; no event count reaches an
   informative size. Recommended: no PHQ-9 death line.
2. **Ethnicity added** to the adjustment (not in the brief's list): NLR
   differs by ancestry and so does the score.
3. **Alcohol filled with a missing indicator**, after the first preflight
   showed a complete-case sample of 17,267 (alcohol unknown in 2,199, mostly
   older people, where lymphopenia sits).
4. **Lymphopenia a read-out**: power 0.69 (`phq`) and 0.31 (`dep`) in a Holm
   family of three, under 0.80 (P0, rule 3); the family was reduced to the
   count and the NLR and the preflight repeated.
5. **Bar of link (b) = smallest effect worth knowing** (0.05 SD per SD of the
   score; 0.10 SD for ≥ 10), no verified community estimate being available;
   the clinical meta-analytic 0.73 SD is an upper reference only.
6. **Known answers**: KA1, KA2 reused from E43; KA3 added (smoker → PHQ-9 ≥ 10)
   to check the new files. The depression → NLR literature is mixed and is
   not used as a safeguard.
7. **Holm per exposure** (two families), not across all six lines.
8. **PHQ-9 coding bug** (stored zeros) found and fixed in the preflight, no
   marker read (§1).

## 8. Downloads

Five public CDC files `DPQ_D`–`DPQ_H` into the new folder
`/mnt/data/xdev-cache/elenchus-geo/nhanes_e45/`; URL, size and sha256 in its
`README.txt` (§1). No other file.

## 9. Changes made by the audit (2026-11-23, before the run)

An independent audit (a language model, not a human) read the prereg, the
script, the self-test, the power preflight and the loader, and mutation-tested
the script in copies under its own work folder. It set no real lymphocyte,
lymphopenia or NLR value against any PHQ-9 score and ran no real analysis; it
read file names, the five DPQ hashes (recomputed from the files on disk: they
equal `nhanes_e45/README.txt` and the script), and the saved logs. Originals are
kept beside this file as `*_before_audit.*`. `mutation_audit.txt` holds the list
and the result of the planted faults.

**Checked and found right.** One-sided directions (a lower count, more
lymphopenia, a higher ratio; opposite-direction p printed); Holm per exposure over
`lym` and `nlr`, lymphopenia outside the family; gate floor 0.80 (exactly 0.80
passes, a failed confirmatory gate keeps p = 1 in its family and reads
UNINFORMATIVE); the order of the run (K5, K1, K2, gates on simulated markers,
KA1–KA3, K4, lines); sample filters (age 20 or more, examined, `MCQ220 = 2`,
every covariate but alcohol, complete PHQ-9); PHQ-9 coding (nine items 0–3, a
refused, unknown or empty item gives missing, the stored zero of about 5e-79 is
rounded to 0 before the test); `dep` = score 10 or more; lymphopenia =
count rounded to 0.1 below 1.1; NLR = log(neutrophils / lymphocytes); alcohol with
a missing indicator; five ethnicity levels and four wave indicators; the
one-run guard (exit 3), strict arguments (exit 2, nothing written), the error
path (verdict void, no directory in the text); a failed safeguard prints
"E45: UNINFORMATIVE (safeguard … failed ; no verdict line)" and stops. No home
path or personal name is in the script, the preflight outputs or the self-test
output (the scratch `selftest_try*.txt` files of the loop folder hold tracebacks
with the work path and are not deliverables). **P0 (rule 1, 5):** the preflight
scripts call the loader with `blind=True` (every marker becomes a known flag at
load); only marginals of each marker alone (n, mean, SD, percentiles, the
lymphopenia share) and R² of the exposure on the covariates were printed; the
real run reads markers only after the gates, and sets them against smoking (KA
1–2), against a permuted score (K4) and against the score (lines) in that order;
the preflight and the run need no mortality file (none is named). Nothing leaks.
The 19 DOIs and PMIDs of the text were re-read in PubMed by the audit (below).

**Citations re-read in PubMed.** PSY-CA (PMID 37545248), Shan 2022 (36137489),
Meng 2022 (35932936), Yin 2023 (37178815), Wang J 2020 (33102595), Chen 2024
(38468463, the lymphocyte-to-HDL paper), Zhou 2025 (41481888), Mazza 2018
(29535038), Daray 2024 (38802507), Tollerud 1989 (2786361), Higuchi 2016
(27583199), Wang ZY 2026 (41680728), Taylor 2021 (33687070), Kroenke 2001
(11556941), Warny 2020 (31932337), the two stress papers (Immunity 2020, PMID
32937153, glucocorticoid signalling in tumour CD8 T cells; Cancer Immunol Res
2021, PMID 33762351, chronic adrenergic stress) and the aggregate RR paper (Wang
YH 2020, PMID 31745237). Every DOI maps to the PMID and the title given; the
numbers quoted (OR 1.06 0.98–1.15, inflection 1.78; 34,324 and 3,009; 32,749;
37 studies, 88,019, SMD 0.73 0.51–0.94, OR 1.57; Mazza MDD SMD 0.670, p 0.028,
I² 89.9 %; 8.50 against 7.33; 37,972; 9,571, OR 1.99 and 2.03; SMD −0.30; 88 % and
88 %; 108,135 and HR 1.67; PSY-CA 18 cohorts, 319,613, 25,803, HR 1.04–1.23)
match the abstracts. **One was not verifiable as written:** the abstract of Wang
ZY 2026 does not state the PHQ-9 cut-off (§1 now says so). The "RR 1.13" had
no PMID in the draft and was "from the review": it is Wang YH 2020 (now cited).

**Changed.**
1. **Lymphopenia wording** (§4 table, §7 point 4): the draft said "expected
   UNINFORMATIVE by its gate" for the lymphopenia read-outs; the script computes
   no gate for them and prints READ-OUT with no verdict. The text now says that.
2. **What CONFIRMED means** (§3): a CONFIRMED line is "distinguishable from
   zero", not "reaches 0.05 or 0.10 SD" (about 19,400 people detect 0.02 SD);
   the interval and the EXCLUDED flag must be quoted with the verdict; REFUTED
   is "no linear weakening shown", not "no association"; the count and NLR lines
   are not independent.
3. **No death line, honesty** (§0): the count behind "a few hundred cancer
   deaths" is now sourced (466 cancer deaths among 19,785 adults, 2005–2014,
   E26/E37 as quoted in E42; a period count, not by group); the event formula
   is the per-SD unadjusted one (410 for 1.13, 2,600 for 1.05 are right).
   466 reaches 1.13 about as the formula says but not 1.05; the conclusion
   (no PHQ-9 death line) stands.
4. **Run time** corrected (§6): about 1 to 3 minutes, not 10 to 20 (the
   preflight was slow because of lymphopenia logistic fits that the run does
   not make).
5. **K4 chance of failing with nothing there** (§4): 0.6 % per family at 0.05,
   1.0 % at 0.053, about 1.2 % for either.
6. **Self-test: 52 to 69 checks, 87 planted faults, all caught** (below).
   Code changes: none to the analysis; the made-up survey tables gained people
   (age 20 and 19, missing cancer answer, missing BMI, missing cotinine, float
   noise around 1.1, zero items stored as 5e-79).

**Declared, not changed.**
- *Two families, not corrected between them.* `phq` and `dep` are the same
  score cut two ways, so the two families are strongly correlated; the chance of
  at least one CONFIRMED line with nothing there is below the sum 0.053 + 0.041
  (about 0.09), and above 0.05. A CONFIRMED `dep` line with an unconfirmed `phq`
  line is the weaker evidence.
- *Linear term and the U-shape.* The published U-shape is NLR as the exposure
  and depression as the outcome; here the NLR is the outcome and the score
  enters linearly, so a U-shaped dependence of the NLR on the score can give a
  REFUTED with a real association. No spline is registered; REFUTED means
  "no linear weakening".
- *Adjustment.* Cotinine, BMI and income may lie on the path from depressive
  symptoms to the markers (low mood, smoking, weight, leukocytes); adjusting for
  them answers "beyond these" and can hide a real total association; ethnicity
  is a sound addition (neutrophil counts differ by ancestry); alcohol is
  self-reported and filled; steroids, antidepressants, inflammation and sleep
  are not in the model (§5).
- *Complete cases.* About 6 % are lost to missing cotinine, 8 % to missing income;
  K1 checks the sizes, not their composition.
- *The lymphocyte count and the NLR share a denominator;* a CONFIRMED NLR line
  with a REFUTED count line is a neutrophil effect (§5), and the reverse (count
  CONFIRMED, NLR REFUTED) would be read as a count effect too small to move the
  ratio.
- *Only the five DPQ files are hashed;* the other survey files are not (K1 and K2
  would catch a gross change).

**Mutation testing.** 87 planted faults, in copies, each run with `--selftest`.
The unmutated copy: PASS (69 of 69). On the first pass, with E45's own 52
checks, 39 of the first 80 faults were caught, 39 survived and 2 failed to
patch (rerun later, caught). The survivors were: the
opposite-direction p, the Holm boundary and the confirmatory set, the printed
gate PASS/FAIL, the known-answer gate floor and bar, the stored-zero PHQ-9
coding, the covariate values (age squared, income, cotinine scaling), the age,
cancer-answer, BMI and cotinine filters, the registered sizes and hashes, KA2
not enforced, null-limit boundary and per-exposure watch, the strata of the
exchange, strict arguments, gates not wired into the lines, printed label text,
the interval and EXCLUDED flag, the seed and the defaults of a real run, K2
bounds). After the 17 added checks: **87 of 87 caught** (list in
`mutation_audit.txt`). Categories: direction of the one-sided tests; Holm
family, Holm itself, alpha, confirmatory set; gate floor (boundary, printed,
known-answer); PHQ-9, lymphopenia, NLR and alcohol coding; covariates
dropped or replaced, wave and ethnicity indicators; sample filters;
K1, registered sizes, hashes, K2 bounds; known-answer bar, smoker cut, effect
size, KA2, KA3 outcome, rows; null loops (limit, boundary, one exposure,
not wired, strata, dep); one-run guard; strict arguments;
verdict wiring and stop wiring (gates ignored, K1, K2, K4, KA, KA gate, labels,
read-out label); unprinted comparisons (opposite p, EXCLUDED, interval
multiplier, marker SD); seed, defaults, real-run wiring, marginals;
path leak and failed-safeguard wording. Two caveats: a mutant that makes
`--selftest` itself write is possible only in these copies; the self-test checks
the source text of `main` for the real-run wiring because the real files cannot
be used in a self-test.

**Run command, after the audit** (from the repository root, script placed as
`sim/depression_lymphocytes.py`, `results/` present, log not yet existing):
`PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/depression_lymphocytes.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes_e45`
