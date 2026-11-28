Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: prostate (prostatic adenocarcinoma)

Status target: PRIOR (sources retrieved, abstract-only). A self-reported-diagnosis cell-model fit exists in this repository (tier C, not a registry fit). Tiers: [C] computed and audited, [L] cited and retrieved in this run (abstract only), [X] recalled, unretrieved.

## 1. Cell of origin and organ
Prostate gland epithelium (luminal and basal compartments); the precise cell of origin is recalled, unretrieved [X]. Male organ; incidence is shaped by androgen signalling (recalled [X]) and by detection with the prostate-specific antigen (PSA) test.

## 2. Drivers and programmes
| Item | Figure | Tier and source |
|---|---|---|
| Molecular taxonomy, 333 primary carcinomas | 74% fall in one of seven subtypes defined by gene fusions (ERG, ETV1, ETV4, FLI1) or mutations (SPOP, FOXA1, IDH1) | [L] PMID:26544944, abstract only |
| Epigenetic heterogeneity | substantial; an IDH1-mutant subset has a methylator phenotype | [L] PMID:26544944 |
| Androgen receptor activity | varies widely by subtype; SPOP- and FOXA1-mutant tumours have the highest AR-induced transcripts | [L] PMID:26544944 |
| Actionable and repair lesions | 25% with a PI3K or MAPK pathway lesion; DNA-repair genes inactivated in 19% | [L] PMID:26544944 |

## 3. Exposures and attributable fractions
Retrieved material gives no attributable fraction for prostate cancer. The all-cancer analysis of PMID:29160902 (US 2014) is not site-specific in its abstract [L]. Established non-modifiable risks (age, family history, ancestry) are quantified in this repository on self-reported diagnoses:
| Factor | Figure | Tier and source |
|---|---|---|
| Prostate cancer in a male relative | rate x 1.79, likelihood ratio 10.48 | [C] C-040 |
| Ethnic group (survey record), against non-Hispanic white | Mexican American x 0.47, other Hispanic x 0.77, non-Hispanic Black x 1.87, other x 0.67 (likelihood ratio 84.17); these reflect care, screening and exposures as much as biology | [C] C-040 |
| Genetic lymphocyte count (Mendelian randomisation) | prostate OR 1.01 per SD, read-out | [C] C-066 |
Modifiable factors (body weight, diet, smoking, inflammation, finasteride exposure) are recalled, unretrieved except the finasteride trial in layer 6 [X].

## 4. Age, sex and stage pattern
Male only. A multi-ancestry polygenic score study reports that its odds ratios fall with age (top decile, European ancestry: 7.11 at 55 or under, 4.26 at 55-60, 2.79 at over 70) and that men in the top decile reach 5% absolute risk about 10 years earlier than men in the middle category [L] PMID:35801699. Registry age-specific incidence and stage distribution: not retrieved. In this repository the detection factor from 1990 is large (M = 5.23, C-040), a sign that incidence curves are dominated by PSA testing; the model reproduces the 2007-2014 diagnoses at the ratio 1.054 (0.941-1.153) [C] C-040.

## 5. Subtypes that behave differently
The seven molecular subtypes above [L]; aggressive versus indolent disease is clinically central. A polygenic score did not discriminate aggressive from non-aggressive cancer [L] PMID:35801699. Gleason grade and grade groups are recalled, unretrieved [X].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of first transforming change in prostate epithelium | fitted in a self-report cell model: r 0.0101 (cellmodel/tissues.json, prostate_diagnosis_us_men) [C] C-040; biological reading ASSUMPTION |
| g (net growth) | net clonal growth | 0.221 per year in the same fit [C] C-040; 0.129 in the organ-by-organ run that failed its safeguard (registered range 0.18-0.27) [C] C-048, UNINFORMATIVE; blood-clone growth measured at 0.040-0.069 per year is a different tissue [C] C-042 |
| rho (conversion) | conversion to clinically detected disease | 8.63e-08 in the same fit [C] C-040 |
| clearance | none modelled; active surveillance removes no clones | structural gap |
| lag | years from conversion to diagnosis, set at 5.0 in the fit | fixed assumption; screening era modelled as a multiplier from 1990 |

Source and limits of the fit: NHANES 1999-2006, 20,302 men and 627 self-told cancers, fitted on 9,196 men (285 cancers, 19 diagnosed before 1990) [C] C-040. The detection factor mixes screening with survival and is not a measure of screening (disclosed in C-040). Not a registry fit and not a stage-specific fit.

## 7. Data that would fill the slot
Registry age-specific incidence by grade group and stage, by calendar year (to separate PSA era from biology); screening and biopsy histories; autopsy prevalence by age; family and ancestry strata.

## 8. What would refute the mapping
- If incidence in cohorts with little PSA testing does not follow a single (r, g, rho) curve with the era multiplier set to 1, the era term hides something other than detection.
- If the fitted g stays far from values measured in other tissues in clonal-growth data, it describes the data set, not a cell property (C-042 gap).
- If an extra stage or a free conversion is needed again, as the unregistered after-the-fact observation in docs/MODELE-BIOLOGIQUE.md suggests, the three-parameter engine is not identified.

## 9. Repository links
program/CLAIMS.psv C-040 (prostate cell model, E20), C-042, C-048, C-066, X-004 (prostate positive control, uninformative); results/zero_fix/cell_leads_model_log.txt; results/cell_prostate_b1_check_log.txt; results/cell_weight_prostate_log.txt; results/prostate_positive_control_log.txt; cellmodel/tissues.json; docs/litterature-par-cancer/conventionnels.md section 2 (treatments, layer 3).

## 10. Sources retrieved in this run
PMID:26544944, 35801699, 29160902. Abstract-only reading. Fewer than other cancers in this card set for layer 2: the repository fit is the main material.
