Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: brain tumours beyond glioma (meningioma, medulloblastoma, ependymoma, CNS lymphoma)

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Meningioma arises from the meninges. Medulloblastoma, pineoblastoma, atypical teratoid/rhabdoid tumour, ependymoma, germinoma and primary diffuse large B-cell lymphoma of the CNS are separate entities in the 2021 WHO CNS classification [L, PMID:38078513, abstract only]. Glioma is covered in the glioma card.

## 2. Drivers and epigenetic programmes (generic)
- Medulloblastoma is subclassified as WNT, SHH-activated (including TP53 mutant) and non-WNT/non-SHH [L, PMID:38078513, abstract only]. Meningioma drivers (NF2, others) and epigenetic classes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Overweight (BMI 25 to <30) | RR 1.11 (1.04-1.19) for meningioma versus normal weight | [L] PMID:40359201 (meta-analysis of 9 prospective studies, abstract only) |
| Obesity | RR 1.38 (1.16-1.64); non-linear dose-response with BMI; height positive in men (RR 1.30, 1.08-1.56) but not women | [L] PMID:40359201 |
| Obesity and cancer sites | meningioma is among 13 sites with convincing evidence of excess-weight association | [L] PMID:30445141 (review abstract) |
| Ionising radiation to the head, hormones | recalled, unretrieved | [X] |
| Attributable fractions | none for meningioma alone | none |

## 4. Age and sex pattern, stage structure
- Sex difference in meningioma (higher in women) is recalled, unretrieved [X]; paediatric embryonal tumours differ in age pattern. Not retrieved.

## 5. Subtypes that behave differently
Entities with distinct biology and age ranges; a single 'brain tumour' parameter set is not meaningful [L, PMID:38078513].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation in meningeal cells (meningioma) or embryonal precursors (medulloblastoma); different time windows | ASSUMPTION; meningioma obesity link [L] but mechanism [X] |
| g (net growth) | slow growth in many meningiomas; fast in embryonal tumours | ASSUMPTION |
| rho (conversion) | clone to symptomatic mass; incidental imaging detection matters for meningioma | ASSUMPTION |
| clearance | not sourced | see l1_immune_layer |
| lag | not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by WHO 2021 entity, age and sex; imaging-detected incidental meningioma prevalence; BMI-linked cohorts.

## 8. What would refute the mapping
- If the BMI-meningioma association disappears with adjustment for imaging frequency, an exposure-modified r is refuted.
- If embryonal tumours show no age window distinct from adult tumours, separate parameter sets are not needed.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:30445141, 40359201, 38078513. All abstract-only reading. 
