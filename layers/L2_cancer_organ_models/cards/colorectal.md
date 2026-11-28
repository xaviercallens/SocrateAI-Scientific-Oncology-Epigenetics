Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: colorectal (colon and rectum, adenocarcinoma)

Status: FITTED in the manifest (tier C, SEER-fitted two-stage model, not changed by this card). This card adds the retrieved biology and the explicit mapping.

> Repair round 2 reading of the FITTED status. The fit is descriptive of SEER age-incidence under screening: polypectomy and screening remove precursors, so the incidence curve after age 50 is shaped by screening intensity (the male rate jumps from 36 to 69 per 100,000 at ages 50-54 in the SEER 2013-2017 table, C-084, section 4 below), and colon and rectum, right and left colon are fitted as one disease. The adenoma compartment of the same model failed its frozen acceptance rule and that line stops (C-087, C-090). The aspirin consistency reads (C-085, C-088, C-089) do not discriminate the model from a constant effect. Read r, g and rho below as labels for a descriptive fit, not as measured initiation, growth and conversion. Slots that depend on this one (L3 aspirin, L5 colorectal) cite C-087 and C-090 beside C-085. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run, abstract only unless stated, [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
Epithelium of the colon and rectum. The crypt stem-cell origin and the adenoma-carcinoma sequence are recalled, unretrieved [X]. In this repository the adenoma compartment was modelled and failed its acceptance rule (C-087, C-090, tier C).

## 2. Drivers and epigenetic programmes
| Item | Figure | Tier and source |
|---|---|---|
| Hypermutated tumours | 16% of 276 carcinomas; three-quarters of them microsatellite-unstable, usually with MLH1 silencing by hypermethylation, one quarter with mismatch-repair or POLE mutation | [L] PMID:22810696, abstract only |
| Frequently mutated genes | APC, TP53, SMAD4, PIK3CA, KRAS; also ARID1A, SOX9, FAM123B | [L] PMID:22810696 |
| Copy-number and fusion | ERBB2 amplification, IGF2 amplification, NAV2-TCF7L1 fusion | [L] PMID:22810696 |
| Expression subtypes (CMS) | CMS1 14% (immune, MSI), CMS2 37% (canonical, WNT and MYC), CMS3 13% (metabolic), CMS4 23% (mesenchymal, TGF-beta), mixed 13% | [L] PMID:26457759, abstract only |
| Chromatin lag after demethylating drugs | a lagging probe set in HCT116 reproduced across two laboratories and two drugs, not transferred to six other colorectal lines | [C] C-014 (cell lines, not tissue) |

CpG island methylator phenotype as a separate class is recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| All evaluated modifiable factors, United States 2014 | colorectal cancer ranked second after lung in attributable numbers: 76,910 cases and 28,290 deaths; the site-specific percentage is not in the abstract | [L] PMID:29160902, abstract only |
| Smoking cessation (Korea, 2.97 million adults) | colorectal HR 0.80 (0.72-0.89) for complete quitters against continuing smokers; observational | [L] PMID:38319658, abstract only |
| Excess body weight, alcohol, red and processed meat, fibre, calcium, inactivity | included in the factor list of PMID:29160902; per-factor colorectal fractions not retrieved | [L] list only; request below |
| Genetic lymphocyte count (Mendelian randomisation) | colorectal OR 0.90 (0.83-0.98) per SD, a read-out of a refuted contrast | [C] C-066 |

## 4. Age, sex and stage pattern
- Most frequently diagnosed at ages 65-74; 10.5% of new cases under 50; incidence at 40-49 rose by almost 15% from 2000-2002 to 2014-2016 (United States) [L] PMID:34003218, abstract only.
- SEER 2013-2017 male rate jumps from 36 to 69 per 100,000 at ages 50-54, the start of screening [C] C-084. The registry curve therefore mixes biology and screening.
- Stage distribution by age and sex: not retrieved. Stage at diagnosis is strongly linked to survival (stated in PMID:26464100, abstract only).

## 5. Subtypes that behave differently
MSI-high versus microsatellite-stable, CMS1 to CMS4 [L] (section 2). Right and left colon and rectum differ in genomics; colon and rectum are reported to share most genomic patterns once hypermutated cases are removed [L] PMID:22810696. Early-onset disease is a separate rising pattern [L] PMID:34003218; its drivers are not in the retrieved abstracts.

## 6. Mapping to layer-1 parameters
| Parameter | Reading | Status |
|---|---|---|
| r (initiation) | rate at which a stem-cell lineage acquires the first transforming change, rising with age and with exposure | fitted by sex to SEER; values in results/s3c_colon_round3a_log.txt (male r 5.757e-02, female 7.806e-02, as printed); the biological reading is ASSUMPTION |
| g (net growth of an initiated clone) | net clonal expansion | fitted (male 0.0739, female 0.0668, as printed) [C] C-085; reading as adenoma growth is ASSUMPTION |
| rho (conversion) | rate of malignant conversion of an initiated clone | fitted (male 1.792e-05, female 1.125e-05, as printed) [C] C-085 |
| clearance | removal of initiated clones, for example by polypectomy | not modelled in the SEER fit; screening effect absorbed into ages 50-54 |
| lag | time from malignant conversion to diagnosis | fixed assumption in the engine |

Fit quality: accepted in two forms (ages 55 and above, 3 parameters per sex, max log error 0.037 and 0.050; or 50-54 left out, ln r linear in age, 0.053 and 0.071) [C] C-085. Screening is not modelled.

## 7. Data that would fill or sharpen the slot
Age-, sex- and subsite-specific incidence by stage and by screening status; adenoma prevalence and recurrence with colonoscopy dates; MSI and CMS distributions by age; per-factor attributable fractions for the target population.

## 8. What would refute the mapping
- The adenoma line already failed: the model predicts 1 to 5% new established clones in 3 years against 49 to 61% recurrence in placebo arms (C-087); a two-group frailty and detection variant did not repair it (C-090). A reading of g as adenoma growth is therefore not supported in this form.
- Aspirin consistency reads do not separate the model from a constant effect or no effect (C-085, C-088, C-089).
- If incidence by birth cohort rises in young adults with no change at older ages, a time-invariant r(age) is wrong and a cohort term is needed.

## 9. Repository links
program/CLAIMS.psv rows C-084, C-085, C-086, C-087, C-089, C-090 (tier C); results/s3c_model_plan.md; results/s3c_colon_round3a_log.txt; docs/litterature-par-cancer/inflammation-aspirine.md.

## 10. Sources retrieved in this run
PMID:22810696, 26457759, 29160902, 38319658, 34003218, 26464100. All abstract-only reading. Nothing here is a statement about a person.
