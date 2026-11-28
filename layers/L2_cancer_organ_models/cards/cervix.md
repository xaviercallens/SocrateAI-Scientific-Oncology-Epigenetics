Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: cervix (uterine cervical carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository.

## 1. Cell of origin and organ
Squamous and glandular epithelium at the cervical transformation zone. The transformation-zone origin is recalled, unretrieved [X].

## 2. Causal agent and programmes
- High-risk human papillomavirus (hrHPV) types are the main causal agent of cervical cancer [L, PMID:35709810, abstract only]. Precursors are graded CIN2, CIN3 and worse (CIN2+, CIN3+), the standard endpoints in screening studies [L, PMID:35709810, PMID:24302411].
- Viral oncoprotein action (E6, E7, p53 and RB inactivation) and host methylation of viral and host genes are recalled, unretrieved [X].
- Vaccine-covered types in the modelling consortium: 16, 18, 31, 33, 45, 52, 58 [L, PMID:32007141, abstract].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Quadrivalent HPV vaccination | cumulative incidence 47 versus 94 per 100,000 to age 31 (vaccinated versus not); adjusted IRR 0.12 (CI 0.00-0.34) if vaccinated before 17, 0.47 (0.27-0.75) at 17-30 | [L] PMID:32997908, Swedish registers, abstract only; observational, adjusted |
| Girls-only vaccination (model, 78 LMICs) | median incidence 19.8 to 2.1 per 100,000 women-years, 89.4% reduction, over a century | [L] PMID:32007141, model projection not an observation |
| Obesity, cervical cancer | listed as an obesity-associated site in an umbrella review | [L] PMID:37139871, abstract only |

An attributable fraction of HPV for cervical cancer is not stated in the retrieved abstracts; request below. Smoking and immunosuppression are recalled, unretrieved [X].

## 4. Age and sex pattern, stage structure
Female only. Screening ages in the modelling scenarios are 35 and 45 years [L, PMID:32007141]. Age-specific incidence and stage distribution for this repository: not retrieved. The disease has a long, observable precursor phase, so the registry curve mixes screening-removed and unscreened cohorts.

## 5. Subtypes that behave differently
Squamous versus adenocarcinoma, and HPV-negative cancers, are recalled, unretrieved [X]; adenocarcinoma is harder to detect by cytology (recalled, [X]). The model needs a histology split before fitting.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r | hazard of a persistent hrHPV infection that transforms an epithelial clone; proportional to infection prevalence | ASSUMPTION [X]; the infection-causes-cancer link is [L] |
| g | growth of the CIN clone | ASSUMPTION |
| rho | CIN3 to invasive conversion | ASSUMPTION |
| clearance | viral and immune clearance; the dominant fate of infections, so the pool at risk is the persistent subset | ASSUMPTION; consistent with the vaccine data only in direction |
| lag | years from infection to invasion; screening detection (CIN removal) truncates it | structural |
| intervention terms | vaccination removes r for covered types; screening removes clones at CIN stage | structural, directly testable with PMID:32997908 and PMID:32007141 |

## 7. Data that would fill the slot
Registry incidence by age, histology and stage, by birth cohort and vaccination status; hrHPV prevalence by age; CIN2+ and CIN3+ detection by age in organised programmes; attributable fractions of HPV types.

## 8. What would refute the mapping
- If incidence in vaccinated birth cohorts falls less than the covered-type share of cancers predicts, r is not driven only by those types.
- If cancer incidence after a negative hrHPV test does not stay low for several years, the persistence-gated mapping fails (the mRNA versus DNA meta-analysis reports heterogeneous follow-up detection of CIN3+ at 4-7 years, PMID:35709810).

## 9. Repository links
No fit or doc. Colorectal reference fit: C-085 (tier C), not transferable. This is the cancer with the clearest causal infection, so it is the best test of whether layer 1 needs an infection-driven r.

## 10. Sources retrieved in this run
PMID:32997908, 32007141, 35709810, 24302411, 37139871, 28125861. All abstract-only reading.
