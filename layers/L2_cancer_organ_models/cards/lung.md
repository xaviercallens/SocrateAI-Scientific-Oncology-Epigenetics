Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: lung (lung carcinoma, mainly adenocarcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No lung-specific fit exists in this repository. Tiers: [C] computed and audited, [L] cited and retrieved in this run (abstract only), [X] recalled, unretrieved.

## 1. Cell of origin and organ
Epithelium of the bronchi and alveoli. Adenocarcinoma, squamous and small-cell carcinoma arise from different epithelial compartments; the cell-of-origin assignments are recalled, unretrieved [X]. The retrieved genomic work concerns adenocarcinoma only.

## 2. Drivers and programmes
| Item | Figure | Tier and source |
|---|---|---|
| Lung adenocarcinoma, 230 resected tumours | mean 8.9 mutations per megabase; 18 significantly mutated genes; RIT1 activating and MGA loss-of-function mutations; NF1, MET, ERBB2 and RIT1 aberrations in 13%, enriched where no other oncogene was active; MET exon 14 skipping in 4%; EGFR mutations more frequent in women, RBM10 in men | [L] PMID:25079552 |
| Lung cancer in never smokers (about 25% of lung cancers), 871 genomes | KRAS mutations 3.8 times more common in North America and Europe than in East Asia; EGFR and TP53 mutations more common in East Asia; signature SBS40a enriched in EGFR-mutant tumours; second-hand smoke not linked to driver mutations or signatures | [L] PMID:40604281 |
| Air pollution in never smokers | regions with high pollution: more TP53 mutations, shorter telomeres, 3.9-fold higher SBS4 (a tobacco-linked signature), 76% higher clock-like SBS5; dose-response with pollution level | [L] PMID:40604281 |

Epigenetic programmes (promoter hypermethylation, chromatin regulators) are not in the retrieved abstracts beyond the methylation platform listed in PMID:25079552; recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Cigarette smoking, all cancers, United States 2014 | 19.0% of cases (298,970) and 28.8% of deaths (169,180); lung cancer has the largest attributable numbers: 184,970 cases and 132,960 deaths | [L] PMID:29160902, abstract only; lung-specific percentage not in the abstract |
| Smoking cessation (Korea) | lung HR 0.58 (0.53-0.62) for complete quitters against continuing smokers; the abstract states for all cancer sites together that risk was slightly higher than for continued smoking for 10 years after quitting, then fell to half after 15 or more years, and that lung risk fell about 3 years earlier than other sites with a larger relative reduction (the 10-year excess is an all-site statement, not a lung one; competing explanations are reverse causation and sick-quitter selection, not tested in the abstract; do not use the all-site excess as a lung decay target); quitting before 50: HR 0.43 (0.35-0.53), at 50 or later 0.61 (0.56-0.66) | [L] PMID:38319658, observational, abstract only |
| Smoking and lung cancer, genetic evidence | smoking to lung, IVW effect +0.176 (SE 0.054), a known-answer check passed | [C] C-066 |
| Air pollution, second-hand smoke, radon, occupational agents | pollution effect on mutations in never smokers [L] above; radon and occupational agents recalled, unretrieved | [X] |

## 4. Age, sex and stage pattern
- United States 2020: 228,820 diagnoses and 135,720 deaths; overall 5-year survival 20.5%; early-stage disease has a better prognosis [L] PMID:33687470, abstract only.
- Sex pattern: EGFR mutation more frequent in women, RBM10 in men [L] PMID:25079552. Incidence by age and sex and the stage distribution: not retrieved; request below.
- The registry curve mixes exposure history (cohort smoking prevalence) with age; a single age curve per cohort is not a biological constant.

## 5. Subtypes that behave differently
Adenocarcinoma versus squamous versus small-cell; EGFR-, KRAS-, ALK-driven adenocarcinoma; never-smoker versus smoker disease [L] PMID:40604281, PMID:25079552. A histology and driver split is required before any fit.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of first transforming change; in smokers driven by tobacco mutagenesis; in never smokers by endogenous and pollution signatures | ASSUMPTION; the mutational evidence is [L] |
| g (net growth) | clonal expansion of an initiated lineage; in the repository's all-cancer fit tobacco acts on g while smoking (a log factor 0.219, about 1.25), then decays | [C] for all cancers mixed, results/zero_fix/cell_level_model_log.txt (E17, E21); not lung-specific |
| rho (conversion) | rate of conversion to invasive disease | ASSUMPTION; no lung data |
| clearance | removal of initiated clones after quitting; the excess risk falls with years since quitting [L] PMID:38319658 | the repository tried clone-removal readings of this and none passed all held-out targets (C-071) |
| lag | years from conversion to diagnosis; screening by CT shortens it | ASSUMPTION |

## 7. Data that would fill the slot
Age-, sex-, histology- and stage-specific registry incidence by birth cohort; smoking history (intensity, duration, years since quitting) linked to incident lung cancer by histology; never-smoker incidence with pollution and radon exposure; driver status by age.

## 8. What would refute the mapping
- If the excess incidence after stopping smoking does not decay along a single clearance rate that also reproduces the published half-lives, the one-pool clearance reading fails; in this repository it already failed on held-out targets (C-071).
- If never-smoker incidence in a pollution gradient shows no dose-response, the r reading for pollution fails (PMID:40604281 reports a dose-response on mutations, not on incidence).
- If a histology-split fit is no better than one fit for all lung cancers, the split adds nothing at registry level.

## 9. Repository links
No lung fit or doc. Related: program/CLAIMS.psv C-071 (G-T7, smoking-excess decay), C-066 (Mendelian randomisation, lung null for lymphocyte count), C-038 and C-041 (smoking effect on g in the all-cancer cell model); cellmodel/tissues.json entry all_cancer_death_us_adults; docs/litterature-par-cancer/ (no lung file).

## 10. Sources retrieved in this run
PMID:25079552, 40604281, 29160902, 38319658, 33687470. Abstract-only reading.
