Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: breast (breast carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No breast-specific fit exists in this repository; an organ-by-organ read-out that includes breast is linked below with its tier. Tiers: [C] computed and audited, [L] cited and retrieved in this run (abstract only), [X] recalled, unretrieved.

## 1. Cell of origin and organ
Epithelium of the mammary ducts and lobules. Luminal and basal lineages and a progenitor origin of basal-like tumours are recalled, unretrieved [X]. Breast cancer also occurs in men (rare, recalled [X]); the cards in layers 4 to 6 address women unless stated.

## 2. Drivers and programmes
| Item | Figure | Tier and source |
|---|---|---|
| Molecular classes, primary tumours | four main classes from five platforms (copy number, methylation, exome, mRNA, microRNA, protein); only TP53, PIK3CA and GATA3 mutated in more than 10% of all breast cancers; GATA3, PIK3CA and MAP3K1 mutations enriched in luminal A; HER2-enriched tumours carry a HER2 and EGFR signalling signature | [L] PMID:23000897, abstract only |
| Basal-like and ovarian | basal-like tumours share many molecular features with high-grade serous ovarian tumours | [L] PMID:23000897 |
| Epigenetic layer | DNA methylation is one of the integrated platforms; the paper states the four subtypes arise from different sets of genetic and epigenetic abnormalities | [L] PMID:23000897 |
| Hormone receptor status as a functional split | tamoxifen prevention lowered ER-positive invasive cancer (HR 0.66, 0.54-0.81) and did not change ER-negative invasive cancer (HR 1.05, 0.71-1.57) | [L] PMID:25497694 |
| Inherited high-penetrance variants | BRCA1 and BRCA2 pathogenic variant carriers form a defined high-risk group in the risk-model literature | [L] PMID:38834293 (as a cohort definition) |

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Alcohol, reproductive pattern (parity, age at first birth), hormone therapy, body mass index, inactivity | in a Danish pooled cohort (33,562 women aged 50-70) the excess breast cancer in higher-educated women was partly accounted for by alcohol (26%, 95% CI 14-69), age at first birth (32%), parity (19%) and hormone therapy (10%); this is a mediation decomposition of a social difference, not an attributable fraction of breast cancer | [L] PMID:24205296, abstract only |
| All evaluated modifiable factors, United States 2014 | 42.0% of all cancers; the breast-specific fraction is not in the abstract | [L] PMID:29160902, request below |
| Genetic lymphocyte count (Mendelian randomisation) | breast OR 0.93 (0.86-1.00) per SD, read-out of a refuted contrast | [C] C-066 |

Hormonal, reproductive and mammographic-density risk factors are recalled, unretrieved beyond the items above [X].

## 4. Age, sex and stage pattern
Female predominance; screening statements start at age 40 [L] PMID:38687503. Age-specific incidence by hormone-receptor subtype and stage distribution: not retrieved; request below. Screening alters the stage distribution; the independent UK review and the Cochrane review state that data on stage shift are limited and contested [L] PMID:23117178, PMID:23737396.

## 5. Subtypes that behave differently
Luminal A and B, HER2-enriched and basal-like (expression subtypes) and receptor-defined groups differ in mutations, signalling and therapy response [L] PMID:23000897. They also differ in prevention response (ER-positive only, PMID:25497694) and adjuvant tamoxifen response (ER-positive only [L] PMID:21802721, patient-level meta-analysis; treatment belongs to layer 3).

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of first transforming change in mammary epithelium; scaled by hormonal exposure and reproductive history | ASSUMPTION [X] |
| g (net growth) | clonal expansion; receptor-defined subtypes would have different g | ASSUMPTION; no breast g fitted |
| rho (conversion) | in situ to invasive conversion | ASSUMPTION |
| clearance | immune and screening removal | ASSUMPTION |
| lag | time from conversion to detection, shortened by mammography | structural |

An extra stage retained for breast in the organ-by-organ read-out (E24, +11.62 likelihood-ratio units) came from a run whose safeguard K2 failed and was declared UNINFORMATIVE [C] C-048; after the fact, not registered, the extra stage for prostate and breast disappeared when conversion was left free (docs/MODELE-BIOLOGIQUE.md). Treat it as no evidence for a breast-specific stage structure.

## 7. Data that would fill the slot
Age-, receptor-subtype- and stage-specific registry incidence by birth cohort; reproductive and hormonal histories in cohorts with incident cases by subtype; per-factor attributable fractions by subtype and menopausal status.

## 8. What would refute the mapping
- If subtype-specific incidence by age does not separate into curves with different g or r (for example ER-positive rising with age, triple-negative peaking earlier), the shared two-stage engine is too coarse for breast.
- If the fit needs a free conversion rate or a separate stage to match registry curves (as the unregistered after-the-fact observation in docs/MODELE-BIOLOGIQUE.md suggests), a single r, g, rho triple is not identified from incidence alone.

## 9. Repository links
program/CLAIMS.psv C-048 (organ-by-organ read-out, UNINFORMATIVE) and C-066 (Mendelian randomisation); sim/organs_stem_cells.py; results/organs_stem_cells_log.txt; docs/MODELE-BIOLOGIQUE.md; docs/litterature-par-cancer/conventionnels.md section 1 (breast treatments); docs/TRAITEMENTS-PAR-CANCER.md.

## 10. Sources retrieved in this run
PMID:23000897, 25497694, 21802721, 38834293, 24205296, 29160902, 38687503, 23117178, 23737396. Abstract-only reading.
