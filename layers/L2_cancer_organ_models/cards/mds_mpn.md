Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: myelodysplastic syndromes and myeloproliferative neoplasms

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Clonal haematopoietic stem cell disorders: myelodysplastic syndromes (MDS) and myeloproliferative neoplasms (MPN: essential thrombocythemia, polycythemia vera, primary myelofibrosis). Primary myelofibrosis is a stem cell-derived clonal myeloproliferation [L, PMID:36680511, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- In essential thrombocythemia about 80% carry a driver mutation (JAK2, CALR, MPL, mutually exclusive) and about 50% carry additional mutations: TET2 (9-11%), ASXL1 (7-20%), DNMT3A (7%), SF3B1 (5%) [L, PMID:38269572, abstract only]. Clonal haematopoiesis and germline variants underlie the molecular basis of therapy-related MDS/AML [L, PMID:39426937, abstract only]. DNMT3A and TET2 are epigenetic regulators.

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Prior chemotherapy or radiation | therapy-related MDS/AML occurs in survivors of cytotoxic therapy | [L] PMID:39426937 (abstract only) |
| Clonal haematopoiesis and germline variants | molecular underpinning of t-MDS/AML | [L] PMID:39426937 |
| Attributable fractions | none retrieved | none |

## 4. Age and sex pattern, stage structure
- Median survival in essential thrombocythemia about 18 years and above 35 years in younger patients [L, PMID:38269572]. Incidence by age: not retrieved (MDS is mainly a disease of older age, recalled, unretrieved [X]).

## 5. Subtypes that behave differently
Essential thrombocythemia (indolent, thrombotic risk), polycythemia vera, primary myelofibrosis (prefibrotic and overt; about 15% of ET or PV patients progress to post-ET/PV myelofibrosis), and t-MDS (adverse cytogenetics, poor prognosis) [L, PMID:38269572, 36680511, 39426937].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | acquisition of a driver mutation in a stem cell (clonal haematopoiesis) with rate increasing with age and genotoxic exposure | ASSUMPTION; connects to the clonal haematopoiesis row of L1 EPIGENETICS.md |
| g (net growth) | clone expansion rate by driver (JAK2, CALR, DNMT3A, TET2) -- a fitness parameter; a clone that remains subclinical for years | ASSUMPTION; values not retrieved |
| rho (conversion) | from clone to clinical disease (cytopenia, thrombocytosis) or transformation to myelofibrosis or acute myeloid leukaemia | PARTLY OBSERVED: about 15% progression from ET or PV to myelofibrosis [L, PMID:36680511] |
| clearance | not sourced | see l1_immune_layer |
| lag | years to decades between mutation acquisition and disease; not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Longitudinal deep sequencing of blood in healthy cohorts and survivors with outcome; MPN registry incidence by age and driver.

## 8. What would refute the mapping
- If clonal expansion rates of the same driver do not differ between people who do and do not develop MPN, a fitness-only model is refuted.
- If t-MDS risk after chemotherapy is explained entirely by a pre-existing clone, a treatment-induced r increase is not required.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:39426937, 38269572, 36680511. All abstract-only reading. 
