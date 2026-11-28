# Family card: chemotherapy in haematological and germ-cell cancers

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_chemotherapy_haematological_germ_cell`. Sources are PubMed abstracts retrieved in round 2, tier L, abstract only. Equal rigour: benefit and harm are given the same space.

## Scope and what is not covered
Covered by a retrieved source: Hodgkin lymphoma, diffuse large B-cell lymphoma, acute myeloid leukaemia (a non-classical regimen, see below), metastatic germ-cell tumours (prognostic cohort and a survivorship review). Not covered: ovarian cancer, paediatric solid tumours, paediatric leukaemia chemotherapy, myeloma chemotherapy, Burkitt and other lymphomas, gestational trophoblastic neoplasia. For the last one the retrieved Cochrane review found no randomised trial (PMID:26760424), so the evidence level there is E0 for randomised data.

## Lever mapping
Kill of sensitive clones: g_tumour down (a mapping assumption, see `../README.md`, section "Reading the symbols"). Unlike adjuvant breast or colon chemotherapy (`chemotherapy.md`), the outcome in these settings is often a complete and lasting response, so the competing readings are not equal:

| Reading | Predicts |
|---|---|
| Proportional kill of a sensitive fraction (g_tumour) | survival curves keep a constant hazard ratio; residual disease after the course regrows at a rate set by the resistant fraction |
| Cure-fraction mixture (a share of patients has no clone left) | survival curve plateaus; response depth after the first cycles separates plateau from relapse |
| Burden removal N by the first cycles | early step in imaging response, before survival separates |

Time pattern: response during the courses; relapses mostly early; late harm over decades. Whether a plateau is a cure fraction or a very slow clone cannot be separated from the abstracts.

## Sources (retrieved, abstract only, tier L)
| PMID | Cancer | What the abstract reports | Design, level |
|---|---|---|---|
| 33822655 | metastatic non-seminomatous germ-cell tumour | IGCCCG update, outcomes of men treated in the modern era: 5-year overall survival 96 % (good prognosis), 89 % (intermediate), 67 % (poor), against 92 %, 80 % and 48 % in the original publication; 5-year progression-free survival 90 %, 78 %, 54 %; a new lactate dehydrogenase cut-off at 2.5 times the upper limit, age and lung metastases added as adverse factors | prognostic cohort, no comparator arm, E4 |
| 29670654 | testicular cancer survivors | review of toxicities after cisplatin-based chemotherapy and radiotherapy: long-term cardiovascular, neurotoxic, ototoxic, pulmonary, renal, gonadal effects and avascular necrosis named | narrative review, H |
| 31805527 | testicular cancer survivors | survivorship review: number and severity of late outcomes, noncancer mortality and second malignancy remain open questions | review, H |
| 34904799 | diffuse large B-cell lymphoma | POLARIX, 879 patients, polatuzumab vedotin plus R-CHP versus R-CHOP: 2-year progression-free survival 76.7 % versus 70.2 %, HR 0.73 (0.57 to 0.95); 2-year overall survival 88.7 % versus 88.6 %, HR 0.94 (0.65 to 1.37); safety similar | randomised phase 3, E2 (surrogate gain, no survival gain at 28 months) |
| 35830649 | Hodgkin lymphoma, stage III or IV | ECHELON-1, 1334 patients, brentuximab vedotin plus AVD versus ABVD, median follow-up 73 months: HR for death 0.59 (0.40 to 0.88); 6-year overall survival 93.9 % versus 89.4 %; progression-free HR 0.68; second cancers 23 versus 32; febrile neutropenia higher with the brentuximab regimen | randomised phase 3, E1 to E2 |
| 33539742 | Hodgkin lymphoma, early unfavourable | GHSG HD17, PET-guided omission of consolidation radiotherapy after 2 + 2 chemotherapy; the abstract concludes no clinically relevant loss of efficacy; serious adverse events 29 % versus 30 %; acute radiotherapy-linked events dysphagia 6 % versus 2 %, mucositis 2 % versus none | randomised phase 3 non-inferiority, E1 to E2 |
| 32786187 | acute myeloid leukaemia, unfit for intensive chemotherapy | VIALE-A, 431 patients, azacitidine plus venetoclax versus azacitidine plus placebo: median overall survival 14.7 versus 9.6 months, HR 0.66 (0.52 to 0.85); complete remission 36.7 % versus 17.9 %; nausea 44 % versus 35 % (abstract names other grade 3 or more events; figures not read) | randomised phase 3, E2 |

Azacitidine acts as a hypomethylating agent and venetoclax inhibits BCL-2: recalled, unretrieved, tier X; the epigenetic reading ties this row to `layers/L1_general_biology/EPIGENETICS.md`, and the regimen is not a classical cytotoxic. It is kept here because the repository's leukaemia card (`../../L2_cancer_organ_models/cards/leukaemia.md`) places AML genetics and DNMT3A and TET2 clonal states at the centre.

Repo review (tier X): `docs/litterature-par-cancer/conventionnels.md`, section 11, rows for R-CHOP, ECHELON-1 (the retrieved abstract replaces the "not re-read" entry there), CAR T and tisagenlecleucel.

## Evidence level
E1 to E2 for the randomised Hodgkin, DLBCL and AML rows; E4 for germ-cell outcomes (no randomised source retrieved); H for the survivorship rows. Weakest source per row: POLARIX (survival not different at the cut-off), IGCCCG (no comparator).

## Harms (equal weight)
- Acute: febrile neutropenia higher with the brentuximab regimen (35830649); nausea and haematological events with azacitidine plus venetoclax (32786187, figures partly read); radiotherapy-linked mucositis and dysphagia in the standard arm of HD17.
- Late: cardiovascular, neuro-, oto-, pulmonary, renal and gonadal effects after cisplatin-based treatment (29670654); second cancers 23 versus 32 patients between arms (35830649); incidence figures per decade are not in the retrieved abstracts.
- Second cancers and secondary leukaemia after alkylators and etoposide: recalled, unretrieved, tier X.
- Interaction and substitution: see `combinations_interactions.md` and the substitution row of `LEVERS.md` (PMID:28922780, curable disease, pooled over four cancers).

Harms enter as the separate output h, never netted against benefit. Survivors' decades of risk are the reason h needs its own time axis (`../README.md`, harm channel).

## Interactions
Enzyme-inducing herbs lowering exposure to etoposide, vinca or imatinib-type agents: no retrieved human data in these cancers; the St John's wort rows in `combinations_interactions.md` are for irinotecan and imatinib only. Tier X for anything else.

## Refuting observation
Cure-fraction reading: a plateau in the progression-free curve that depends on the clone type, not on the number of cycles, with no plateau in matched non-responders. Proportional reading: a hazard ratio that is constant from the first month to the plateau. Omission of radiotherapy (HD17) is itself a test of the burden-removal reading: an excess of local relapse in the PET-negative omitted arm would refute the "chemotherapy already removed the burden" mapping; the abstract reports no clinically relevant loss.

## Data requests
Individual-patient curves with response depth, clone genetics and minimal residual disease; ovarian and paediatric trial tables; late-effect registries linked to cumulative dose with decades of follow-up; randomised germ-cell data on regimen intensity.

## Status
PRIOR requested in round 2: seven retrieved abstracts, one design per row, abstract only. Scope is haematological and germ-cell only; ovarian and paediatric are stated as uncovered in the slot title. It depends on `l2_testicular_germ_cell`, which is EMPTY, so the status stays at PRIOR at most.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
