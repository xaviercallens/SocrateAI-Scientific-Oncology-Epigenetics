Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: mesothelioma

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Mesothelioma arises predominantly from the pleural lining, less often peritoneum, pericardium or tunica vaginalis, and is caused by asbestos exposure [L, PMID:40775245, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Asbestos fibre persistence causes DNA damage mediated by chronic inflammation. Genomic landscape is dominated by tumour suppressor alterations: BAP1, CDKN2A, CDKN2B, MTAP, NF2, TP53 [L, PMID:40775245, abstract only]. Epigenetic programmes (5-hydroxymethylcytosine loss, EZH2) appear as diagnostic markers [L, PMID:34478240, abstract only]; programme-level description unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Asbestos | principal cause; incidence correlates with asbestos use and still rises in some regions | [L] PMID:40775245 (abstract only) |
| Germline predisposition (BAP1) | genetic tests reveal predispositions | [L] PMID:40775245 |
| Attributable fraction | not stated in retrieved abstracts | none |

## 4. Age and sex pattern, stage structure
- Incidence rose in the late 20th century in step with asbestos use and continues to rise in some regions [L, PMID:40775245]. Age and sex curves not retrieved.

## 5. Subtypes that behave differently
Epithelioid (most common, best prognosis), biphasic and sarcomatoid (worst prognosis) [L, PMID:40775245].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation rate proportional to cumulative fibre dose in the pleura | ASSUMPTION; dose-response shape not retrieved |
| g (net growth) | net growth of an initiated clone | ASSUMPTION |
| rho (conversion) | clone to symptomatic pleural effusion or mass | ASSUMPTION |
| clearance | not sourced | see l1_immune_layer |
| lag | long latency from asbestos exposure to cancer (decades) is recalled, unretrieved [X]; the registry rise follows asbestos use with delay [L, PMID:40775245] | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by age, sex and birth cohort with national asbestos consumption series; occupational cohorts with fibre dose.

## 8. What would refute the mapping
- If incidence by birth cohort does not follow the delayed asbestos-use curve, the lag reading (the cleanest test of this parameter in the repository) is refuted.
- If incidence among people with no recorded exposure is of the same order as among exposed people, an exposure-proportional r is refuted.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:40775245, 37253383, 34478240. All abstract-only reading. 
