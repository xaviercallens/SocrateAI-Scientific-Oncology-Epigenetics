# Family card: repurposed drugs and supplements

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slots: `l3_repurposed_aspirin_nsaid` (FITTED, ledger rows C-085, C-088, C-089), `l3_repurposed_other` (PRIOR). Neither status changes here.

## Lever mapping
The card holds two different questions, kept apart here. (a) Chemoprevention, incidence in healthy people, the only setting the C2 multiplier can address: aspirin as a promotion reading, a multiplier on g_tumour-like growth with a delay and an age limit, a descriptive consistency read and not a test, with no discrimination from a constant effect (C-085, C-088, C-089, X-015; `program/CLAIMS.psv`). (b) Adjuvant, recurrence after diagnosis in PIK3CA-selected patients (ALASCCA) and metformin in breast adjuvant (MA.32): no model lever exists, because PIK3CA state is not a state of C2. ALASCCA cannot test the C2 multiplier. The PIK3CA modifier would need a new state. Metformin, statins, vitamin D, sirolimus: design-only screens (X-012, X-013, X-014, X-016). Antioxidant supplements: g up in smokers per repo review.

## Sources (retrieved in this run, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 40961426 | ALASCCA, double-blind, aspirin versus placebo for 3 years in PI3K-pathway-altered colorectal cancer: 3-year recurrence 7.7 % versus 14.1 %, HR 0.49 (0.24 to 0.98) in PIK3CA exon 9 or 20; HR 0.42 in other PI3K alterations; secondary endpoint 3-year disease-free survival in the primary group 88.5 % versus 81.4 %, HR 0.61 (0.34 to 1.08), interval crosses 1, and 89.1 % versus 78.7 %, HR 0.51 (0.29 to 0.88) in the other group; severe adverse events 16.8 % versus 11.6 %; the abstract's funding line: Swedish Research Council and others (abstract re-retrieved in repair round 2, tier L) |
| 35608580 | MA.32 metformin: no difference in invasive disease-free survival events in the ER/PgR-positive group (2.78 versus 2.74 per 100 patient-years) |
| 9920356 | ATBC substudy: alpha-tocopherol plus aspirin raised gingival bleeding; more deaths from haemorrhagic stroke among alpha-tocopherol recipients in the ATBC Study |
| 14769738 | ATBC: vitamin E and beta-carotene did not change overall pneumonia incidence; effects differed by age at smoking initiation (not a cancer-repurposing source; kept as a recorded retrieval, withdrawn from the slot evidence list in repair round 1) |

Repo review (tier X here): CAPP2 HR 0.65, WHS HR 0.58 after 10 years, ASPREE-XT colorectal HR 1.01, ASPREE bleeding HR 1.38, ATBC lung +18 %, CARET RR 1.28, SELECT prostate HR 1.17 (`docs/litterature-par-cancer/inflammation-aspirine.md`, `docs/litterature-alternatifs/plantes.md`). Not retrieved here; the ATBC lung cancer primary result is recalled in the review, unretrieved by me.

## Evidence level
E2 for aspirin in a biomarker subgroup; E1 null for metformin in breast adjuvant; E1 harm for high-dose beta-carotene per repo review (tier X here).

## Harms (equal weight)
Aspirin: severe adverse events higher in the ALASCCA aspirin arm; bleeding in other trials (repo review). Vitamin E with aspirin: bleeding tendency (9920356). Beta-carotene and vitamin E in smokers: harm direction per repo review. Metformin: no harm figure retrieved.

## Interactions
Aspirin with vitamin E: additive bleeding hypothesis from a retrieved abstract (see `combinations_interactions.md`).

## Refuting observation
A colorectal aspirin effect independent of age, delay and PIK3CA state refutes the current multiplier shape. ASPREE-XT null (repo review) already restricts the age range; a new null in the PIK3CA-defined stratum would remove the subgroup reading.

## Data requests
WHS Appendix Table 2 and ASPREE Figure 3 age strata (manifest request); trial counts for vitamin D, sirolimus per X-012 to X-016.

## Status
Statuses unchanged. FITTED for the aspirin slot means a descriptive fit that reproduces the published curves no better than a constant effect; it is not a validation (stated in the slot acceptance in `manifest.json` and in `../README.md`, since `layers/STATUS.md` is generated and cannot carry a note). For `l3_repurposed_other`, PMID:14769738 (vitamin E and beta-carotene on pneumonia incidence) is not a cancer-repurposing source and is withdrawn from the evidence list; the remaining retrieved sources are MA.32 (breast adjuvant, one abstract), ALASCCA (colorectal adjuvant, assigned to the aspirin slot) and ATBC bleeding (9920356, a harm source). Needs owner decision whether `l3_repurposed_other` keeps PRIOR.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
