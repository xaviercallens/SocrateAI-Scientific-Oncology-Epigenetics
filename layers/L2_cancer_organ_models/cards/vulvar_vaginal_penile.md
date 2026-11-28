Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: vulvar, vaginal and penile cancer

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Squamous cell carcinoma of the vulva (about 90% of vulval cancers), vagina and penis, mostly from squamous epithelium of the lower genital tract [L, PMID:40834239, 33574340, abstracts only].

## 2. Drivers and epigenetic programmes (generic)
- Two aetiological pathways for vulval squamous cell carcinoma: HPV-dependent (younger people, persistent high-risk HPV, most often HPV16) and HPV-independent (chronic inflammatory dermatoses, typically lichen sclerosus, with DNA damage by oxidative stress and lipid peroxidation) [L, PMID:40834239, abstract only]. Penile cancer likewise has HPV-related and non-HPV-related subtypes with different prognoses [L, PMID:33574340]. Epigenetic programmes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| High-risk HPV (HPV16, HPV18) | strongly associated with cervical, anal, vaginal, vulvar, penile and oropharyngeal cancers | [L] PMID:38666757 (review abstract) |
| Lichen sclerosus (vulva) | HPV-independent pathway | [L] PMID:40834239 |
| Penile cancer: absence of childhood circumcision, phimosis, chronic inflammation, poor hygiene, smoking, immunosuppression, HPV | listed risk factors | [L] PMID:33574340 (abstract only) |
| Attributable fractions | not retrieved | none |

## 4. Age and sex pattern, stage structure
- Vulval cancer incidence has risen globally; 2020 highest rates in Western Europe, Northern America and Northern Europe [L, PMID:40834239]. Penile cancer: prevalence 0.1-1 per 100,000 men in high-income countries, up to 10% of male malignancies in some African, Asian and South American regions [L, PMID:33574340]. Stage: England 5-year crude net survival for vulval cancer 78.2% at stage 1-2 and 33.1% at stage 3-4 [L, PMID:40834239, abstract only].

## 5. Subtypes that behave differently
HPV-dependent versus HPV-independent (vulva and penis), with different age and prognosis [L, PMID:40834239, 33574340]. Vaginal cancer: no specific retrieved source apart from HPV association [L, PMID:38666757].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation under persistent HPV infection (younger) or chronic inflammation (older), two parallel channels | ASSUMPTION; two pathways [L], rate form [X] |
| g (net growth) | net growth; early lymphatic spread in penile cancer [L, PMID:33574340] | ASSUMPTION |
| rho (conversion) | clone to detected lesion; diagnostic delay due to nonspecific symptoms and stigma [L, PMID:40834239] | ASSUMPTION; delay is [L] |
| clearance | immune clearance of HPV | see l1_immune_layer |
| lag | years from HPV persistence or chronic dermatosis to cancer; not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by site, age, HPV status of tumour; lichen sclerosus cohort follow-up; HPV vaccination cohort registry linkage.

## 8. What would refute the mapping
- If HPV-dependent and HPV-independent vulval cancers show the same age curve, the two-channel structure is refuted.
- If incidence falls in vaccinated cohorts at the rate of HPV-dependent share, the HPV channel in r is supported.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:40834239, 33574340, 38666757. All abstract-only reading. 
