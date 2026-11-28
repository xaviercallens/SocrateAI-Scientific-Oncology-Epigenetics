Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: kidney (renal cell carcinoma, RCC)

Status target: PRIOR (sources retrieved, abstract-only). No registry-level fit exists in this repository for kidney (the NHANES organ table of E24-b does not list it). Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved, [X] unverified.

## 1. Cell of origin and organ
- RCC is cancer of the renal epithelium and makes up more than 90% of kidney cancers; more than 10 histological and molecular subtypes exist, and clear cell RCC (ccRCC) is the most common and accounts for most cancer-related deaths [L, PMID:28276433, review abstract only].
- Clear cell RCC "occurs frequently due to mutations in the VHL gene" [L, PMID:35819037, review abstract only].
- Finer cell-of-origin statements (proximal tubule for ccRCC) are recalled, unretrieved [X].

## 2. Drivers and epigenetic programmes (generic)
- Somatic VHL mutation in ccRCC [L, PMID:28276433]. Recent genomic work found mutations in epigenetic regulatory genes and marked intra-tumour heterogeneity [L, PMID:28276433, abstract names no gene]. Which genes (chromatin remodelling and histone modifiers) is recalled, unretrieved [X].
- Germline predisposition: pathogenic variants in VHL, ELOC, TSC1/2, MET, FLCN, PRDM10, SDHA/B/C/D, MITF, CDC73, FH, PTEN, BAP1, SMARCB1, CHEK2, MUTYH, BRCA2, ATM and APC predispose to renal cancer [L, PMID:40750496, abstract only].
- Repository link on an epigenetic programme in a kidney line: SETD2 knockout in 786-O cells, recovery of gene-body methylation after one decitabine pulse is small (R39 median 0.100 EV, 0.316 KO). Ledger row C-020 (tier C). It is one cell line and not a model of the organ.

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Smoking, obesity, hypertension, chronic kidney disease | "established risk factors"; smoking, obesity and hypertension most strongly associated | [L] PMID:30243799, 36100483 (review abstracts) |
| Insulin resistance or diabetes, lack of exercise, environmental exposure | listed as modifiable risk factors | [L] PMID:40750496 (abstract only) |
| Occupational exposure to harmful substances | listed as a major risk factor | [L] PMID:38341277 (review abstract only) |
| Attributable fractions | not stated in the retrieved abstracts | none retrieved; data request below |

## 4. Age and sex pattern, stage structure
- More common in men than in women [L, PMID:35819037].
- 2022: 434,840 cases and 155,953 deaths worldwide; projected 745,791 cases (+72%) and 304,861 deaths (+96%) in 2050 on population growth and ageing alone [L, PMID:40750496, abstract only].
- 5-year overall survival from 40% to 75% by geographic area [L, PMID:40750496]. Mortality 30-40% [L, PMID:35819037].
- Incidence rose while mortality levelled off [L, PMID:36100483]. More imaging has led to incidental diagnoses [L, PMID:30243799; PMID:35819037]. Overdiagnosis of kidney cancer is suggested by observational data [L, PMID:20413742, abstract only].
- Higher late-stage share and mortality in low- and middle-income countries [L, PMID:38341277].
- Age-specific rates and stage distribution for this repository: not retrieved.

## 5. Subtypes that behave differently
ccRCC (VHL, most deaths) versus papillary, chromophobe and the rarer hereditary-syndrome forms [L, PMID:28276433]. A single model for "kidney" mixes subtypes with different drivers and ageing curves; histology must be a stratum.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate at which a tubular epithelial cell loses VHL function (two hits in sporadic ccRCC; one germline hit in VHL disease) | ASSUMPTION [X]; the two-hit reading is recalled, unretrieved |
| g (net growth) | net growth of a VHL-null clone; likely very slow in small renal masses | ASSUMPTION; no growth-rate data retrieved |
| rho (conversion) | clone to clinically detectable tumour, confounded by imaging detection | ASSUMPTION; detection factor needed as in E24-b (C-049) |
| clearance | immune clearance; ccRCC is immune-responsive in treatment but its role in initiation is not sourced | see l1_immune_layer |
| lag | time from clone to detection; imaging changed the detection date | ASSUMPTION |
| Hypertension, obesity, CKD | modifiers of r or of the microenvironment (l1_microenvironment_ageing, EMPTY) | ASSUMPTION [X] |

The part with a source is the existence of the VHL, germline and exposure classes. Every numeric parameter is an assumption.

## 7. Data that would fill the slot
Registry incidence by age, sex, histology and stage with imaging-era strata; incidentally detected versus symptomatic fraction; germline carrier frequencies and age at diagnosis in VHL disease; attributable fractions for smoking, obesity and hypertension by sex; growth rates of observed small renal masses.

## 8. What would refute the mapping
- If age-incidence of ccRCC in non-carriers does not bend as a two-hit process predicts relative to carriers, the VHL-as-r reading is wrong.
- If the incidence rise is explained by an imaging-detection factor alone (flat mortality), the model needs no change in r, only in detection.
- If obesity and hypertension act on g (stage shift) rather than r (incidence of small tumours), the modifier assignment is wrong.

## 9. Repository links
C-020 (tier C, SETD2 kidney line, epigenetic recovery). General: docs/MODELE-BIOLOGIQUE.md, docs/TRAITEMENTS-PAR-CANCER.md. No kidney incidence fit.

## 10. Sources retrieved in this run
PMID:28276433, 35819037, 30243799, 36100483, 40750496, 38341277, 20413742. All abstract-only reading.
