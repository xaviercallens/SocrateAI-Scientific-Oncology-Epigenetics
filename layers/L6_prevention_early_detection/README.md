Drafted 2026-11-28 by a language model, not reviewed by a human.

# Layer 6: prevention and early detection (specification, population-level evidence only)

## Scope
Layer 6 collects, grades and structures population-level evidence on exposures, behaviours, vaccination, screening programmes and chemoprevention that change the incidence, stage at diagnosis or mortality of cancers. It is a registry for evidence and for the data that would improve it. It is research infrastructure and hypothesis generation. It is not a prevention plan, not a screening schedule for a person and not medical advice. Individual questions belong to a physician (`layers/POLICY.md`, rule 1).

## The rule on population evidence
Every item in this layer describes what was found in a studied population (who, where, how many, how long). A relative effect or a number needed to screen is a property of that population and of that study design. It is never a statement about one person. No item in this layer is phrased as an instruction, and none may be turned into one before layer 5 and layer 6 reach VALIDATED_EXTERNAL for the target population, with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis (`layers/POLICY.md`, rule 4).

## Files
| File | Content |
|---|---|
| `GRADING.md` | the grading scheme applied to every item: effect, certainty, harms and overdiagnosis, absolute against relative change, number needed to screen, equity and access, time to benefit |
| `domains/*.md` | one file per domain: tobacco, alcohol, diet and body weight, physical activity, sun and radiation and environment and occupation, infection and vaccination, screening and surveillance, chemoprevention, sleep and shift work and stress, supplements |
| `cards/<cancer>.md` | per-cancer cards (other units; round 2 added cancers with no layer 2 card yet, such as skin non-melanoma, biliary, nasopharynx, sarcoma, anal, testicular); they cite items of the domain files |
| `domains/reproductive_hormonal.md`, `medical_radiation.md`, `air_pollution.md`, `survivorship_second_cancers.md` | round 2 domains: parity, breastfeeding, hormone therapy and oral contraceptives; diagnostic radiation; outdoor air pollution; second cancers and survivorship |
| `domains/interactions.md` | cross-domain interactions (alcohol with tobacco, adiposity with activity, HPV with both), with the additive and multiplicative scales |
| `domains/behaviour_change_implementation.md` | behaviour-change layer: uptake, adherence, implementation and cost-effectiveness for a stratum acting on a pathway |
| `domains/equity_access.md` | subgroup coverage and access evidence, and the `no_data` rule |
| `manifest.json` | slots with honest status; changes go through `results/layers_updates/` |

## Evidence tiers used here
[A] kernel-checked, [C] computed and audited in this repository, [L] cited and retrieved in this run (PubMed abstract, abstract-only unless stated), [X] unverified (recalled, unretrieved, or inferred). Every number in a domain file carries a tier. Abstract-only reading is the default and is stated.

## Domain status table
| Domain | Slot | Retrieved sources in this run | Reading status | Strongest design present |
|---|---|---|---|---|
| Tobacco | l6_tobacco_alcohol | 2 plus 2 attributable-burden papers | abstract-only | cohort meta-analysis, burden model |
| Alcohol | l6_tobacco_alcohol | 3 | abstract-only | cohort meta-analysis |
| Diet and body weight | l6_diet_weight_activity | 4 | abstract-only | cohort, meta-analysis, umbrella review |
| Physical activity | l6_diet_weight_activity | 1 plus 1 mechanism trial review | abstract-only | pooled cohorts |
| Sun, radiation, environment, occupation | l6_environment_occupation_sun | 3 | abstract-only | one randomised trial (sunscreen, small) |
| Infection and vaccination | l6_infection_vaccination | 6 | abstract-only | randomised trials, registry cohort |
| Screening and surveillance | l6_screening_programmes | 5 | abstract-only | randomised trials, Cochrane reviews |
| Chemoprevention | l6_chemoprevention | 3 plus repository reviews | abstract-only | randomised trial, guideline |
| Sleep, shift work, stress | l6_sleep_shift_stress | 2 | abstract-only | observational only |
| Supplements | l6_supplements | 3 | abstract-only | randomised trials |
| Reproductive and hormonal | l6_reproductive_hormonal | 8 | abstract-only | individual-participant meta-analysis, umbrella review |
| Medical radiation | l6_medical_radiation | 3 | abstract-only | registry cohorts, review |
| Air pollution | l6_air_pollution | 4 | abstract-only | cohort meta-analyses |
| Survivorship and second cancers | l6_survivorship_second_cancers | 6 | abstract-only | randomised-trial meta-analyses (cessation), dose-response review |
| Interactions | l6_interactions | 6 | abstract-only | pooled cohorts, case-control |
| Behaviour change and implementation | l6_behaviour_change | 10 | abstract-only | network meta-analysis of randomised trials, economic reviews |
| Equity and access | l6_equity_access | 7 | abstract-only | systematic reviews |

## Behaviour change, implementation and cost-effectiveness (how a stratum acts on a pathway)
The gates below say when a pathway may be shown. They do not say how many people in a stratum take it, keep it up, or at what cost. `domains/behaviour_change_implementation.md` holds that part. In the pathway table, step 4 (absolute change) is multiplied by uptake and adherence for the stratum, with uptake taken from programme data by subgroup (`domains/equity_access.md`) and adherence modelled as a decay over time. Effects of nudges and outreach are measured on uptake, not on cancer. Cost-effectiveness is an output only where cost, utility and horizon exist for the target health system. Interactions between exposures (`domains/interactions.md`) enter at step 4 as joint strata.

## How layer 5 strata would drive pathways once validated
This is a specification of an interface, not a function in use. Layer 5 produces, per cancer, a calibrated absolute risk for a defined population stratum with an uncertainty interval (conformal or Bayesian credible). Layer 6 would map a stratum to a candidate pathway only through the following gates, each checked mechanically before any pathway is shown.

| Step | Input | Gate before the step may run |
|---|---|---|
| 1. stratum definition | layer 5 model card (cancer, age band, sex, exposures, family history, markers) | layer 5 slot at VALIDATED_EXTERNAL with human reviewer in the ledger; calibration slope and subgroup table published |
| 2. baseline absolute risk | stratum absolute risk over a stated horizon | interval width stated; coverage of the interval checked on the external cohort |
| 3. candidate items | domain items with a relative effect and certainty grade | `GRADING.md` fields complete, benefit and harm at equal weight |
| 4. absolute change | baseline risk multiplied by (1 minus relative effect), harms added with the same denominators | harms and overdiagnosis estimate present for the stratum, or the item is shown as "harms unquantified" |
| 5. number needed to screen or treat | inverse of the absolute change, with interval | time to benefit shown beside it; competing mortality included for older strata |
| 6. equity and access check | uptake, coverage and performance by subgroup | a subgroup with no performance data is flagged, not extrapolated |
| 7. output | a population-level scenario table by stratum | owner gate in `program/LAYERS-GOAL.md` before any output other than a specification |

Until step 1 passes, the table above has no input and the layer produces population scenarios only: expected cases averted per 100,000 in a stated population under a stated uptake, with every assumption listed.

## Data that would move the layer (open requests)
1. Randomised or target-trial-emulated estimates of behaviour change (weight, alcohol, activity) on incidence, not association only.
2. Screening trials with overdiagnosis measured on the same denominator as mortality, by age and risk stratum.
3. Harm data for every item that has benefit data (bleeding, false positives, biopsies, treatment of indolent disease, adverse events of eradication and vaccination).
4. Subgroup performance by ancestry, sex, socio-economic position and region.
5. Long follow-up for time to benefit.

New cohorts and protocols enter through `layers/intake/`.
