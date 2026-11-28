Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: kidney (renal cell carcinoma incidence)

Status reading: the manifest holds PRIOR for l5_risk_kidney; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). Its only retrieved prediction sources (see `BASELINES.md`) are a symptom-based model review (prevalent disease, not incidence) and an ancestry-specific polygenic model with no discrimination type stated; no RCC incidence risk model was retrieved. **Needs owner decision to lower l5_risk_kidney to DESIGNED.** Until then read it as DESIGNED. This is a specification, not a model. Tiers: [L] cited and retrieved (abstract only), [X] unverified. Depends on l5_validation_framework, l5_population_baseline, l2_kidney.

## Target and population
Outcome: incident RCC (histology recorded; clear cell as a stratum) over a stated horizon in adults, with death from other causes as a competing event. Population: a cohort with linked cancer registry follow-up.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age, sex | incidence differs by age, sex and geography; more common in men | [L] PMID:36100483, 35819037 |
| Smoking | established risk factor | [L] PMID:30243799, 36100483 |
| Obesity (BMI, waist) | established | [L] PMID:30243799, 36100483 |
| Hypertension and blood pressure | established | [L] PMID:30243799, 36100483 |
| Chronic kidney disease, eGFR | established; kidney injury as under-recognised precursor | [L] PMID:36100483, 38341277 |
| Diabetes, insulin resistance, physical inactivity, environmental and occupational exposure | listed modifiable factors | [L] PMID:40750496, 38341277 |
| Family history and germline variants (VHL, FLCN, FH, BAP1 and others) | predisposition | [L] PMID:40750496 |
| Imaging history (incidental renal masses) | detection channel; creates detection bias | [L] PMID:30243799 |
| Cell-free DNA methylation score | research only | [L] PMID:32572266 (case-control abstract) |

## Existing published models
No RCC incidence risk model was retrieved in this run. The PubMed search for kidney cancer risk prediction returned prediction models for chronic kidney disease and kidney failure (PMID:31703124, 26757465) and for cisplatin acute kidney injury (PMID:38538012); these predict other outcomes and are not RCC risk models. A 2019 review concludes that biomarkers are needed because RCC is rare [L, PMID:30243799]. Prior models recalled from memory are not listed (unretrieved, tier X).

## Proposed model class
Baseline: registry age and sex incidence by histology (l5_population_baseline) multiplied by relative-risk terms from a penalised Cox or Fine-Gray competing-risk model on the factors above, giving absolute risk. If enough events accrue, add gradient-boosted or deep survival models for non-linear terms, compared against the baseline in the same validation. Mechanistic link: a hybrid with the clonal core of l2_kidney (r, g, rho, detection factor) only after l2_kidney is FITTED. Declared failure modes: rare outcome gives few events and unstable calibration; incidental-imaging detection biases the outcome; hereditary carriers form a distinct stratum.

## Validation requirements (frozen before any fit is read)
- Discrimination (C-index or time-dependent AUC at a stated horizon) with confidence intervals; calibration (slope, intercept, calibration plot by decile, observed to expected ratio) on a population with known incidence; decision-curve analysis with a stated harm term for each downstream action.
- Subgroups: age band, sex, ancestry or skin type where relevant, socioeconomic group; performance and calibration shown per subgroup, with a fairness statement.
- Internal validation by bootstrap or cross-validation with all selection steps inside the loop; temporal split; external validation in an independent cohort not used in the fit (policy rule 3 for VALIDATED_EXTERNAL, with an independent human reviewer in the ledger).
- Competing risks (death from other causes) handled explicitly; reporting follows TRIPOD+AI; risk of bias assessed with PROBAST.
- Detection bias: outcomes defined with and without screening-detected cases; sensitivity analysis on lead time and overdiagnosis.

## Outputs with uncertainty (specification only)
Population-level absolute risk by stratum over a stated horizon, with a calibrated interval (bootstrap or conformal), and a "model not applicable" flag when inputs fall outside the training support. No individual-level output is released.

## Release rule
No personal risk is produced before VALIDATED_EXTERNAL on the target population, with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario generator only. Individual questions belong to a physician.

## Data needed
Cohort with blood pressure, BMI, smoking history, kidney function, family history and germline status where available, imaging history, and registry-linked incident RCC with histology and stage; sample size sufficient for the event count the validation card will fix.
