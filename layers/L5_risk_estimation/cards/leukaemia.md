Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: leukaemia

Status reading: manifest PRIOR, with a specification and retrieved context only. **Needs owner decision to lower l5_risk_leukaemia to DESIGNED:** 0 sources independent of layer 2 and no leukaemia incidence-prediction model retrieved. Read it as DESIGNED. Tiers: [L] retrieved, [X] recalled and unretrieved. **No personal risk is produced by this card or by any model built from it before VALIDATED_EXTERNAL on the target population (layers/POLICY.md, rule 4).** Population-level specification only.

> Repair note r1: the manifest status of l5_risk_leukaemia is PRIOR with 8 PMID or DOI entries, of which 0 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. With 0 independent entries this slot does not meet the two-independent-source bar and needs owner decision to lower to DESIGNED (an update cannot lower a status).

## 1. Outcome and population
Outcomes, separately: AML (and MDS progression), ALL (child and adult), CLL, CML. Each has a different age profile, so one model per type. Population: adults for AML, CLL, CML; children for most ALL.

## 2. Candidate inputs
| Input | Evidence read | Tier |
|---|---|---|
| Age, sex | clonal-mutation prevalence rises steeply with age | L, PMID:25426837 |
| Clonal haematopoiesis: gene, variant allele fraction, number of mutations | HR 11.1 (3.9-32.6) for haematological cancer; 0.5-1.0% per year leukaemia risk; combined with blood count parameters predicts malignancy | L, PMID:25426837, PMID:34298011, PMID:37931207 |
| Blood count parameters (cytopenia, red cell indices) | used together with mutations in prediction | L, PMID:37931207, abstract only |
| Smoking (AML) | current RR 1.40, ever RR 1.25, dose trend | L, PMID:24753145 |
| Benzene and occupational exposure (leather, sewing workers in adult ALL) | benzene CML mRR 1.23 (0.93-1.63); leather workers OR 3.91 (1.35-11.35), n small | L, PMID:22729623, PMID:25174033 |
| Family history of haematological cancer | OR 2.6 (1.22-5.54), 152 ALL cases | L, PMID:25174033 |
| Prior chemotherapy or radiotherapy | recalled, unretrieved | X |
| Monoclonal B-cell lymphocytosis (count, immunophenotype) | high-count 1-2% per year to CLL requiring therapy | L, PMID:30268574 |
| Natural background radiation | no association with childhood acute leukaemia | L, PMID:33895630, PMID:27483500 |

## 3. Existing published models (not validated for this repository)
No leukaemia incidence-prediction model was retrieved by name in this run. Clonal haematopoiesis risk scores combining mutations and blood counts exist in the literature and are recalled, unretrieved [X]; they are not presented here as validated, nor as applicable to this repository.

## 4. Proposed model class (from the methods stack)
- Multistate model with competing risks: no clone, clonal haematopoiesis (by gene), MDS, leukaemia, death (cardiovascular death is a major competitor [L, PMID:34298011]).
- Joint longitudinal-survival model with serial variant allele fraction, as clone growth is gene-specific (0.04 to 0.10 per year in the repository's E22 data, tier C, `results/clone_growth_measured_log.txt`).
- Gradient-boosted or random survival forests with blood counts as a benchmark; conformal intervals.
- Mechanistic prior from layer 2: r from clonal-state prevalence by age, g by gene, rho by gene.
- Failure modes to declare: detection bias in sequencing cohorts (visible clones only), healthy-volunteer bias, survivorship, therapy-related disease mixing with de novo disease.

## 5. Validation requirements
Calibration by gene and age band; discrimination with time-dependent AUC; decision-curve analysis against blood-count-only strategies, with the harm of labelling a carrier counted; subgroup by sex, ancestry, smoking; temporal split; external validation in an independent biobank with a recorded human reviewer; TRIPOD+AI.

## 6. Outputs with uncertainty
Population stratum hazards by clonal state with credible intervals. No individual-level output.

## 7. Data needed
Biobank blood sequencing with serial draws and registry-linked outcomes; for childhood ALL, neonatal blood spot cohorts (backtracking) [L, PMID:28299660]; occupational cohorts with benzene measurements.

## 8. Explicit statement
Until VALIDATED_EXTERNAL, no personal risk is produced, shown or implied by this card.
