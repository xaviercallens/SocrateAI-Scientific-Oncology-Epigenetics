Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: melanoma (cutaneous melanoma)

Status target: PRIOR (sources retrieved, abstract-only). A repository fit exists on self-reported NHANES cancers (E24-b, C-049, tier C) and one of its safeguards failed for melanoma. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved, [X] unverified.

## 1. Cell of origin and organ
Melanocytes of the skin; cutaneous melanoma is the most dangerous skin tumour and accounts for 90% of skin cancer mortality [L, PMID:39700658, guideline abstract only]. Acral, mucosal and uveal melanoma are different diseases; the global attributable-fraction study adjusts for acral lentiginous melanoma as not UV-associated [L, PMID:40421619, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Four genomic classes based on the most prevalent significantly mutated genes: mutant BRAF, mutant RAS, mutant NF1, triple wild-type; KIT mutations and focal amplifications enriched in triple-WT; no significant survival correlation with genomic class in that cohort; an immune-enriched transcriptomic class associated with better survival [L, PMID:26091043, abstract only].
- BRAF is the most common somatic driver, then NRAS, then NF1; the BRAF and NRAS mutations are not C>T changes of the UV type [L, PMID:32346746, review abstract only].
- Germline: CDKN2A most common high-risk gene; CDK4, POT1, TERT and shelterin genes rare; pigmentation genes and telomere-length genes found by genome-wide association [L, PMID:32346746].
- Epigenetic programmes are recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| UV radiation, global 2022 | 267,353 of about 331,700 cases UV-attributable (95% UI 242,818 to 278,638); more than 95% in Australia/New Zealand, Northern Europe and North America; PAF 76.39% at ages 30-49 versus 86.13% at 70+; 57% of attributable cases in men | [L] PMID:40421619 (abstract only; model-based PAF against a minimally exposed reference cohort) |
| UV radiation, global 2012 | 168,000 cases, 75.7% of melanoma, 1.2% of all new cancers; 96% in Oceania | [L] PMID:29659012 (abstract only; same method family) |
| Sunbeds, intentional sun exposure | WHO classification of UV (sunbeds and sun) as carcinogenic to humans | [L] PMID:32346751 (review abstract only) |
| Phenotype | pale skin, freckles, red hair, sunburn, number of common and atypical naevi | [L] PMID:32346746, 32346751 |

Attributable fractions depend on the choice of reference population; the two studies differ in method and year, so they are not additive evidence.

## 4. Age and sex pattern, stage structure
- Incidence rose rapidly over 50 years; most common cancer in young adults and very high in the elderly; women higher at young ages and men higher after about age 40 [L, PMID:32346751, review abstract only]. Melanoma is about 30 times more common in White persons than in Black persons; persons with darker skin are often diagnosed later [L, PMID:37071089, abstract only].
- Survival is strongly related to tumour thickness [L, PMID:19609948, abstract only]. Staging follows AJCC 8th edition [L, PMID:39700658].
- Repository fit (self-report): men/women 1.33, risk to age 80 2.33% in that data set [C, results/organs_stem_cells_b_log.txt, C-049]. This is a US self-report figure, not a registry rate.

## 5. Subtypes that behave differently
UV-related cutaneous melanoma by genomic class (BRAF, RAS, NF1, triple-WT), acral and mucosal types, and childhood melanoma [L, PMID:28449284 listed in search, title only: "Paediatric melanoma"]. The immune-enriched tumour class predicts better outcome among patients with regional metastases [L, PMID:26091043].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of BRAF/NRAS-type activation in melanocytes (naevus formation) with UV-driven excess; phenotype and CDKN2A shift r by multiplicative factors | ASSUMPTION; the exposure classes are [L], the factor sizes are not retrieved |
| g (net growth) | growth of the initiated clone; repository fit g = 0.048 per year [0.048, 0.055] (ln2/g = 14.3 years (ln2/g of a composite net rate, not a division time; interval printed beside the point value; g is identifiable only within the stated interval, see C-068 and `layers/L1_general_biology/HYBRID_ML.md`), conversion 1.0e-09 | [C] description of one self-report data set (C-049); K4 safeguard failed for melanoma ("search failed", log-likelihood -1.39 for one more stage), so the two-stage fit is not stable for this organ |
| rho (conversion) | benign naevus or in-situ lesion to invasive melanoma; thin-lesion detection by skin examination matters | ASSUMPTION; thin melanomas rise with screening (OR 1.38 for thin invasive melanoma with whole-body examination) [L, PMID:19609948] |
| clearance | immune control; the Mendelian randomisation test in the repository (E46, C-066) found no evidence that genetically higher lymphocyte count lowers melanoma-type cancers relative to others: REFUTED (contrast +0.056) | [C] repository row C-066; this weakens a simple clearance assumption |
| lag | time from first UV exposure to cancer; sunscreen trial suggests effect within 10 years of stopping | [L] PMID:21135266 (small numbers: 11 versus 22 cases) |

## 7. Data that would fill the slot
Registry thickness-by-age-by-sex tables; cohort data on naevus counts and incident melanoma; UV dose histories; incidence by genomic class; detection-intensity time series (dermoscopy, screening) to separate r from detection.

## 8. What would refute the mapping
- If incidence falls in cohorts with high sun protection only for thin lesions while thick-melanoma incidence is unchanged, UV acts on detection or on early stages and not on r.
- If the BRAF/NRAS class proportions do not differ by anatomical site or UV exposure, the UV-to-r link per class is weak.
- A failed K4 safeguard already indicates that a larger model is not nested-better for self-reported melanoma; a registry fit with thickness strata is the test.

## 9. Repository links
results/organs_stem_cells_b_log.txt and C-049 (tier C; melanoma g 0.048, K4 failed for melanoma, S1 UNINFORMATIVE). C-066 (tier C; E46 Mendelian randomisation, REFUTED). docs/MODELE-BIOLOGIQUE.md, docs/IMMUNITE-FACTEURS.md.

## 10. Sources retrieved in this run
PMID:40421619, 29659012, 26091043, 32346746, 32346751, 37071089, 19609948, 21135266, 39700658, 28449284 (title only). All abstract-only reading.
