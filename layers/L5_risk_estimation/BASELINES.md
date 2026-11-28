# Published model baselines for layer 5 (round 2)

Drafted 2026-11-28 by a language model, not reviewed by a human.

Purpose: every per-cancer card needs a published model to beat or to be compared with, on identical splits, before any claim of added value (`METHODS.md` floor rule). This file lists what was retrieved in this run (PubMed, abstract only), what it is, and what it is not. Nothing here is validated by this repository. No number below is a risk for a person. Tiers: L retrieved and cited (abstract only), X recalled and unretrieved.

## 1. Retrieved baselines by cancer
| Cancer | Retrieved source | What it is (from the abstract) | Fit as comparison baseline | Tier |
|---|---|---|---|---|
| prostate | PMID:40202133 (J Urol 2025, DOI:10.1097/JU.0000000000004437) | external validation in a multiethnic biopsy cohort (n=2115, outcome grade group 2 or above, 608 cases) of Stockholm3 against free/total PSA, PSA density, ERSPC-4, PBCG and PCPT v2 calculators; discrimination, graphical calibration and decision curves reported; the abstract reports AUC 0.82 for Stockholm3 against 0.72 to 0.78 for the others (free/total PSA 0.72, PSA density 0.76, ERSPC-4 0.77, PBCG 0.74, PCPT v2 0.78) | yes, for the biopsy-referral question; not an incidence model for unscreened men | L |
| prostate | PMID:33337340 (J Med Internet Res 2020, DOI:10.2196/16322) | validation of two calculator apps derived from ERSPC and PCPT in one Taiwanese tertiary centre (2012 to 2018), biopsy and prostatectomy outcomes | shows transport of calculators to another population is an open test; single centre | L |
| ovary | PMID:34844974 (J Med Genet 2022, DOI:10.1136/jmedgenet-2021-107904) | multifactorial epithelial tubo-ovarian risk model (pathogenic variants, polygenic score, risk factors, family history), European ancestry; abstract states 5-year risks well calibrated in quintiles in a partial independent validation | yes, as the multifactorial baseline | L |
| ovary, breast | PMID:40676226 (Br J Cancer 2025, DOI:10.1038/s41416-025-03117-y) | BOADICEA adapted with ethnicity-specific risk-factor distributions and incidences for UK groups; the abstract says average predicted risks are smaller in non-White groups and further prospective validation is required | yes, and an example of ancestry adaptation | L |
| stomach | PMID:35017181 (Cancer Prev Res 2022, DOI:10.1158/1940-6207.CAPR-21-0426) | systematic review of 12 general-population gastric cancer models; AUC 0.71 to 0.92 in external sets; all studies had a high risk-of-bias domain by PROBAST | review only: one source; no named model retrieved; card stays DESIGNED | L |
| oesophagus | PMID:29628770 (Clin Exp Gastroenterol 2018, DOI:10.2147/CEG.S158627) | external validation of a risk model for Barrett's oesophagus (95 cases, 636 population controls): AUROC 0.83, Brier 0.118 | baseline for the precursor, not for oesophageal cancer | L |
| oesophagus | PMID:30950101 (Aliment Pharmacol Ther 2019, DOI:10.1111/apt.15235) | external validation of a progression model for Barrett's oesophagus (1198 people, 54 progressors): AUROC 0.70 | baseline for progression in a surveyed precursor population | L |
| kidney, bladder | PMID:34844922 (Br J Gen Pract 2022, DOI:10.3399/BJGP.2021.0319) | review of 29 symptom-based models for undiagnosed bladder or kidney cancer; all included haematuria; 8 externally validated; all at high or unclear risk of bias | not an incidence baseline (prevalent disease in symptomatic people) | L |
| kidney | PMID:38200428 (BMC Genomics 2024, DOI:10.1186/s12864-024-09974-w) | Korean-specific polygenic model for renal cell carcinoma (31 variants), reported prediction rate 77.4% | ancestry-specific polygenic baseline; discrimination type not stated in the abstract | L |
| cervix | PMID:39926367 (Lancet Reg Health West Pac 2025, DOI:10.1016/j.lanwpc.2025.101480) | four machine-learning models on hrHPV genotyping for CIN2+ (about 600 000 women analysed), temporal and external sets, calibration and decision curves | triage-outcome baseline (CIN2+), not cancer incidence | L |
| lung | PMID:40356086 (Acta Oncol 2025, DOI:10.2340/1651-226X.2025.42529) | systematic review of 38 externally validated lung models; PLCOm2012 sensitive across populations; generalisability limited by population and system | review baseline for the lung card | L |
| endometrium | PMID:41257634 (BMC Cancer 2025, DOI:10.1186/s12885-025-15200-x) | review of 9 models; 5 externally validated; AUROC 0.64 to 0.77; calibration variable with some overestimation; mostly White or European development data | review baseline for the endometrium card | L |
| thyroid | none | the search returned dysfunction-in-pregnancy and survival models, not incidence models | gap | none |
| lymphoma | none | the search returned prognostic models after diagnosis (FLIPI24, PMID:41329901) | gap: prognostic, not incidence | none |
| bladder (incidence) | none | only the symptomatic-patient review above | gap | none |
| cervix (incidence), stomach (named models), all others | not retrieved | PCPT, ERSPC, PBCG, Gail, Tyrer-Cuzick, QCancer, PLCOm2012 as individual papers were not retrieved here; named only where a retrieved abstract names them | recalled, unretrieved | X |

## 2. Status of the nine formerly designed cards after this round
| Card | Status in updates | Reason |
|---|---|---|
| prostate | PRIOR | two retrieved prediction-model validation sources (PMID:40202133, PMID:33337340) recorded here |
| ovary | PRIOR | two retrieved models (PMID:34844974, PMID:40676226) recorded here |
| oesophagus | PRIOR | two retrieved precursor-model validations (PMID:29628770, PMID:30950101); the cancer-incidence model gap remains and is stated in the acceptance |
| kidney | PRIOR | two retrieved prediction sources, one symptom-based, one polygenic (PMID:34844922, PMID:38200428); weak, the acceptance says so |
| stomach, cervix, bladder | DESIGNED | one retrieved prediction source each; below the bar |
| thyroid, lymphoma | DESIGNED | no incidence model retrieved |

## 3. What a baseline comparison must show
1. The baseline is run on the same split, same outcome definition and same horizon as the candidate; a published model with a different outcome (for example CIN2+, prevalent disease, Barrett's oesophagus) is a reference point, not a baseline.
2. Recalibration of the published model to local incidence is reported separately from the model as published.
3. Discrimination, calibration slope, O/E and net benefit are reported for both, with intervals (`VALIDATION.md`).
4. Authors' reported figures from abstracts are not reused as repository results.

## 4. Retrieval gaps (next pass)
Individual papers for PCPT v2, ERSPC, PBCG, Gail, Tyrer-Cuzick, QCancer, PLCOm2012; an oesophageal adenocarcinoma incidence model; bladder and thyroid and lymphoma incidence models; multi-cancer joint risk; LMIC and ancestry-specific incidence for model calibration (registry sources GLOBOCAN, CI5, NORDCAN are candidate sources in `../intake/COHORTS.psv`).
