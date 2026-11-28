Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: melanoma (cutaneous melanoma incidence)

Status reading: the manifest holds PRIOR for l5_risk_melanoma; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). The PRIOR is not supported by this card at the repository's two-independent-source bar (see the repair note and the source tiers below). **Needs owner decision to lower l5_risk_melanoma to DESIGNED.** Until then read it as DESIGNED. This is a specification, not a model. Tiers: [L] cited and retrieved (abstract only), [X] unverified. Depends on l5_validation_framework, l5_population_baseline, l2_melanoma.

> Repair note r1: the manifest status of l5_risk_melanoma is PRIOR with 6 PMID or DOI entries, of which 2 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Two or fewer independent entries: the PRIOR rests on thin independent support; owner may lower it.

## Target and population
Outcome: incident invasive cutaneous melanoma, with thickness recorded (thin, 0.8 mm or less, versus thicker) so that thin-lesion detection is separated from thick-lesion incidence; in situ melanoma as a separate outcome. Competing event: death from other causes. Population: adults in a cohort with registry follow-up.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age, sex | rates differ by age and sex; reversal after about age 40 | [L] PMID:32346751 |
| Ultraviolet exposure history (sunburns, sunbed use, solar damage, residence) | UV causes most melanoma (PAF 76.39% to 86.13% by age group globally) | [L] PMID:40421619, 29659012 |
| Pigmentation (skin, hair, eye colour, freckles) | phenotype risk factors | [L] PMID:32346746, 32346751 |
| Number of common and atypical naevi | most frequent predictor in published models (35 models, 78%) | [L] PMID:33126677 |
| Family history, CDKN2A and other germline genes, polygenic scores | pigmentation, naevus and telomere genes by GWAS | [L] PMID:32346746 |
| Immunosuppression, prior skin cancer | recalled, unretrieved | [X] |
| Skin examination history | detection channel | [L] PMID:19609948 |

## Existing published models
| Model or review | What was retrieved | Validation status as retrieved |
|---|---|---|
| Systematic review of melanoma risk prediction models | 40 studies, 46 models, 35 different risk factors; internal validation in 45% of studies, external validation in only 6; discrimination assessed in 29, calibration and clinical usefulness rarely reported; direct comparison hardly possible | [L] PMID:33126677 (abstract only); the review recommends uniform methodological and reporting standards |
| Case-control logistic regression and alternating decision tree models with a melanoma risk score (697 participants, 341 cases) | strongest ORs for sunbed use, severe solar damage, hair colour and naevus counts | [L] PMID:25181836 (abstract only); single-population case-control, cross-validation or Hosmer-Lemeshow only |
No model is named here as validated for this repository.

## Proposed model class
Absolute risk from registry age and sex baseline hazard times relative-risk terms (penalised Cox or Fine-Gray with competing risks). Where images are available, a separate image-derived naevus-phenotype feature from a validated detector may be added as an input, with its own validation. Mechanistic hybrid with l2_melanoma after that slot is FITTED (the self-report fit failed a safeguard, see the L2 card). Declared failure modes: case-control derivation gives biased absolute risk; thin-lesion incidence reflects screening; skin type dependence needs subgroup calibration; self-reported sun exposure has recall bias.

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
Cohort with sunburn and sunbed history, naevus counts by examination, pigmentation, family history and genotype where consented, and registry-linked melanoma with thickness; sample sizes by skin type to allow subgroup calibration.
