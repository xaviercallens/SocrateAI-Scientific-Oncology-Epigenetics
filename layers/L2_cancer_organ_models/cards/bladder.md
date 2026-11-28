Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: bladder (urothelial carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). A related computed result exists in the repository for the treatment layer; no incidence fit.

## 1. Cell of origin and organ
Urothelium of the bladder. Basal versus luminal cell of origin is debated and not retrieved here [X].

## 2. Drivers and programmes (generic, retrieved)
- Muscle-invasive bladder cancer has six consensus transcriptomic classes: luminal papillary (24%), luminal nonspecified (8%), luminal unstable (15%), stroma-rich (15%), basal/squamous (35%), neuroendocrine-like (3%); they differ in oncogenic mechanism, immune and stromal infiltration and outcome [L, PMID:31563503, abstract only; retrospective].
- NECTIN4 expression is enriched in luminal subtypes and mediates sensitivity to enfortumab vedotin in cell lines [L, PMID:34108177, abstract only]. This is a treatment-layer link, listed for the interface.
- FGFR3 mutation in low-grade non-muscle-invasive disease and TP53 or RB1 loss in muscle-invasive disease are recalled, unretrieved [X].
- Urinary DNA methylation markers (see L4 card) show that the epigenome of the urothelial tumour is detectable in urine [L, PMID:38897871].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Cigarette smoking | odds ratio 3.32 (2.28-4.82) in highest pack-year quartile; PAF 51% | [L] PMID:15554606, Canadian case-control, abstract only |
| Heavy coffee (4+ cups; trend reported in men) | OR 1.77; PAF 17% (sex not stated for the PAF in the abstract) | [L] same source; confounding by smoking possible |
| Mineral or cutting oil; asbestos; benzidine | PAF 10%, 6%, 1% | [L] same source; self-reported exposure |
| Occupation, Britain | bladder among sites with occupational AF above 2%; 4.0% of cancer registrations overall | [L] PMID:20424618, abstract only |
| Overweight, obesity | increased incidence in an umbrella review | [L] PMID:37139871 |

## 4. Age and sex pattern, stage structure
The male excess and older age at diagnosis are recalled, unretrieved [X]. Stage split into non-muscle-invasive (most cases, frequent recurrence) and muscle-invasive disease is recalled, unretrieved [X]; the surveillance burden is referenced in PMID:38897871 and PMID:36592175.

## 5. Subtypes that behave differently
Non-muscle-invasive papillary disease (recurs, rarely progresses) versus muscle-invasive disease with basal/squamous and luminal classes [L for the classes]. A single clonal growth curve cannot represent both; fit them as two compartments.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r | carcinogen dose over time (pack-years, occupational agents) acting on urothelium; r scales with cumulative exposure | ASSUMPTION [X]; the dose-response is [L] (PMID:15554606) |
| g | growth of papillary clones; high for basal/squamous | ASSUMPTION |
| rho | papillary non-invasive to muscle-invasive conversion | ASSUMPTION |
| clearance | immune clearance; the immunophenotype work in this repository (C-059, tier C, IMvigor210) bears on it | partial, treatment-side |
| lag | decades between exposure and diagnosis (occupational latency); long | ASSUMPTION; latency not retrieved |
| field effect | urothelium-wide exposure makes multiple independent clones, breaking the single-clone assumption | ASSUMPTION; recurrence pattern supports it only indirectly |

## 7. Data that would fill the slot
Registry incidence by age, sex, stage and histology; smoking-history-stratified incidence (cohorts); occupational exposure matrices; urine methylation and mutation data in prediagnostic samples.

## 8. What would refute the mapping
- If incidence after smoking cessation does not decline relative to continuing smokers over time, cumulative-dose r is incomplete (requires cohort data, not retrieved).
- If the consensus classes show no difference in incidence by exposure type, class-specific r is unsupported.
- If recurrence timing is well fitted by a single clone with no new independent clones, the field-effect term is not needed.

## 9. Repository links
- program/CLAIMS.psv row C-059 (E40, tumour-immune phenotype and atezolizumab response in IMvigor210, tier C): treatment-side, not an incidence fit.
- docs/TRAITEMENTS-PAR-CANCER.md for treatment context. Colorectal reference fit: C-085.

## 10. Sources retrieved in this run
PMID:31563503, 34108177, 15554606, 20424618, 37139871, 38897871, 36592175. All abstract-only reading.
