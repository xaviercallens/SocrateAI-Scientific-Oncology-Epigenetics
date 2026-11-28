Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: neuroendocrine neoplasms (gastroenteropancreatic focus)

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Neuroendocrine neoplasms (NENs) emanate from neuroendocrine cells, are heterogeneous and clinically silent for long periods before detection [L, PMID:36895178, abstract only]. Primary sites differ by region: small intestine and rectum in North America, rectum and pancreas in Asia, small intestine and pancreas in Europe [L, PMID:33719003, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- The NETest transcriptomic signature is described as capturing tumour biology and disease activity [L, PMID:31841822, review abstract]. Driver and epigenetic programmes (MEN1, DAXX/ATRX, chromatin regulators): recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Increased healthcare utilisation | explains part of the global rise in GEP-NET incidence, but not all of it | [L] PMID:33719003 (abstract only) |
| Established causal exposures | none retrieved | none |
| Attributable fractions | none retrieved | none |

## 4. Age and sex pattern, stage structure
- Gastroenteropancreatic NET incidence is rising steadily in North America, Asia and Europe, most strongly in North America; overall survival is improving with time [L, PMID:33719003, abstract only]. Age and sex curves: not retrieved.

## 5. Subtypes that behave differently
Site (small intestine, rectum, pancreas, lung), grade and stage differ; uniform grading data are lacking [L, PMID:33719003]. Poorly differentiated carcinomas are a separate behaviour (recalled, unretrieved [X]).

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation in neuroendocrine cells; site-specific | ASSUMPTION; no retrieved mechanism |
| g (net growth) | net growth rates vary from indolent to aggressive by grade | ASSUMPTION; a non-progressing class is likely needed because detection has increased |
| rho (conversion) | clone to detection; strongly depends on imaging and endoscopy use | ASSUMPTION; detection contribution is [L, PMID:33719003] |
| clearance | not sourced | see l1_immune_layer |
| lag | not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by site, grade and stage with a uniform grading system; autopsy and screening-endoscopy prevalence of small NETs.

## 8. What would refute the mapping
- If incidence of advanced-stage NETs is flat while localised incidence rises, the rise is detection, and a model that raises r is refuted.
- If grade-specific incidence trends diverge, a single net growth parameter is refuted.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:33719003, 31841822, 36895178. All abstract-only reading. 
