# Family card: long-term survival tail after checkpoint inhibitors and cell therapy

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_immunotherapy_long_term_tail`. Extends `immunotherapy_cell.md`, which stated that no retrieved source showed a survival tail. Sources are PubMed abstracts retrieved in round 2, tier L, abstract only.

## The question
Does a fraction of treated patients stay alive and progression-free for years after immunotherapy, and which lever (c, a cure-fraction mixture, non-proportional hazards, responder heterogeneity) explains it. The slot reports what the abstracts show and what they cannot separate.

## Sources (retrieved, abstract only, tier L)
| PMID | Setting | What the abstract reports | Design, level |
|---|---|---|---|
| 39282897 | advanced melanoma, CheckMate 067, 10-year final | minimum follow-up 10 years; median overall survival 71.9 months (nivolumab plus ipilimumab), 36.9 (nivolumab), 19.9 (ipilimumab); HR for death 0.53 (0.44 to 0.65) and 0.63 (0.52 to 0.76) against ipilimumab; median melanoma-specific survival above 120 months with the combination, 37 % alive at the end; among those alive and progression-free at 3 years, 10-year melanoma-specific survival 96 %, 97 % and 88 % | randomised phase 3, E1 (the 3-year landmark subgroup is conditional on survival to year 3) |
| 25667295 | advanced melanoma, ipilimumab | pooled analysis, 1,861 patients from 12 studies (two phase 3), median overall survival 11.4 months; survival curve began to plateau around year 3, up to 10 years of follow-up; 3-year survival 22 %; with an expanded-access cohort (4,846 patients) plateau at 21 % | pooled prospective and retrospective, E4 |
| 36821768 | refractory large B-cell lymphoma, axicabtagene ciloleucel, ZUMA-1, 5-year | 101 patients, objective response 83 %, complete response 58 %; median follow-up 63.1 months, responses ongoing in 31 %; median overall survival 25.8 months, estimated 5-year overall survival 42.6 %, disease-specific 51.0 %; no new serious events or treatment-related deaths after extra follow-up; protracted B-cell aplasia not required for durable responses; ongoing responses associated with early CAR T-cell expansion | single-arm phase 2, E4 |
| 33264544 | MSI-high colorectal, KEYNOTE-177 | ongoing responses at 24 months in 83 % of pembrolizumab responders versus 35 % with chemotherapy (durability of response, not a survival plateau; read in round 1) | randomised phase 3, E2 |
| 36999993 | large B-cell lymphoma aged 65 or older, ZUMA-7 subgroup | median event-free survival 21.5 versus 2.5 months; grade 3 or worse events 94 % versus 82% (read in round 1) | descriptive subgroup, E2 |

## Lever mapping
Immune clearance c up (`immunotherapy_cell.md`). The tail is the part that c would explain and that other readings also explain:

| Reading | Predicts | Separating observable |
|---|---|---|
| c (sustained immune control) | plateau whose height depends on an immune biomarker; late relapses rare | benefit tied to a biomarker with a plateau only in the positive stratum |
| Cure-fraction mixture | plateau plus a separate short-lived component | mixture fit with a fixed cure fraction that does not change with follow-up |
| Non-proportional hazards | crossing or converging curves, delayed separation | landmark analysis showing the hazard ratio changes with time |
| Responder heterogeneity (selection) | plateau equals the share of a pre-existing sensitive subgroup | pre-treatment marker defining the subgroup, no tail in the rest |
| Conditional-survival selection | high late survival among patients who reached year 3 | the 96 % to 97 % conditional figure is expected from selection alone; compare with unconditional curves |

The conditional 10-year figures (39282897) are descriptive of survivors to year 3 and are not an estimate of the tail for a newly treated patient.

## Evidence level
E1 for melanoma (an ipilimumab-containing randomised trial with 10-year follow-up; the pooled ipilimumab analysis agrees with a plateau). E4 for lymphoma cell therapy (single arm). Weakest source: the single-arm ZUMA-1 5-year result.

## Harms (equal weight)
- Cell therapy: no new serious adverse events or treatment-related deaths after extra follow-up in ZUMA-1 (36821768); grade 3 or worse events 94 % in the older-patient ZUMA-7 subgroup (36999993).
- Combination checkpoint therapy: the 10-year abstract reports survival and durability; its toxicity text was not read. Incidence of immune-related events and late endocrine or organ sequelae: recalled, unretrieved, tier X, not given here.
- Cost of the tail in other terms: B-cell aplasia and hypogammaglobulinaemia after CD19-directed cells are recalled, unretrieved, tier X; the abstract says B cells were detectable in all evaluable patients at 3 years.
- Treatment-free time versus continued therapy: not covered.

## Interactions
Immunosuppressive co-medication and herbal immunomodulators may alter response: tier X, and the only retrieved datum bearing on interaction in the repository is observational (cannabis during nivolumab, response 15.9 % versus 37.5 %, repo review, PMID:30670598, not retrieved here, tier X).

## Time pattern
Delayed benefit, with a plateau after about year 3 in the melanoma sources and a continued-response share of about a third at 5 years in the lymphoma cell-therapy cohort. The pooled data predate combination therapy.

## Refuting observation
A plateau that is as high in biomarker-negative strata as in biomarker-positive strata, or a tail that vanishes when conditional survival is replaced by landmark-matched controls, would refute a c-specific reading. A cure fraction that falls with longer follow-up (late relapses after year 5) would refute the mixture reading; the ZUMA-1 figures (responses ongoing in 31 % at 63 months against a 5-year overall survival of 42.6 %) show that ongoing response and survival differ, so late relapses are possible.

## Data requests
Pooled individual-patient curves with a minimum 5-year follow-up by agent, biomarker and line of therapy; late-toxicity registries; tail estimates in cancers other than melanoma, lymphoma and MSI-high colorectal (none retrieved, for example lung, kidney, bladder).

## Status
PRIOR requested in round 2: three retrieved abstracts bearing directly on a long-term tail (39282897, 25667295, 36821768) and two read earlier. It covers melanoma and lymphoma only; no tail source for other cancers.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
