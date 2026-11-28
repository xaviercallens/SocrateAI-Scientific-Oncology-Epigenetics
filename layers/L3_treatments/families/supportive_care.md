# Family card: supportive care

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. This card has no manifest slot of its own; it is proposed as the new slot `l3_supportive_care` in `results/layers_updates/l3.json` (kind: treatment family, depends on `l3_lever_taxonomy`).

## Lever mapping
Harm-channel reduction (h) and quality of life, not a tumour lever. Supportive care changes how much treatment can be delivered (dose intensity) and how toxicity is managed, which links it to every other card.

## Sources (retrieved in this run, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 20818875 | Early palliative care with standard oncologic care versus standard care in metastatic non-small-cell lung cancer, 151 randomised: quality of life higher (FACT-L 98.0 versus 91.5, P = 0.03), depressive symptoms 16 % versus 38 %, less aggressive end-of-life care (33 % versus 54 %), median survival 11.6 versus 8.9 months (P = 0.02) |
| 29998338 | Acupuncture for aromatase-inhibitor joint pain: see `mindbody_acupuncture.md` |
| 38781520 | Insomnia interventions in cancer: see `mindbody_acupuncture.md` |
| 35834503 | Mindfulness-based interventions for anxiety, depression and fatigue: see `mindbody_acupuncture.md` |

Repo review (tier X here): ginger for nausea, modest effects (`docs/TRAITEMENTS-PAR-CANCER.md` section 1, item 5).

## Evidence level
E2 for early palliative care (single randomised trial, survival difference secondary and a single site setting not assessed in the abstract); E3 for symptom interventions.

## Harms (equal weight)
No harm figure for palliative care is given in the abstract. Symptom interventions carry small harms listed in their cards. Risk of confusing supportive with curative intent: a communication harm, not measured.

## Interactions
Antiemetics, analgesics and herbal antiemetics alter exposure to cancer drugs: recalled, unretrieved, tier X.

## Refuting observation
A larger replication with no survival or quality-of-life difference refutes the single-trial reading.

## Data requests
Replications; dose-intensity delivered with and without supportive programmes.

## Status
DESIGNED (new slot).


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
