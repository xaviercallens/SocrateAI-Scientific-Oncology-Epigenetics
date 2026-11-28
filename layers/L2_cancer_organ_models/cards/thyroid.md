Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: thyroid (differentiated thyroid cancer, mainly papillary)

Status target: PRIOR (sources retrieved, abstract-only). A repository fit exists on self-reported NHANES cancers (E24-b, C-049, tier C) and is described below with its limits. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved, [X] unverified.

## 1. Cell of origin and organ
- Follicular cell-derived cancers (papillary, follicular, poorly differentiated, anaplastic) are named in the TERT review [L, PMID:26733501, abstract only]. Papillary thyroid cancer (PTC) is the most common type [L, PMID:41214809, abstract only].
- Thyroid nodules are common (up to 65% of the general population on imaging); about 10% harbour a clinically significant cancer [L, PMID:29509871, review abstract only]. 10-15% are malignant [L, PMID:35752200].
- Medullary thyroid cancer (C-cell origin) is recalled, unretrieved [X]; it is out of scope of this card.

## 2. Drivers and epigenetic programmes (generic)
- BRAF V600E and RAS mutations are named as markers [L, PMID:26733501, abstract only]. TERT promoter mutations (C228T, C250T): average prevalence 0% in benign tumours, 11.3% in PTC, 17.1% in follicular, 43.2% in poorly differentiated and 40.1% in anaplastic thyroid cancer; coexisting BRAF V600E and TERT mutations have a synergistic association with recurrence and mortality [L, PMID:26733501, abstract only; pooled prevalence figures from a review, not a single cohort].
- Epigenetic programmes (promoter methylation of tumour suppressors, differentiation loss) are recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Childhood external radiation | causal link; relative risk rises with dose, no significant departure from linearity below 0.10 Gy (pooled 12 studies, 1,070 thyroid cancers, 5.3 million person-years); ERR per Gy higher at younger age at exposure, elevated 50 years or more after exposure | [L] PMID:27128740 (abstract only) |
| Low-dose childhood radiation | linear dose response below 0.2 Gy and below 0.1 Gy in 9 pooled cohorts (252 irradiated cases); threshold estimates 0.0 to 0.03 Gy, upper bound 0.04 Gy | [L] PMID:28323979 (abstract only) |
| Obesity and environmental exposures | listed as risk factors; few modifiable factors established | [L] PMID:27418023, 40903496 (review abstracts) |
| Attributable fractions | not stated in the retrieved abstracts | none retrieved |

## 4. Age and sex pattern, stage structure
- Incidence rose sharply since the 1980s while mortality stayed stable; much of the rise is attributed to overdiagnosis of small indolent papillary cancers through imaging, especially neck ultrasound; a smaller rise in advanced-stage incidence also occurred [L, PMID:40903496, review abstract only]. Korean screening "epidemic" and worldwide impact of overdiagnosis are the subject of PMID:25372084 and PMID:27532827 (no abstract available in PubMed; titles only, not used for any figure).
- Sex: in the NHANES self-report fit, men/women ratio 0.37 (below 1: women higher), 77 cancers in 43,736 adults [C, results/organs_stem_cells_b_log.txt, C-049].
- Age-specific rates and stage distribution for this repository: not retrieved from a registry.

## 5. Subtypes that behave differently
Low-risk papillary microcarcinoma (indolent, large reservoir) versus BRAF/TERT co-mutated, poorly differentiated or anaplastic disease [L, PMID:26733501]. The reservoir of small cancers is the key modelling object: an overdiagnosis-aware model needs a non-progressing class.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of BRAF/RAS-class initiation in follicular cells; radiation adds an excess proportional to dose and falling with age at exposure | ASSUMPTION; dose-response is [L], the mechanism link is [X] |
| g (net growth) | net growth of an initiated clone; repository fit g = 0.011 per year [0.003, 0.057] (ln2/g = 63.1 years (ln2/g of a composite net rate, not a division time; interval printed beside the point value; g is identifiable only within the stated interval, see C-068 and `layers/L1_general_biology/HYBRID_ML.md`), conversion 3.2e-04 | [C] description of one self-report data set (C-049); the interval is wide and not a measured cell property |
| rho (conversion) | clone to clinically detected cancer, dominated by detection (ultrasound) | ASSUMPTION; model needs a detection factor and a non-progressing class |
| clearance | not sourced | see l1_immune_layer |
| lag | years from childhood exposure to cancer, still elevated after 50 years | [L] PMID:27128740 |

The repository fit uses a model without a non-progressing class; with the overdiagnosis evidence above, its g is likely to describe detection history as much as biology. This is a hypothesis, not a result.

## 7. Data that would fill the slot
Registry incidence by age, sex, size and stage before and after ultrasound adoption; autopsy prevalence of occult papillary cancers; active-surveillance cohorts with growth rates; dose-stratified incidence in radiation cohorts; BRAF/TERT status by stage.

## 8. What would refute the mapping
- If incidence of cancers over 4 cm and mortality are flat while small-cancer incidence rises, then r is unchanged and the rise is detection; a model that raises r to match the rise is refuted.
- If a fitted g near zero persists in a cohort with uniform imaging, the non-progressing class is not required.
- If the excess risk after radiation vanishes by 30 years, the lag reading is wrong; the retrieved pooled analysis reports it persisting beyond 45 to 50 years.

## 9. Repository links
results/organs_stem_cells_b_log.txt and C-049 (tier C; E24-b fit, thyroid g 0.011 per year, men/women 0.37; set-aside rule did not apply to thyroid; K4 safeguard failed only for melanoma). program/CLAIMS.psv C-048 (E24, UNINFORMATIVE). General: docs/MODELE-BIOLOGIQUE.md.

## 10. Sources retrieved in this run
PMID:40903496, 27418023, 29509871, 35752200, 26733501, 27128740, 28323979, 41214809, 25372084 (title only), 27532827 (title only). All abstract-only reading.
