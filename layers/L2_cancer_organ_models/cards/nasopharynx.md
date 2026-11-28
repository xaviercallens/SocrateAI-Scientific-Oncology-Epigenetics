Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: nasopharyngeal carcinoma

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Carcinoma of the nasopharyngeal epithelium with strong geographical and ethnic distribution, prevalent in east and southeast Asia [L, PMID:31178151, 38430391, abstracts only].

## 2. Drivers and epigenetic programmes (generic)
- Interplay of genetic susceptibility (loci in immune response, xenobiotic metabolism, genome maintenance and cell cycle genes), environment and Epstein-Barr virus (EBV); EBV exposure timing and strain variation may matter [L, PMID:38430391, abstract only]. Epigenetic programmes (promoter methylation): recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Epstein-Barr virus | strongly associated; plasma EBV DNA is used for screening | [L] PMID:31178151, 38430391 |
| Tobacco smoking, dietary factors, inhalants, oral hygiene, medical history | associated with risk | [L] PMID:38430391 (review abstract) |
| Attributable fractions | not retrieved | none |

## 4. Age and sex pattern, stage structure
- Incidence has declined gradually in the past decade and mortality substantially, attributed in the review to lifestyle and environmental change, understanding of risk factors, population screening, imaging and chemoradiotherapy [L, PMID:31178151, abstract only; causes of decline are the authors' attribution]. Age and sex: not retrieved.

## 5. Subtypes that behave differently
Undifferentiated, EBV-associated disease is the endemic form (recalled, unretrieved [X]).

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation in nasopharyngeal epithelium under EBV infection and co-factors | ASSUMPTION; EBV link [L], parameterisation [X] |
| g (net growth) | net growth; not retrieved | ASSUMPTION |
| rho (conversion) | clone to clinical presentation; screening shifts detection to an earlier stage | ASSUMPTION; screening shift observed [L, PMID:37646678] |
| clearance | immune response to EBV may clear or contain infected clones | see l1_immune_layer |
| lag | time from EBV infection to cancer; not retrieved | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Regional registries with stage; EBV serology and plasma DNA time series; genotype by region.

## 8. What would refute the mapping
- If NPC incidence in migrants from endemic regions does not fall towards host-country rates across generations, a purely environmental r is refuted in favour of a genetic term (migration data not retrieved).
- If incidence decline is entirely accounted for by the screening-induced earlier detection (lead time), the decline in r is not needed.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:31178151, 38430391, 37646678. All abstract-only reading. 
