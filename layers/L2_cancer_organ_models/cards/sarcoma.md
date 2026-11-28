Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: sarcoma, including Kaposi sarcoma

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Mesenchymal tumours form a diagnostically difficult group; the 2020 WHO classification of soft tissue and bone tumours standardises diagnosis by combining morphology, immunohistochemistry and molecular findings [L, PMID:33179614, abstract only].
- Kaposi sarcoma (KS) is an angioproliferative mesenchymal neoplasm of endothelial-type cells caused by Kaposi sarcoma herpesvirus (KSHV, HHV-8) [L, PMID:31466590, 30705286, abstracts only].

## 2. Drivers and epigenetic programmes (generic)
- Gene rearrangements define several entities: undifferentiated round cell sarcomas are now split from Ewing sarcoma into CIC-, BCOR- and non-ETS-fused groups; NTRK-rearranged soft tissue tumours are listed as an emerging entity [L, PMID:33179614, abstract only].
- KS: viral proteins induce changes that let infected cells evade host immunity and proliferate [L, PMID:30705286, abstract only]. Epigenetic programmes of sarcomas: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| KSHV infection with immune suppression (HIV, transplant, age) | KS arises in AIDS-related, classic (older men), endemic (sub-Saharan Africa) and iatrogenic (transplant) settings; KSHV is the aetiological agent | [L] PMID:30705286 (abstract only) |
| HIV-related immune suppression | strong modulator; no other risk factor identified as strong in sub-Saharan Africa | [L] PMID:35504064 (abstract only) |
| Radiation, germline syndromes (soft tissue and bone sarcoma) | no source retrieved in this run | [X] recalled, unretrieved |
| Attributable fractions | none retrieved | none |

## 4. Age and sex pattern, stage structure
- KS peak incidence before antiretroviral roll-out in Harare, Zimbabwe: 50.8 per 100,000 in males and 20.3 in females; unweighted average decline 27% between 2000-2010 and 2011-2016 across sub-Saharan Africa, not statistically significant [L, PMID:35504064, abstract only; registry-based, ecological]. Age pattern of the other sarcomas differs by entity; no figures retrieved.

## 5. Subtypes that behave differently
Very different behaviour by entity (fusion-driven round cell sarcomas, solitary fibrous tumour with a risk score, KS by epidemiological subtype) [L, PMID:33179614, 30705286]. Pooled modelling of 'sarcoma' hides this; one model per entity group is the stated design.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | for KS: rate of KSHV-infected cell transformation, modulated by immune suppression (time-varying) | ASSUMPTION; link to a two-stage clonal model is [X], the causal agent is [L] |
| g (net growth) | net growth of an initiated clone; heterogeneous by entity; regression after immune restoration shows growth depends on the immune term | ASSUMPTION; KS regression with antiretroviral control is described [L, PMID:30705286] but not quantified here |
| rho (conversion) | clone to detected lesion; KS is visible on skin, deep sarcomas are detected late | ASSUMPTION |
| clearance | immune clearance is the dominant modifier in KS (see l1_immune_layer) | see l1_immune_layer |
| lag | time from KSHV or HIV exposure to KS; not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by histology entity, age and sex; KS incidence by HIV and ART status with person-time; fusion status by entity.

## 8. What would refute the mapping
- If KS incidence in people with well-controlled HIV does not fall relative to uncontrolled HIV, the immune-clearance term is not the main modifier (the review notes KS still occurs with controlled HIV [L, PMID:30705286]).
- If the decline after ART roll-out is explained by falling HIV incidence alone (the retrieved paper could not separate the two), a time-varying clearance term is not identifiable from registry data.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:33179614, 30705286, 35504064, 31466590. All abstract-only reading. 
