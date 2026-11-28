Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: cancer of unknown primary

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Cancer of unknown primary (CUP) is a histologically confirmed metastatic malignancy whose primary site is not identified by standard evaluation and imaging; it makes up 2-5% of all diagnosed cancers and is characterised by early and aggressive metastasis [L, PMID:33288500, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Next-generation sequencing shows genomic aberrations, some targetable, suggesting genomics may be integral to the diagnosis [L, PMID:33516660, abstract only]. Methylation patterns carry tissue-of-origin information in cell-free DNA [L, PMID:38632274, abstract only].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Exposures | CUP is not an exposure-defined entity; risk factors of the unrecognised primaries apply | [X] recalled, unretrieved |
| Attributable fractions | none | none |

## 4. Age and sex pattern, stage structure
- Share of all cancers 2-5% [L, PMID:33288500]. Age and sex: not retrieved.

## 5. Subtypes that behave differently
Favourable-risk subtypes that can be treated more definitively versus unfavourable-risk majority [L, PMID:33288500].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | not a separate initiation process; a mixture of primaries of many sites | ASSUMPTION; CUP is a diagnostic category, so modelling should treat it as an observation process on other cancers, not as a disease |
| g (net growth) | not applicable as a single rate | ASSUMPTION |
| rho (conversion) | probability that a metastatic cancer is diagnosed without an identified primary (a detection and workup parameter) | ASSUMPTION; 2-5% share is [L] |
| clearance | not applicable | see l1_immune_layer |
| lag | not applicable | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry rates of CUP by age, year and diagnostic-workup intensity; tissue-of-origin predictions versus eventual primary.

## 8. What would refute the mapping
- If CUP incidence does not fall as imaging and molecular workup improves, the observation-process reading is refuted.
- If CUP shows a distinctive biology (shared genomic profile across cases) not found in known primaries, a separate-disease reading is supported.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:33288500, 38632274, 33516660. All abstract-only reading. 
