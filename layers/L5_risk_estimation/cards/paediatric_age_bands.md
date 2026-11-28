Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 method and model card specification: paediatric and AYA age bands

No personal risk is produced before VALIDATED_EXTERNAL on the target population (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario only. Status: DESIGNED. No published paediatric incidence-risk model was retrieved in this run; none is presented as validated here.

## Why a separate method
The adult stack (l5_methods_stack) assumes registry hazards over ages 40 and up, adult cohorts and the C2 age range; the NHANES sample used in the repository starts at age 20 (C-048). Children differ in five ways that break the adult defaults.
| Break | Consequence for the method |
|---|---|
| Very low incidence (about 1 in 2000 cumulative for acute leukaemia to age 15 [L, PMID:28299660]) | few events, wide intervals; scenario output by band, not a continuous curve |
| Hazard peaks in early childhood and decays | no proportional-hazards baseline over age; age is modelled as a piecewise or spline baseline, one per tumour |
| Prenatal initiation and germline strata | inputs fixed at birth; two-population mixture (carriers and non-carriers) |
| Exposures reported by parents or by records, not by questionnaire at age | misclassification model, linked-record exposure (e.g. imaging doses [L, PMID:22681860]) |
| Developmental ethics and consent | data enter only through layers/intake with guardian consent and aggregate release |

## Age bands (design)
0-1, 1-4, 5-9, 10-14, 15-19 (paediatric); 15-19, 20-29, 30-39 (AYA strata as reported [L, PMID:32940362]). Bands overlap at 15-19 on purpose: a paediatric and an adult registry code the same ages differently (ICCC-3 versus site codes). Final cut points are fixed in the validation card before data are read.

## Candidate inputs
| Group | Candidates | Source and tier |
|---|---|---|
| Germline | pathogenic variants in predisposition genes (8.5% of 1120 young patients, 1.1% in controls); TP53, RB1, NF1, DICER1 | [L] PMID:26580448, PMID:29343557 |
| Family history | weak predictor: 40% of 58 carriers had a family history | [L] PMID:26580448 |
| Syndromic features | overgrowth syndromes for Wilms and hepatoblastoma | [L] PMID:39320341 |
| Exposure | cumulative CT dose to marrow and brain | [L] PMID:22681860 |
| Early life | breastfeeding duration | [L] PMID:26030516, PMID:37686807 (case-control) |
| Tumour-side (for prognosis rather than occurrence) | MYCN, SCA, age, histology; medulloblastoma subgroup | [L] PMID:34319759, PMID:27040285 |

## Existing published models
- COG neuroblastoma revised risk classifier: a prognostic classifier, N = 4,832, 5-year event-free survival 51.2% high-risk versus 90.7% low-risk under version 2 [L, PMID:34319759]. It is not an occurrence-risk model.
- No external-validation figure for a paediatric occurrence model was retrieved. A brainstem-glioma nomogram surfaced (C-index about 0.75) but is a retracted publication and excluded [L as retrieved metadata, PMID:35912147].
- A hospital-acquired thrombosis model (AUC 0.78) turned up in search; it is out of scope [PMID:32920105].
So the validation status of any paediatric occurrence model is: none retrieved.

## Proposed model class (from l5_methods_stack)
1. Baseline: registry age-specific hazard by tumour and sex, piecewise by band (l5_population_baseline), with Bayesian pooling across bands to stabilise sparse cells.
2. Mixture model: carrier stratum (hazard multiplier from germline studies, informed prior) and non-carrier stratum.
3. Excess-relative-risk module for dose, linear in dose, following the CT cohort form [L, PMID:22681860].
4. Developmental clone model (prenatal initiation, postnatal promotion, spontaneous regression) as a mechanistic prior on the age shape, linked to l1 parameters (see paediatric card in L2).
5. Conformal intervals by band; no individual output.

## Validation requirements
| Requirement | Specification |
|---|---|
| Calibration | expected-to-observed ratio per band and per tumour; report per registry |
| Discrimination | C-index and AUC against an age-and-sex-only baseline; with 1-in-thousands events, report event counts and exact intervals |
| Subgroup | carrier status, region income level (incidence ascertainment differs by registration coverage: estimators differ by 10% to 45% [L, PMID:31924557]), sex |
| External | different registry or country; temporal split |
| Decision-curve | net benefit with harms of surveillance written in (false positives, anxiety, sedation for imaging [L, PMID:33791839, review abstract]) |
| Reporting | TRIPOD+AI; validation card of l5_validation_framework |

## Outputs with uncertainty
Population-level tables: absolute cumulative incidence by band and stratum with intervals; scenario shifts (for example a change in cumulative imaging dose). No number for a named child.

## Data needed
Linked birth, imaging-dose and registry cohorts; germline sequencing cohorts of unselected children; neonatal blood-spot cohorts; registry single-year counts by ICCC-3 group. Requests through layers/intake.

## Sources retrieved in this run
PMID:28299660, 32940362, 26580448, 29343557, 39320341, 22681860, 26030516, 37686807, 34319759, 27040285, 31924557, 33791839, 35912147 (retracted), 32920105 (out of scope). Abstract-only.
