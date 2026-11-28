# Family card: immunotherapy and cell therapy

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_conventional_immunotherapy` (PRIOR in the manifest; depends on `l1_immune_layer`).

## Lever mapping
Immune clearance c up (a mapping assumption, not a C2 parameter; see `../README.md`). In C2, clearance is folded into g (`layers/L1_general_biology/README.md`); that is a net-growth reading only. Time pattern as hypothesis: delayed response, possible long tail, strong dependence on biomarker (mismatch repair state, PD-L1). The only retrieved datum bearing on a tail is the 24-month ongoing-response share among responders in KEYNOTE-177 (83 % versus 35 %), which is a durability of response, not a survival-curve plateau. No retrieved source shows a long-term survival tail for checkpoint inhibitors or cell therapy: no retrieved source for the tail.

## Sources (retrieved in this run, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 33264544 | KEYNOTE-177, phase 3 open-label, 307 patients with untreated MSI-H-dMMR metastatic colorectal cancer, pembrolizumab versus chemotherapy: median progression-free survival 16.5 versus 8.2 months, HR 0.60 (0.45 to 0.80), at a median follow-up of 32.4 months; overall response 43.8 % versus 33.1 %; among responders, ongoing responses at 24 months 83 % versus 35 %; grade 3 or higher treatment-related events 22 % versus 66 %; overall survival data immature [L, abstract only, read in repair round 1] |
| 39207778 | Meta-analysis, 9 randomised trials, 5114 patients: neoadjuvant checkpoint inhibitors plus chemotherapy improved pathological complete response in triple-negative disease regardless of PD-L1 (absolute gain above 10 %), in hormone-receptor-positive HER2-negative disease only when PD-L1 positive (+12.2 %), and not in HER2-positive disease |
| 36999993 | ZUMA-7 subgroup aged 65 or older, 109 patients: axicabtagene ciloleucel versus standard of care, median event-free survival 21.5 versus 2.5 months, HR 0.276; grade 3 or more adverse events 94 % versus 82 %; no grade 5 cytokine release or neurologic events |

## Evidence level
E1 to E2 in selected settings; strongly biomarker- and disease-dependent. Subgroup analyses (36999993) are descriptive.

## Harms (equal weight)
Grade 3 or more adverse events were frequent in the cell therapy arm (94 %). Immune-related adverse events of checkpoint blockade: the search for a meta-analysis returned a neoadjuvant efficacy paper, not an incidence source; incidence figures are recalled, unretrieved, tier X, and not given here. Cytokine release and neurologic events are named in 36999993.

## Interactions
Immunosuppressive drugs (corticosteroids, some herbal immunomodulators) may alter response: recalled, unretrieved, tier X. Link to `docs/IMMUNITE-FACTEURS.md` for the repository's own findings on immune markers (lymphopenia effects, E42, E46).

## Refuting observation
Benefit independent of any immune biomarker and with no delayed tail refutes the c mapping. Equal benefit in PD-L1 strata where the meta-analysis shows a difference would refute the biomarker modifier.

## Data requests
Pooled individual-patient survival curves (tail shape), immune-related adverse event incidence by agent, biomarker strata.

## Status
PRIOR retained from the seed: three retrieved sources, abstract only; two report surrogate or subgroup endpoints (pathological complete response, an event-free subgroup). The tail claim is not supported by retrieved evidence.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
