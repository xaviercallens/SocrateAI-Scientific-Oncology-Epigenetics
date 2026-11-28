# Family card: resistance and evolutionary therapy

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_resistance_evolution` (DESIGNED in the manifest after the merge; depends on `l1_clonal_core`).

## Model
Two or more clone classes: sensitive (S) and resistant (R, possibly several, with cross-resistance matrix). State: sizes of S and R, growth rates, switching rate between them, cost of resistance, drug effect as a function of schedule. This extends the C2 net-growth term g to g_S(u) and g_R(u) where u is the treatment input. It does not exist as code in the repository yet.

## Sources (retrieved in this run, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 23805382 | Mathematical model of lesion dynamics under targeted therapy, fitted to 20 melanoma patients on vemurafenib then applied to other cancers: dual therapy gives long-term control in most patients if no single mutation causes cross-resistance; triple therapy needed with large burden; simultaneous dosing beats sequential. Model result, not a trial |
| 29180633 | Adaptive abiraterone in metastatic castration-resistant prostate cancer: simulations show strong selection for androgen-independent cells under standard dosing; pilot trial, 11 patients, 10 of 11 kept stable oscillation, median time to progression at least 27 months, cumulative drug use 47 % of standard; compared with published and contemporaneous populations, not randomised |

## Evidence level
E5 (model) and E3 (11-patient single-arm pilot). No randomised evidence retrieved.

## Harms (equal weight)
Adaptive schedules rely on frequent tumour-burden measurement and a rule for stopping and restarting; a failure of the rule lets the tumour grow untreated, a harm that the pilot's small size cannot bound. Cumulative toxicity is lower with less drug in the pilot, which is a benefit and an untested assumption in other settings.

## Interactions
Any interacting agent that lowers drug exposure (see `combinations_interactions.md`) shifts the S and R balance in the model; the sign depends on the cross-resistance structure.

## Refuting observation
Measured resistant fraction before therapy that does not predict time to regrowth refutes the pre-existing-resistance assumption. An adaptive arm with shorter progression-free time than continuous dosing in a randomised comparison refutes the adaptive benefit.

## Fitting plan (not done)
Simulation-based inference and hierarchical Bayesian fitting on serial cfDNA and imaging; model comparison against a single-clone g model; identifiability warning: individual division and death rates are not identified from age or burden curves alone (L1 README).

## Data requests
Serial tumour burden and clone fractions per patient under known schedules; randomised adaptive versus continuous schedules.

## Status
DESIGNED: inputs, outputs, acceptance written; two retrieved sources (model and pilot), no fit.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
