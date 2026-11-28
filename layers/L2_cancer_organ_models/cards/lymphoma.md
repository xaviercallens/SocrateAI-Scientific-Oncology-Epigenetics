Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: lymphoma (Hodgkin and non-Hodgkin)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository for lymphoma. Tiers: [L] retrieved in this run, [X] recalled and unretrieved. Figures come from abstracts only. Preprints are marked.

## 1. Cell of origin and organ
- Lymphomas arise from B, T or NK lymphocytes in lymph nodes and extranodal sites. Non-Hodgkin lymphoma (NHL) makes up about 90% of malignant lymphomas [L, PMID:38477498, abstract only].
- Eleven NHL subtypes were analysed in the InterLymph pooled study (17,471 cases, 23,096 controls, 20 case-control studies), among them diffuse large B-cell, follicular, chronic lymphocytic leukaemia/small lymphocytic, marginal zone, Burkitt and lymphoplasmacytic lymphoma, and T-cell lymphomas [L, PMID:25174034, abstract only].
- Gastric extranodal marginal zone lymphoma of mucosa-associated lymphoid tissue arises on a background of chronic Helicobacter pylori gastritis; other microorganisms are linked to other extranodal sites with variable evidence; the proposed model is continuous antigenic stimulation [L, PMID:35880463, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Virus-positive tumours (EBV and others) differ from virus-negative ones: fewer TP53 mutations and 9p21.3 deletions, lower mutation burden (nine cancers across five viruses, 1,658 tumours) [L, PMID:36824731, medRxiv preprint, abstract only].
- More than half of AIDS lymphomas are associated with EBV and/or HHV8 infection [L, PMID:30523619, abstract only].
- Epigenetic modifiers (EZH2, KMT2D, CREBBP) in follicular and germinal-centre B-cell lymphomas: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| HIV infection and antiretroviral era | NHL incidence 13.6 per 1000 person-years (1993-1995) falling to 1.8 (2002-2006) in the Swiss HIV cohort (12,959 people, 429 NHL); HAART use HR 0.26 (0.20-0.33) | [L] PMID:18097233, abstract only |
| HIV-2 infection | lymphoma incidence 0.6 per 1000 patient-years in the French HIV-2 cohort | [L] PMID:34231524, abstract only |
| Hepatitis C seropositivity, B-cell-activating autoimmune disease | increased risks confined to marginal zone, Burkitt, diffuse large B-cell and/or lymphoplasmacytic lymphoma | [L] PMID:25174034, abstract only; odds ratios not in the abstract |
| Eczema, T-cell-activating autoimmune disease, painter occupation | increased risks mostly for T-cell lymphomas | [L] PMID:25174034 |
| Hay fever, allergy, sun exposure, family history of NHL | homogeneous across subtypes | [L] PMID:25174034 |
| Occupation | 25 a priori occupational groups examined in 10,046 cases, 12,025 controls | [L] PMID:26340796, abstract only; estimates not in the retrieved text |
| Country-level factors | NHL incidence associated with HDI, GDP, tobacco, alcohol, sedentary life, obesity, hypertension, diabetes, hypercholesterolaemia (ecological) | [L] PMID:38477498, abstract only |

No population attributable fraction for lymphoma was retrieved. A global figure of 15-20% of human cancers attributable to infection, mostly viral, appears in the preprint abstract (all cancers, not lymphoma) [L, PMID:36824731, preprint].

## 4. Age and sex pattern, stage structure
- Global NHL 2020: about 545,000 new cases and 260,000 deaths [L, PMID:37333805]; age-standardised incidence 5.8 and mortality 2.6 per 100,000 [L, PMID:38477498]; at least a 10-fold variation by world area; incidence rising over past decades [L, PMID:37333805].
- NHL is the commonest of the haematological malignancies worldwide, then leukaemia, myeloma and Hodgkin lymphoma; males have higher incidence and mortality in 2022 [L, PMID:41672942, abstract only].
- Staging: the Lugano classification updates Ann Arbor-type staging with FDG PET-CT for avid histologies [L, PMID:25113753, abstract only]; 2023 consensus clarifies use of the five-point scale [L, PMID:35835580].
- Age-specific incidence curves by subtype for this repository: not retrieved (data request).

## 5. Subtypes that behave differently
The largest etiological difference is between T-cell and B-cell lymphomas, with substantial heterogeneity within B-cell lymphomas (hierarchical tree, permutation p under 1e-4) [L, PMID:25174034]. Hodgkin lymphoma and NHL differ again; indolent (follicular, marginal zone, CLL/SLL) and aggressive (diffuse large B-cell, Burkitt) lymphomas differ in behaviour [X, recalled]. A fit must be per subtype.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of acquisition of the founding translocation or mutation in germinal-centre B cells; raised by chronic antigenic drive | ASSUMPTION [X] |
| g (net growth) | net growth of the clone; for indolent subtypes long-lived clones | ASSUMPTION [X] |
| rho (conversion) | transformation of an indolent to an aggressive lymphoma | ASSUMPTION [X], recalled |
| clearance | loss of immune surveillance: HIV and immunosuppression raise incidence, and ART reduces it by HR 0.26 [L, PMID:18097233] | the closest lymphoma observable to the clearance term of `l1_immune_layer`; still an ASSUMPTION that it acts on clearance and not on r |
| lag | time from infection or immune deficiency to lymphoma | ASSUMPTION |

## 7. Repository material
No lymphoma fit. Immune layer reasoning: `docs/IMMUNITE-FACTEURS.md`, `docs/LITTERATURE-FACTEURS-IMMUNITE.md` (viruses and immunity). Core: `cellmodel/clonal_expansion.py`, `program/MODEL.md`.

## 8. What would fill the slot
Registry incidence by subtype, age and sex; HIV-cohort incidence by CD4 trajectory and ART period; pooled etiologic data by subtype.

## 9. What would refute the mapping
- The fall in NHL after ART in people with HIV cannot be reproduced by a change in the clearance term alone and needs a change in r: the immune reading would then be wrong for this site.
- Subtypes with homogeneous risk factors (allergy, hay fever, family history) behave identically in fitted parameters, undermining a per-subtype split, or heterogeneous ones do not differ in parameters.
