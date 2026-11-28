Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: head and neck (squamous cell carcinoma of oral cavity, pharynx and larynx)

Status target: PRIOR (sources retrieved, abstract-only). A repository fit exists for the NHANES category "mouth with larynx" (E24-b, C-049, tier C), which is a proxy and not the same grouping. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved, [X] unverified.

## 1. Cell of origin and organ
Most head and neck cancers derive from the mucosal epithelium of the oral cavity, pharynx and larynx and are called head and neck squamous cell carcinoma (HNSCC) [L, PMID:33243986, review abstract only]. Histological progression from atypia through dysplasia to invasive cancer exists, but most patients are diagnosed at late stage without a clinically evident premalignant lesion [L, PMID:33243986]. Nasopharynx, salivary gland and thyroid are not covered here.

## 2. Drivers and epigenetic programmes (generic)
- Two aetiological classes: HPV-negative (oral cavity and larynx, tobacco and alcohol) and HPV-positive (oropharynx, mainly HPV-16) [L, PMID:33243986; PMID:37711747, review abstract only].
- HPV oncoproteins E6 and E7 impair growth regulatory pathways; persistent infection can progress to transforming infection, then cancer after slow accumulation of host mutations; which lesions progress is unclear [L, PMID:27905473, review abstract only].
- Tumour microenvironment and EGFR-related programmes are named in PMID:37711747 and PMID:36076232 (title only for the latter). TP53, CDKN2A, PIK3CA and methylation programmes are recalled, unretrieved [X].
- HLA allele and haplotype frequencies differ in HPV-driven HNSCC and relate to outcome (94 patients, single centre) [L, PMID:38192630, abstract only; small study].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Tobacco and alcohol | leading risk factors; attributable fraction not stated in the retrieved abstracts | [L] PMID:42141200, 33243986 |
| HPV infection | increasing share of oropharyngeal cancer; now the leading HPV-related cancer in the United States | [L] PMID:34312276, 38760499 (review abstracts) |
| Poor oral hygiene (pooled 8,925 cases, 12,527 controls, 13 studies, adjusted for tobacco and alcohol) | OR 0.78 for fewer than 5 missing teeth, 0.82 annual dentist visit, 0.83 daily brushing; PAF 8.9% (95% CI 3.3 to 14) for oral cavity cancer for 2 or fewer of 5 good-hygiene indicators | [L] PMID:27234641 (abstract only; case-control, residual confounding possible) |
| Smoking cessation | RR 0.40 (95% CI 0.35 to 0.46) former versus current smokers; RR per 10 years of quitting 0.47 (0.43 to 0.52) | [L] PMID:39122405 (abstract only; 65 studies, 60 case-control) |

## 4. Age and sex pattern, stage structure
- Repository proxy (self-report, "mouth with larynx"): men/women 4.47, 52 cancers in 43,739 adults, risk to age 80 0.30% [C, results/organs_stem_cells_b_log.txt, C-049]. The grouping is the table's own label and it is not known whether pharynx is included.
- Oral cancer is increasing in young men and women in some settings and is often diagnosed at late stage [L, PMID:34036828, review abstract only].
- HPV-associated oropharyngeal cancer: in 7,654 patients with p16 and HPV data, 74.7% were male; 5-year overall survival 81.1% for p16+/HPV+, 40.4% for p16-/HPV-, 53.2% for p16-/HPV+ and 54.7% for p16+/HPV-; 10.9% of p16-positive cases were HPV-negative, more often outside the tonsil and base of tongue [L, PMID:36796393, abstract only].
- Staging: AJCC/UICC 2017 incorporates HPV information [L, PMID:33243986].

## 5. Subtypes that behave differently
HPV-positive versus HPV-negative oropharynx (different epidemiology, prognosis, treatment and prevention [L, PMID:34312276]), oral cavity versus larynx versus hypopharynx. p16 and HPV discordance is itself a subtype with intermediate prognosis [L, PMID:36796393]. A single HNSCC model mixes at least two aetiologies with different age patterns.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | field cancerisation by tobacco and alcohol (cumulative exposure multiplies r); in HPV-positive disease, rate of persistent-infection transformation | ASSUMPTION; exposure classes [L], functional form [X] |
| g (net growth) | growth of an initiated clone; proxy fit g = 0.151 per year [0.107, 0.247] (ln2/g = 4.6 years (ln2/g of a composite net rate, not a division time; interval printed beside the point value; g is identifiable only within the stated interval, see C-068 and `layers/L1_general_biology/HYBRID_ML.md`; one point value from 52 self-reported cancers, no identifiability statement), conversion 3.2e-05 | [C] description of one self-report data set with 52 cancers (C-049); not tissue-specific to head and neck |
| rho (conversion) | dysplasia to invasive cancer; most cases lack a recognised antecedent lesion | ASSUMPTION [L for the absence of a visible lesion] |
| clearance | HPV is controlled immunologically in most infections (clearance within 2 years) [L, PMID:27905473]; for the clone, see l1_immune_layer | partly sourced |
| lag | years of exposure before cancer; risk falls after quitting (RR 0.47 per 10 years) | [L] PMID:39122405; suggests promotion or a reversible component, an ASSUMPTION |

## 7. Data that would fill the slot
Registry incidence by subsite, age, sex and HPV status; cohort data with pack-years, alcohol and oral hygiene; HPV serology and oral HPV prevalence by birth cohort; stage at diagnosis by subsite.

## 8. What would refute the mapping
- If the rate fall after quitting is not seen in cohort data with exposure histories, the reversible-promotion reading of tobacco is wrong.
- If HPV-positive incidence by birth cohort does not track oral HPV prevalence, the persistent-infection reading of r is incomplete.
- If subsite-specific age curves are indistinguishable between HPV-positive and HPV-negative cancers, one clone model suffices and the split adds nothing.

## 9. Repository links
results/organs_stem_cells_b_log.txt and C-049 (tier C; "mouth with larynx" proxy, K1 REFUTED, K2 UNINFORMATIVE over the organ set). docs/MODELE-BIOLOGIQUE.md. Smoking-related terms in the cell model: tissues.json all_cancer_death_us_adults (smoking_log_effect 0.219, tier fitted, all cancers mixed).

## 10. Sources retrieved in this run
PMID:33243986, 37711747, 27905473, 38192630, 42141200, 34312276, 38760499, 27234641, 39122405, 36796393, 34036828, 36076232 (title only). All abstract-only reading.
