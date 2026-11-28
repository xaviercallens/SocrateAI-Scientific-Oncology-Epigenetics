Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: lymphoma

Status target: DESIGNED (no incidence-prediction model retrieved). Tiers: [L] retrieved, [X] recalled and unretrieved. **No personal risk is produced by this card or by any model built from it before VALIDATED_EXTERNAL on the target population (layers/POLICY.md, rule 4).** Population-level specification only.

## 1. Outcome and population
Outcome: first incident lymphoma, by subtype group (indolent B-cell, aggressive B-cell, T-cell, Hodgkin). Populations: general adults; people with HIV and other immune deficiency as a high-incidence stratum. Because risk factors differ by subtype [L, PMID:25174034], one pooled outcome would be misleading.

## 2. Candidate inputs
| Input | Evidence read | Tier |
|---|---|---|
| Age, sex | burden by age and sex in registries | L, PMID:37333805, PMID:38477498 |
| HIV status, CD4 trajectory, ART period | NHL incidence 13.6 to 1.8 per 1000 person-years; HAART HR 0.26 | L, PMID:18097233 |
| EBV and other viral infection | over 50% of AIDS lymphomas associated with EBV and/or HHV8 | L, PMID:30523619 |
| Hepatitis C seropositivity, autoimmune disease | subtype-specific increased risk, odds ratios not in the abstract | L, PMID:25174034 |
| Family history of haematological malignancy | mentioned as a heterogeneous factor, sizes not in the abstract | L, PMID:25174034 |
| Occupation (25 a priori groups) | pooled analysis, 10,046 cases | L, PMID:26340796 |
| Obesity, tobacco, alcohol | country-level associations only | L, PMID:38477498 |
| H. pylori infection (gastric MALT) | causal chain described in review | L, PMID:35880463 |
| Immunosuppression after transplantation | recalled, unretrieved | X |

## 3. Existing published models (not validated for this repository)
No lymphoma incidence model was retrieved by name. IPI, R-IPI and NCCN-IPI are prognostic indices for outcome after diagnosis of diffuse large B-cell lymphoma, not risk of getting lymphoma [L, PMID:32232482, PMID:24264230]; they must not be used as incidence models.

## 4. Proposed model class (from the methods stack)
- Subtype-wise competing-risk models, with Bayesian hierarchical partial pooling across subtypes (InterLymph supplies the heterogeneity pattern).
- For HIV cohorts: Poisson or Cox models with time-varying CD4 and ART, g-methods if treatment-confounder feedback is present.
- Mechanistic prior: clearance-term reading from `l1_immune_layer` once separable.
- Failure modes to declare: self-reported exposures in case-control data (recall bias), diagnostic reclassification of subtypes over time, competing mortality in HIV cohorts.

## 5. Validation requirements
Calibration by subtype and age; discrimination with intervals; decision-curve analysis; subgroup by sex, HIV stratum, ancestry; temporal split because of classification changes; external validation in an independent cohort with a recorded human reviewer; TRIPOD+AI.

## 6. Outputs with uncertainty
Stratum-level incidence rates with intervals by subtype and immune status. No individual output.

## 7. Data needed
Pooled consortium microdata (InterLymph-type) with harmonised subtype; HIV cohort collaborations with registry linkage; biobanks with EBV serology and lymphoma outcomes.

## 8. Explicit statement
Until VALIDATED_EXTERNAL, no personal risk is produced, shown or implied by this card.
