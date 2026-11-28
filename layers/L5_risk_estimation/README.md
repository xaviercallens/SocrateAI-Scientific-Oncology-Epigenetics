# Layer 5: risk estimation per cancer

Drafted 2026-11-28 by a language model, not reviewed by a human.

## Scope
This layer holds specifications and validation rules for cancer-specific probability models. It does not hold a risk calculator.
Policy rule 4 (`layers/POLICY.md`) applies: no output of this layer is presented as a risk or a recommendation for a person before VALIDATED_EXTERNAL on the target population, with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis. Until then every output is a specification or a population-level scenario.

Not in scope: diagnosis, treatment, dose, any individual figure, any instruction to a person.

## Files
| file | content |
|---|---|
| `METHODS.md` | methods stack: when to use, data needs, failure modes, validation each needs, retrieved sources with tiers |
| `VALIDATION.md` | reporting, calibration, discrimination, decision curves, subgroups, external and temporal validation, drift, release gate |
| `MODEL_CARD_TEMPLATE.md` | what every per-cancer card in `cards/` states before any fit |
| `VALIDATION_CARD_TEMPLATE.md` | what a validation card states; a manifest slot above PRIOR must point to one |
| `BASELINES.md` | published model baselines retrieved per cancer, with what each is and is not (round 2) |
| `CROSSCUT.md` | competing-risk and multistate integration, multi-cancer joint risk, fairness and ancestry calibration, risk updating over time, sex-specific variants (round 2) |
| `cards/<cancer>.md` | per-cancer model cards (other units) |
| `../../sim/layers_l5_calibration_sketch.py` | synthetic sketch of calibration slope, Brier score and a conformal set (self-test) |

## Model-card schema (fields, all required)
1. `cancer`, `target_population`, `intended_use` (research question, never a person-level use).
2. `outcome` (definition, horizon, competing events), `time_origin`, `censoring`.
3. `predictors` (name, source, timing, measurement error), `excluded_predictors` and why (leakage, post-baseline).
4. `data_sources` (cohort or registry, years, ancestry and sex mix, linkage), request ids in `layers/intake/`.
5. `method` (a row of `METHODS.md`), `baseline` model (registry age-sex incidence, slot `l5_population_baseline`), `penalisation`, `tuning`.
6. `sample_size` justification (events per parameter and the precision target for the calibration slope).
7. `uncertainty` method (bootstrap, Bayesian posterior, conformal) and what it covers.
8. `validation_plan` (internal, temporal, external, subgroups) frozen before data are read.
9. `harms` (false reassurance, false alarm, overdiagnosis, inequity) and `not_for` (uses ruled out).
10. `status`, `tier` per number, `reviewer`.

## Release gate (matches policy rule 4)
A model may leave the state "specification" only when a validation card exists with every row of the gate table in `VALIDATION.md` met on an independent cohort of the target population, the rule frozen before the data were read, a ledger row of tier C, and a human reviewer other than the author in the ledger. Even then, release is an owner gate (`program/LAYERS-GOAL.md`).

## Status in the manifest
`l5_validation_framework` and `l5_methods_stack` are frameworks, not models. They reach PRIOR when their sources are retrieved and tiered (done in `METHODS.md` and `VALIDATION.md`, abstract-only). They never become FITTED: nothing is fitted here.

## Baseline slot and independence of sources (added in repair round 1)
`l5_population_baseline` is PRIOR in the manifest from the seed with tier C, but its only evidence is one ledger row about colorectal incidence (C-085, an aspirin consistency read on SEER colorectal data) and it depends only on `l2_colorectal`. No registry table for the other cancers, no computation across cancers and no retrieved registry source supports it. Read it as colorectal only, tier C for that one fit, and as an unsupported seed for every other cancer. Cards in layers 5 and 6 must not cite it as a ready baseline for all cancers; it needs owner decision to lower to DESIGNED, and the registries to fill it (SEER, NORDCAN, ECIS, CI5, GLOBOCAN, the French registries) are listed as candidate sources in `../intake/COHORTS.psv`.

PRIOR for a risk-model slot should rest on at least two sources not used by the layer 2 slot of the same cancer and at least one describing a prediction model. Each PRIOR card carries a repair note with the independent-source count. Leukaemia (0 independent of layer 2, no prediction model retrieved) and glioma (1) do not meet that bar and need owner decision to lower.


## Round 2 additions
Slots added in the updates file: `l5_published_baselines`, `l5_competing_multistate`, `l5_multicancer_joint`, `l5_fairness_ancestry_calibration`, `l5_risk_updating_landmark`, `l5_sex_specific_variants`. Specifications are in `CROSSCUT.md`; retrieved baselines are in `BASELINES.md`. Four cards (prostate, ovary, oesophagus, kidney) rise from DESIGNED to PRIOR on two retrieved prediction-model sources each; five stay DESIGNED because fewer than two such sources were retrieved (stomach, cervix, bladder) or none (thyroid, lymphoma). The multi-cancer joint slot has no retrieved source and is DESIGNED only.

## Repair round 2: what PRIOR means here, and open owner decisions
- **PRIOR in layers 5 and 6 means "named and sourced as a concept", not a usable prior.** No L5 slot holds a number a model could take as a prior. The only FITTED rows in the repository outside layer 5 are descriptive (colorectal engine, aspirin consistency reads).
- **Status disputes (an author cannot lower a status; the owner decides):** `l5_population_baseline` (evidence is one colorectal ledger row, C-085; no retrieved source; read as DESIGNED), `l5_risk_leukaemia` and `l5_risk_glioma` (below the independence bar), `l5_risk_myeloma` (review), `l5_risk_kidney` (no incidence model retrieved), and the cards whose own header reads DESIGNED (list in `results/layers_updates/repair_r2.json` notes). The acceptance field of each slot carries the same disclosure.
- **Cards that name `l5_population_baseline` as the baseline** name a planned registry table. No such table exists for any cancer but colorectal (a consistency read, not a baseline). Do not read those lines as a filled baseline.
- **Executable checks:** `l5_calibration_sketch` plants each defect it then detects (overconfident slope, intercept drift, label-coverage trap, naive 1-KM against cumulative incidence). Gate G7 (subgroup and fairness, `VALIDATION.md`) has one planted-case executable check since repair round 2 (a score miscalibrated in one group only; the per-group intercept finds it, the pooled intercept dilutes it, a null world does not trigger). It is not a fairness analysis. A screening-detected-outcome (lead-time) case is still open.
- **Methods toys** (`../../sim/layers_ml_toys.py`) show that failure modes are detectable in worlds built to contain them. They are not evidence that a method works on real data.
