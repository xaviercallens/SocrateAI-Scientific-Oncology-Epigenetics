# Family card: combinations, interactions and the harm channel

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_combination_interaction` (DESIGNED in the manifest after the merge).

## What this model is
A set of interaction types between levers and a harm output h, with competing risks. Each interaction row states a hypothesis with its direction, the evidence level, and what would refute it. The model never nets harm into benefit.

## Interaction types
| Type | Mechanism | Example with a retrieved source |
|---|---|---|
| Pharmacokinetic, exposure down | CYP3A4 and P-glycoprotein induction | St John's wort lowers the active irinotecan metabolite SN-38 in cancer patients; listed as contraindicated with irinotecan and imatinib (PMID:15260917, 15350151, reviews, tier L) |
| Pharmacokinetic, direction differs by species | same herb, rat model | co-administered St John's wort lessened irinotecan toxicity and altered pharmacokinetics in rats (PMID:15948034, animal, tier L); the human and animal directions on toxicity are not equal and both are recorded |
| Pharmacodynamic, bleeding | additive effect on haemostasis | alpha-tocopherol plus aspirin increased gingival bleeding (PMID:9920356) |
| Pharmacodynamic, serotonergic | herb with serotonergic drugs | serotonin syndrome reported with SSRIs and St John's wort (PMID:15260917) |
| Adulteration | undeclared drugs in a herbal product | diethylstilbestrol, indomethacin, warfarin in PC-SPES lots (PMID:12208892) |
| Contamination | heavy metals in a preparation | PMID:15598918, 35237422 |
| Cumulative toxicity | overlapping organ toxicity | heart dose from radiotherapy (PMID:23484825) plus cardiotoxic agents: combination hypothesis, no retrieved joint study |
| Substitution | effective care replaced | HR 2.50 for death (PMID:28922780, observational association, residual confounding, substitution in curable disease only) |
| Treatment combination, resistance | two agents against two resistance routes | PMID:23805382 (model; see `resistance_evolution.md`) |

## Harm channel schema
For each row: acute, late, second cancer, interaction, substitution, competing-risk death. The schema is in the updates file under `outputs`. Competing risks are modelled with cause-specific hazards, so a treatment that lowers one cause can raise another (seen in 12393820: fewer breast cancer deaths, more other-cause deaths).

## Evidence level
E4 and E5 for most rows; E1 only where a randomised trial reports harm. The model is a specification.

## Refuting observation
Measured drug levels unchanged in a controlled co-administration refute a pharmacokinetic row. A matched cohort with no bleeding difference refutes the bleeding row.

## Data requests
Prospective exposure registry linking herb and supplement use (with assay) to drug levels and toxicity; a harm table per trial arm.

## Status
DESIGNED: inputs, outputs and acceptance written; sources retrieved but they cover rows, not a fitted model.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
