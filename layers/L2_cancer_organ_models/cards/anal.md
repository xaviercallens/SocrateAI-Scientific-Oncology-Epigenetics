Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: anal cancer

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Anal cancer is a squamous cancer preceded by high-grade squamous intraepithelial lesions (HSIL), analogous to cervical cancer [L, PMID:35704479, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- High-risk HPV types, especially HPV16 and HPV18, are strongly associated with cervical, anal, vaginal, vulvar, penile and oropharyngeal cancers and persist for long periods before precancer [L, PMID:38666757, review abstract only]. Host epigenetic programmes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Persistent high-risk HPV, especially HPV16 | principal cause | [L] PMID:38666757, 38297406 |
| HIV infection, male sex with male partners, transgender women, solid organ transplant, history of vulvar or cervical/vaginal HSIL or cancer, perianal warts, autoimmune conditions | groups with risk thresholds used for screening recommendations | [L] PMID:38297406 (consensus guideline abstract) |
| Attributable fractions | HPV attributable fraction not stated in the retrieved abstracts | none |

## 4. Age and sex pattern, stage structure
- Anal cancer incidence is substantially higher among persons living with HIV than in the general population [L, PMID:35704479]. Screening initiation ages (35 years for men who have sex with men and transgender women with HIV, 45 years for others) were set from age-specific incidence by risk group [L, PMID:38297406]. Age curves not retrieved.

## 5. Subtypes that behave differently
HPV16-positive versus other; precursor HSIL present or absent; risk-group strata (see above).

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation: persistent HPV infection with transformation in anal transition zone epithelium, modified by immune status | ASSUMPTION; HPV causation is [L], parameterisation is [X] |
| g (net growth) | net growth from HSIL to cancer; the RCT progression rate gives an observed anchor: 402 cancers per 100,000 person-years under active monitoring and 173 under treatment in people with HIV aged 35 or older with biopsy-proven HSIL [L, PMID:35704479] | PARTLY OBSERVED for HSIL-to-cancer progression in one trial population; other populations ASSUMPTION |
| rho (conversion) | HSIL to invasive cancer, shifted by detection and treatment of HSIL | OBSERVED in one trial; median follow-up 25.8 months only |
| clearance | HSIL treatment removes precursors; spontaneous regression not retrieved | see l1_immune_layer |
| lag | years from HPV acquisition to cancer; not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by sex, HIV status, sexual behaviour group; HSIL natural history with long follow-up; HPV16 genotype outcomes.

## 8. What would refute the mapping
- If progression of untreated HSIL to cancer in longer follow-up falls well below the 402 per 100,000 person-years seen in the RCT monitoring arm, g from this trial is an overestimate for general use.
- If HPV-negative HSIL progresses at the same rate as HPV16-positive HSIL, the HPV-type term in r is not needed.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:38297406, 35704479, 39936264, 38666757. All abstract-only reading. 
