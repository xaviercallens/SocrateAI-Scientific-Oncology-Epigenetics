# S3f option c: vitamin D trials, control-arm counts and baseline 25-OH-D from full texts

Written 2026-11-28 by a language model; not human-checked.

Scope: VITAL (incl. any post-intervention extension) and D-Health (cancer incidence 40096917, mortality 35026158). Control-arm (placebo) counts, baseline 25-OH-D, strata by baseline 25-OH-D. No model was run. Effect estimates are kept in the last section only, labelled not for use in a fit. Builds on results/s3f_vitamin_d_screen.md and results/s3f_vitamin_d_design_facts.md; where a number differs from those files it is flagged.

Evidence labels: **R** = raw text read by me (Europe PMC / NCBI XML or a PDF text-extracted with pdftotext; no summariser). **S** = read through a summariser model (WebFetch), unchecked. **A** = abstract only. **D** = derived by me by subtraction or arithmetic from R numbers (check before use).

## 1. Access log

| Source | Access level | How | Result |
|---|---|---|---|
| VITAL main, Manson NEJM 2019 (30415629, PMC6425757) | Full text, author manuscript with Tables 1-3 (R) | Europe PMC and NCBI efetch XML | Tables 2 and 3 read raw. Supplemental Appendices (docx, NIHMS1004612) **not obtained**: PMC returned an HTML challenge page, Europe PMC 403. Figure 2 (cumulative incidence by year) is an image, not read |
| VITAL post-intervention cancer report | **Not found** | Europe PMC searches (post-trial, post-intervention, extended follow-up), 2022-2026 | Only the autoimmune 2-year post-trial paper (38272846, abstract-level, not cancer). The NEJM paper states 2 more years of follow-up was planned. No cancer or mortality result after the intervention found. Absence of evidence from my searches, not proof of none |
| D-Health cancer incidence, Neale 2025 (40096917, doi 10.1016/j.jsbmb.2025.106738) | **Abstract only (A)** | Europe PMC core record (not open access, not in PMC); publisher page 403; Unpaywall no OA location; Elsevier API refused | Placebo cancers 1304 (abstract) |
| D-Health cancer incidence statistical analysis plan, QIMR Berghofer (qimrb.edu.au, "cancer incidence analysis plan", version 2, 26 Aug 2024) | Full text of the plan (R, PDF text-extracted) | WebFetch saved the PDF, then pdftotext | Pooled (both-arm) counts and person-years, design numbers. Blinded descriptive table A1 plus expected-count appendix B. Sample tables C-F are fake data and were ignored |
| D-Health mortality, Neale Lancet Diabetes Endocrinol 2022 (35026158) | **Abstract only (A)** | Europe PMC core record; publisher 403; Bond University repository page has no full text | Deaths 538 placebo; cancer deaths per arm **not retrieved** |
| D-Health BMJ cardiovascular, 37380191 (PMC10302209) | Full text (R) | Europe PMC XML | Baseline table and 25-OH-D statements; no cancer counts |
| D-Health cardiometabolic 2026 (41599971, PMC12845487) | Full text (R) | Europe PMC XML | Predicted 25-OH-D split, placebo-subset measured share below 50 nmol/L |
| D-Health infection hospitalisation, UK Biobank emulation 2026 (42514345, PMC13414773) and CV emulation 2026 (42484779, PMC13809338) | Full text (R) | Europe PMC XML | Secondary statements of the D-Health 25-OH-D distribution (these are by other authors, citing the trial; not primary) |
| Pilz-group "randomized trials revisited" for cancer incidence and mortality (43014140, 2026) | Not open access; not read | none | Could hold the per-arm cancer death counts; ask the owner for access |
| Meta-analyses 35954381 (PMC9367315) and 36345522 (PMC9636470) | Full text (R) | Europe PMC XML | Searched for D-Health event counts: tables give n and follow-up only, no cancer death counts |

## 2. VITAL (placebo arm, n = 12,944; vitamin D arm 12,927)

All numbers in this section are R from the NEJM author manuscript unless marked D.

### 2.1 Placebo counts over the whole intervention (median 5.3 years, range 3.8-6.1)

| Endpoint | Placebo events | Note |
|---|---|---|
| Total invasive cancer | 824 | Table 2 |
| Breast | 122 | |
| Prostate | 219 | |
| Colorectal | 47 | |
| Cancer death | 187 | |
| All-cause death | 493 | |
| Cardiovascular mortality | 138 | |

### 2.2 By follow-up period (the only time split in the main text: events after excluding the first 2 years, Table 2)

| Endpoint | Placebo, whole period | Placebo, after year 2 (R) | Placebo, first 2 years (D = difference) |
|---|---|---|---|
| Total invasive cancer | 824 | 522 | 302 |
| Cancer death | 187 | 149 | 38 |
| All-cause death | 493 | 384 | 109 |

The difference is a by-subtraction approximation of events in years 0-2 (those still at risk after year 2 are counted in the "after year 2" column by the authors' method; check against the supplement). The first-1-year exclusion counts are not in the main text (they are in the supplement, not obtained). Cumulative incidence by year is in Figure 2, an image. Person-years: not stated in the text read. Follow-up for mortality was over 98%.

### 2.3 Placebo-arm counts by prespecified subgroup (Table 3, invasive cancer)

| Subgroup | Total n (both arms) | Placebo invasive cancers |
|---|---|---|
| Age below median 66.7 | 12,859 | 322 |
| Age 66.7 or above | 13,012 | 502 |
| Men | 12,786 | 488 |
| Women | 13,085 | 336 |
| BMI under 25 | 7,843 | 278 |
| BMI 25 to under 30 | 10,122 | 323 |
| BMI 30 or above | 7,289 | 199 |
| Baseline 25-OH-D **below 20 ng/mL (50 nmol/L)** | 2,001 | 63 |
| Baseline 25-OH-D 20 ng/mL or above | 13,786 | 464 |
| Baseline 25-OH-D below cohort median (31 ng/mL, about 77 nmol/L) | 7,812 | 252 |
| Baseline 25-OH-D at or above median | 7,975 | 275 |
| Using out-of-study vitamin D at baseline: yes / no | 11,030 / 14,841 | 376 / 448 |

The placebo n inside each 25-OH-D stratum is not given (only the stratum total); about half the stratum total can be assumed under randomisation (D, not stated). There is no cancer-death count by 25-OH-D stratum in the main text. The paper states the effect did not vary by baseline 25-OH-D, in subgroups chosen a priori, without multiplicity control.

### 2.4 Baseline 25-OH-D (R)

- Measured in 15,787 of 25,871 (61%), samples analysable at baseline. Mean 30.8 ng/mL (SD 10.0), about 77 nmol/L.
- **Below 20 ng/mL (50 nmol/L): 12.7%** (about 2,001 people). 20 to under 30 ng/mL (50 to under 75 nmol/L): 32.2%. So **below 30 ng/mL (75 nmol/L): about 44.9%** (D, sum).
- **Below 30 nmol/L (12 ng/mL): not reported** in the text read. Below 25 nmol/L: not reported. A deficiency share by that cut would need the supplement or the investigators.
- Repeat sample (n = 1,644) at 1 year: mean 29.8 to 41.8 ng/mL in the vitamin D arm; change -0.7 ng/mL in placebo.
- Outside vitamin D use above 800 IU/day in the placebo arm: 5.6% at 2 years and 10.8% at 5 years (R). This contaminates the control arm, more among people who learned they were low.
- A 2026 paper (CV emulation, R but secondary) says only 15% of VITAL were insufficient or deficient (under 50 nmol/L); this differs slightly from the 12.7% in the primary paper (cut-point or sample differences not stated). Use the primary.

Difference from earlier file: results/s3f_vitamin_d_design_facts.md said below 20 ng/mL "about 2,000" and 45% below 30 ng/mL; both confirmed here.

## 3. D-Health (placebo n = 10,653 randomised; 10,648 in the cancer incidence analysis)

### 3.1 Cancer incidence (40096917: abstract plus the analysis plan)

| Item | Value | Label |
|---|---|---|
| Analysed | 21,308 (vitamin D 10,660; placebo 10,648; 11,530 men (54%), 9,778 women; mean age 69, SD 5.5) | R (plan) |
| Placebo participants with at least one cancer (excluding keratinocyte cancers; melanoma included) | **1,304** | A |
| Both arms together | 2,640 = 1,735 men + 905 women | R (plan Table A1; equals 1336 + 1304 from the abstract, a consistency check) |
| Person-years at risk, both arms | 53,187 men + 46,878 women = 100,065 | R (plan Table A1). Placebo person-years not stated; about half (D) |
| Both arms, by site (persons) | colorectal 236 (138 men, 98 women); lung 158 (95, 63); invasive breast 270 (women); prostate 580 | R (plan Table A1; breast version-1 definition excluded in situ, version 2 includes them, so recheck) |
| Follow-up | from randomisation to the earliest of first event, 31 Dec 2019, 5 years + 1 month, last known alive | R (plan) |
| Registry linkage | state cancer registries (WA gave invasive only) | R (plan) |
| Placebo by year or period | **not retrieved** | the 2025 paper's figures and tables not opened |
| Placebo by age and sex | at-risk counts only (design, section 3.4); events by age and sex not retrieved | |

### 3.2 Mortality (35026158: abstract only)

- Deaths 1,100 (placebo 538, 5.1%; vitamin D 562, 5.3%). Median follow-up 5.7 years (IQR 5.4-6.7). **Cancer deaths per arm: not retrieved** (neither the abstract nor the public pages give them). Another record states cancer was 51% of deaths with an identified cause (a web summary of the paper, S-level, unverified): this would put placebo cancer deaths probably above 100, but that is an inference, not a count.
- Exploratory analysis after the first 2 years was reported (abstract); counts not retrieved.

### 3.3 Baseline 25-OH-D (no baseline blood was drawn)

| Item | Value | Label |
|---|---|---|
| Mean in the placebo arm during follow-up (random subsample of 3,943, 4,441 samples) | 77 nmol/L (SD 25); BMJ paper text says 76 | R |
| Share below 50 nmol/L in the placebo subsample (deseasonalised) | **13%** | R (BMJ paper, cardiometabolic paper) |
| Share predicted below 50 nmol/L at baseline (boosted regression trees; AUC 0.71; positive predictive value 0.23) | 24.0% (vitamin D arm) and 24.8% (placebo) | R. This over-calls: only 13% were actually below 50 |
| Share at or above 50 / below 50 per a 2026 secondary paper | 86.0% / 14.0% | R but secondary |
| **Share below 30 nmol/L** | **not reported** | the UK Biobank comparison (17.0% below 30) is a different population and is not D-Health |
| Exclusions | supplements over 500 IU/day, hypercalcaemia, kidney stones, osteomalacia, sarcoidosis | |

Stratum counts by 25-OH-D: the trial pre-specified a split by predicted baseline 25-OH-D (below 50 vs 50 or above); for cancer incidence it is in the 2025 paper (not read). Because the split uses a prediction with a positive predictive value of 0.23, it is a weak proxy for deficiency; no stratum by measured baseline 25-OH-D exists.

### 3.4 Design numbers from the analysis plan (not observed events)

Placebo at-risk n by age and sex (Table B2, R): men 5,763 and women 4,885; ages 60-64 2,624; 65-69 2,914; 70-74 2,893; 75-84 2,217. The plan's registry-rate projection of 1,049 placebo people with a cancer over 5 years was lower than the 1,304 observed (about 20% low, D), so use observed counts, not the projection.

## 4. Would the data allow a P0?

Rule of this repository (from S3c, docs/ASPIRINE-NON-CONCLUANT.md and protocol/AMENDMENTS.md): at least 100 control-arm events on a cancer-incidence endpoint, and power of at least 0.80 by simulation at the stated effect size (S3c example: 355 control cases needed for HR 0.80 on colorectal incidence).

| Test | VITAL | D-Health |
|---|---|---|
| At least 100 placebo events on all-cancer incidence | Yes, 824 (R) | Yes, 1,304 (A) |
| At least 100 placebo events on a single site | Prostate 219, breast 122 (R); colorectal 47 no | Colorectal about 118 placebo (D, half of 236 pooled, not observed), lung about 79, breast about 135, prostate about 290 (all D, not read per arm) |
| At least 100 placebo cancer deaths | Yes, 187 (R) | Probably, not confirmed |
| Data by time since randomisation | Only the two-year split (D, section 2.2); yearly curve is an image | Not retrieved |
| Stratum by baseline deficiency | Measured, below 20 ng/mL: 2,001 people, 63 placebo cancers (R); too few to power a deficiency-only fit | Predicted only, weak (PPV 0.23) |
| Follow-up | 5.3 years, no post-trial cancer data found | 5 to 5.7 years, none |

Conclusion on the size criterion only: **both trials pass the 100-event floor on all-cancer incidence.** Whether a P0 is registrable depends on the second condition (power at least 0.80 on the specific model endpoint, which needs a simulation I was told not to run) and on the model: the trials ran 5 years in replete people; in VITAL the deficient stratum has 63 placebo cancers and in D-Health no measured deficient stratum exists. A P0 for a model whose vitamin D effect acts through a deficiency state would therefore very probably fail on power in the deficient stratum, and would have to rely on a whole-cohort effect that is measured in replete people. This is a judgement for the owner; no simulation supports it.

## 5. What a deficiency state in the model would need as inputs

1. Distribution of 25-OH-D in the population by age and sex (a continuous or banded exposure; share below 30, below 50 nmol/L). Not in the trials: VITAL gives 12.7% below 50 nmol/L and about 45% below 75 nmol/L (all older adults, volunteers, measured in 61%); D-Health gives 13% below 50 nmol/L in a placebo subsample. A population survey (NHANES in the repo, or UK Biobank) is the natural source for age and sex bands, with assay and season adjustment.
2. Dose-response of 25-OH-D to supplement dose, per schedule: VITAL +12 ng/mL (about +30 nmol/L) at 2000 IU/day; D-Health +38 nmol/L difference at 60,000 IU/month. Both from the papers read.
3. A mechanism and sign for how deficiency changes a model parameter (initiation rate, clone growth, immune clearance, repair): not supplied by any trial; this is a model assumption that must be fixed before the data are looked at.
4. Time scale: the trials are 5 years against a latency of cancer that is longer; a lag between 25-OH-D correction and incidence has no data (VITAL cancer deaths fell after year 2 in the authors' unplanned analysis, see section 6, which says nothing on mechanism).
5. Control-arm event counts by age, sex, site and period (cancer incidence by age and sex is already in the repo for colon, not searched here).
6. Deficient-only outcome data: absent. No trial enrolled people selected for deficiency; the deficient stratum of VITAL has 2,001 people and 63 placebo cancers.
7. Competing mortality and cause of death (D-Health and VITAL give all-cause and cancer death; VITAL placebo 493 and 187).
8. Contamination: outside supplement use in the placebo arm (VITAL 10.8% at 5 years).

## 6. Effect estimates (not for use in a fit)

Recorded only so the reader knows what the full texts contain. Read from the same sources; the owner should not feed them to a model or a threshold.

- VITAL (R): invasive cancer HR 0.96 (0.88-1.06); cancer death 154 vs 187, HR 0.83 (0.67-1.02); excluding the first 2 years, cancer incidence HR 0.94 (0.83-1.06) and cancer death 112 vs 149, HR 0.75 (0.59-0.96); excluding the first year, cancer death HR 0.79 (0.63-0.99) (stated in the text as not specified in the protocol); cancer death with adjudicated cause (n = 153) HR 0.72 over the whole period and 0.63 after 2 years. Test of proportionality over time significant for cancer death. By baseline 25-OH-D, below 20 ng/mL: invasive cancer HR 0.97 (0.68-1.39); at or above 20: 0.98 (0.86-1.12); interaction p 0.99. By BMI below 25: 0.76 (0.63-0.90), interaction p 0.002 (post hoc caveat in the paper).
- D-Health incidence (A): any cancer excluding keratinocyte, 1336 vitamin D vs 1304 placebo, HR 1.02 (0.95-1.10); excluding melanoma HR 1.04 (0.95-1.14).
- D-Health mortality (A): all-cause HR 1.04 (0.93-1.18); cancer mortality HR 1.15 (0.96-1.39); after the first 2 years HR 1.24 (1.01-1.54), exploratory.
- D-Health cardiovascular (R): hazard ratio of major cardiovascular events 0.87 (0.76-0.98) when predicted 25-OH-D 50 or above vs 1.04 (0.84-1.27) below 50, interaction p 0.14.
- The two trials point in opposite directions on cancer death (VITAL below 1, D-Health above 1); dosing schedules differ (daily 2000 IU vs monthly 60,000 IU).

## 7. Gaps and next steps

- D-Health cancer deaths per arm and by period; D-Health placebo cancers by year, age and sex; the 2025 paper's 25-OH-D stratum counts. Needs the publisher full texts (403 or paywalled) or the 2026 Pilz-group paper 43014140 (paywalled). Suggest the owner supplies the PDFs or asks the investigators.
- VITAL supplement (Supplemental Appendices docx): by-year or first-1-year counts, by-stratum cancer death counts. Blocked by an access challenge page; owner could download it by hand from PMC6425757.
- VITAL post-intervention cancer follow-up: not found; check again with the VITAL investigators or ClinicalTrials.gov NCT01169259 (not searched here).
- Share below 30 nmol/L: not available for either trial.
- All numbers marked R are raw text, but PMIDs and tables are not human-checked.
