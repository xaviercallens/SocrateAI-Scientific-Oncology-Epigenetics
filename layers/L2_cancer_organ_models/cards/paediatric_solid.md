Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: paediatric solid tumours (neuroblastoma, Wilms tumour, retinoblastoma)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository. Tiers: [L] cited and retrieved in this run, [X] unverified or recalled, [C] computed. Sister cards: layers/L2_cancer_organ_models/cards/paediatric_leukaemia_cns.md, layers/L2_cancer_organ_models/cards/aya_strata.md.

## 0. Why the adult model does not carry over
Cell model C2 and the NHANES sample start at adult ages (the E24 run followed people from age 20, C-048 in program/CLAIMS.psv). A two-stage clonal-expansion model fitted on ages 20 to 90 has no support below 20, so every claim below is design only. The structure is also different: these tumours arise from developing tissue, so initiation is tied to development rather than to adult stem-cell turnover.

## 1. Cell of origin and organ
| Tumour | Origin as retrieved | Source |
|---|---|---|
| Retinoblastoma | aggressive eye cancer of infancy and childhood; the first tumour to show a genetic aetiology; about 9000 new patients a year worldwide | [L] PMID:22414599, review abstract only |
| Wilms tumour | about 6% of paediatric cancers and over 95% of kidney tumours in children | [L] PMID:19417665, review abstract only |
| Neuroblastoma | embryonal tumour; risk classed by age, stage, MYCN, ploidy, 1p and 11q segmental aberrations and histology | [L] PMID:34319759, abstract only |
Developmental cell of origin for neuroblastoma (sympathetic lineage) and for Wilms (nephrogenic rests) is recalled, unretrieved [X].

## 2. Drivers and epigenetic programmes (generic)
- Retinoblastoma: somatic loss of both RB1 alleles; hereditary forms carry a germline loss-of-function allele [L, PMID:23233862, review abstract only]. The same review and a systematic review state that a pure two-hit model is too simple: extra genetic and epigenetic events (microRNAs, DNA methylation, imprinting) contribute [L, PMID:23233862; PMID:19043380, abstract only; the second paper's claims against the two-hit model are contested and read here as a hypothesis, not a settled result].
- Neuroblastoma: MYCN amplification and segmental chromosome aberrations enter the COG risk classifier (N = 4,832) [L, PMID:34319759].
- Wilms: predisposition syndromes (overgrowth syndromes such as Beckwith-Wiedemann) and DICER1 carry Wilms risk [L, PMID:39320341, PMID:29343557, abstract only]. Imprinting at 11p15 as the epigenetic mechanism is recalled, unretrieved [X].
- Across paediatric cancer, a pathogenic or probably pathogenic germline variant was found in 8.5% of 1120 patients under 20 (TP53 in 50, APC 6, BRCA2 6, NF1 4, PMS2 4, RB1 3, RUNX1 3), against 1.1% of 966 persons without known cancer [L, PMID:26580448, abstract only].

## 3. Exposures and attributable fractions
No attributable fraction for an environmental exposure was retrieved for these three tumours. Established exposure is genetic (section 2). Ionising radiation is dealt with in the leukaemia and CNS card. Everything else (parental occupation, birth weight, maternal factors) is recalled, unretrieved [X].

## 4. Age and sex pattern, stage structure
- All childhood cancers combined: about 360,114 cases worldwide in 2015 by a baseline model built on SEER rates, standardised rates about 178 per million in Europe and North America and about 218 per million in West and Middle Africa; other estimators gave totals 34.7% to 44.6% lower or 10.2% higher, where registration is incomplete [L, PMID:31924557, abstract only].
- Basrah registry (0 to 14 years, 723 cases): rate 13.74 per 100,000, male to female 1.2 to 1, 43.1% under 4 years [L, PMID:30141312, abstract only; one regional registry]. Under-4 predominance is what embryonal tumours are expected to show; per-tumour curves were not retrieved.
- Neuroblastoma stage structure: 5-year overall survival 97.9% low risk, 95.8% intermediate, 62.5% high risk under COG version 2 [L, PMID:34319759].
- Wilms: survival above 90% overall, once under 30% [L, PMID:19417665].
- Retinoblastoma: mortality about 70% in low- and middle-income countries [L, PMID:22414599]. Stage at presentation drives outcome.

## 5. Subtypes that behave differently
| Split | Reason | Source |
|---|---|---|
| Hereditary vs sporadic retinoblastoma | germline vs two somatic hits; laterality | [L] PMID:23233862, PMID:19043380 |
| Neuroblastoma by MYCN, SCA, age, histology | low-risk tumours include localised very-low-risk disease; high-risk differs by tenfold in mortality | [L] PMID:34319759 |
| Wilms with and without predisposition syndrome | syndromic cases are under surveillance | [L] PMID:39320341 |
One fitted curve per tumour class would mix these; the slot needs the split from the start.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | hereditary retinoblastoma: near-certain first hit at birth, r applies to the second hit per retinal cell; sporadic: two somatic hits. Neuroblastoma and Wilms: initiation inside a developmental window, with r a function of age, not a constant | ASSUMPTION [X] |
| g (net growth) | growth of a transformed clone in developing tissue; may include spontaneous regression, which is seen in neuroblastoma screening results (below) | ASSUMPTION [X] |
| rho (conversion) | not identified from incidence alone | ASSUMPTION [X] |
| clearance | spontaneous regression of low-risk neuroblastoma is the observable analogue; its link to immune clearance in l1_immune_layer is a hypothesis | ASSUMPTION [X] |
| lag | birth to clinical diagnosis, months to few years; prenatal onset is documented for childhood leukaemia (PMID:28299660) but not retrieved for these tumours | ASSUMPTION [X] |
What rests on a source: germline predisposition class, risk classifier variables, tumour proportions. All rates and times are assumptions.

## 7. Data that would fill the slot
Registry incidence by single year of age 0 to 19, by tumour and by sex (ICCC-3 coded; IICC-3, SEER, CI5 are the intake cohorts named in layers/intake/DATA_REQUESTS.psv); laterality and germline status for retinoblastoma; MYCN and SCA status for neuroblastoma; syndrome status for Wilms; stage at diagnosis by region of income.

## 8. What would refute the mapping
- If incidence by year of age after the first year follows a smooth power law in age rather than a peak and decay, a developmental-window initiation term is not needed.
- If bilateral and unilateral retinoblastoma have the same age at diagnosis, the hereditary two-hit timing premise fails (a systematic review reports no difference in age, PMID:19043380, abstract only).
- If incidence of low-risk neuroblastoma in screened and unscreened birth cohorts is unequal with no mortality difference, the lesions include regressing clones and a pure growth model is wrong for them.

## 9. Repository links
No fit for these tumours. Adult reference fit: colorectal, layers/L2_cancer_organ_models/cards/colorectal.md (tier C, not transferable). Related: layers/L2_cancer_organ_models/cards/leukaemia.md (prenatal origin).

## 10. Sources retrieved in this run
PMID:22414599, 19417665, 34319759, 23233862, 19043380, 39320341, 29343557, 26580448, 31924557, 30141312. All abstract-only reading.
