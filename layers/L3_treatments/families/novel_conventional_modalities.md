# Family card: newer conventional modalities (ADC, CAR T and bispecifics, radioligand, proton and SBRT)

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slots: `l3_adc`, `l3_cart_bispecific`, `l3_radioligand`, `l3_proton_sbrt`. Sources are PubMed abstracts retrieved in round 2. Every figure in the rows below is [L, abstract only] unless a row says otherwise; the tier is stated here once and applies per row. Lever symbols are mapping assumptions, not C2 parameters (`../README.md`).

## 1. Antibody-drug conjugates (slot `l3_adc`)
Lever: g_tumour down in an antigen-defined subgroup, with delivery of a cytotoxic payload by an antibody (mechanism recalled, unretrieved, tier X). The lever depends on antigen expression, so the biomarker is the modifier.

| PMID | Setting | What the abstract reports | Level |
|---|---|---|---|
| 36495879 | HER2-positive metastatic breast, DESTINY-Breast03 update, trastuzumab deruxtecan versus trastuzumab emtansine | significant overall survival improvement with deruxtecan (figures in the full abstract, not copied here); grade 3 or worse events 56 % versus 52 %; drug-related interstitial lung disease or pneumonitis 15 % versus 3 %, no grade 4 or 5 | E1 to E2 |
| 35830649 | Hodgkin lymphoma, brentuximab vedotin plus AVD versus ABVD | HR for death 0.59 (0.40 to 0.88), 6-year overall survival 93.9 % versus 89.4 %; second cancers 23 versus 32; febrile neutropenia higher | E1 to E2 |
| 34904799 | DLBCL, polatuzumab vedotin plus R-CHP versus R-CHOP | progression-free HR 0.73 (0.57 to 0.95); overall survival HR 0.94 (0.65 to 1.37) | E2 |

Harm: pneumonitis is a payload-specific class signal in the breast trial (15 % against 3 %), not a generic cytotoxic harm. The ADC row tests the mapping "the conjugate adds kill beyond the antibody": the refuting observation is equal benefit in antigen-negative strata. Not retrieved: ADCs in urothelial, lung, ovarian, cervical and gastric cancer.

## 2. CAR T cells and bispecific T-cell engagers (slot `l3_cart_bispecific`)
Lever: immune clearance c up by redirecting T cells, with a fast response and, in a subset, a tail (`immunotherapy_long_term_tail.md`).

| PMID | Setting | What the abstract reports | Level |
|---|---|---|---|
| 36999993 | large B-cell lymphoma, aged 65 or older, axicabtagene ciloleucel versus standard of care (ZUMA-7 subgroup) | median event-free survival 21.5 versus 2.5 months, HR 0.276; grade 3 or worse events 94 % versus 82 %; no grade 5 cytokine release or neurologic events | E2, descriptive |
| 36821768 | refractory large B-cell lymphoma, ZUMA-1, 5 years | 5-year overall survival 42.6 %; responses ongoing in 31 %; no new serious events | E4 |
| 36507690 | relapsed large B-cell lymphoma, glofitamab (CD20 x CD3) | complete response 39 % at median 12.6 months; 35 % complete response in those with previous CAR T; 78 % of complete responses ongoing at 12 months; cytokine release syndrome 63 %; grade 3 or worse events 62 %; discontinuation for adverse events 9 % | single arm, E4 |
| 34388396 | relapsed myeloma, teclistamab (BCMA x CD3), phase 1 | overall response 65 % at the recommended dose; 85 % of responders continuing after 7.1 months; early follow-up | single arm, E4 |
| 39778168 | relapsed myeloma, talquetamab plus teclistamab | response 78 % across doses, 80 % at the recommended regimen; 18-month continued response 86 % at that regimen; grade 3 or 4 events 96 %, grade 3 or 4 infections 64 %; cytokine release syndrome, neutropenia, taste changes | single arm, E4 |

Harm at equal weight: cytokine release, neurological events, infections and prolonged cytopenias are the class harms; the infection rate in 39778168 (64 % grade 3 or 4) is the largest retrieved figure. Late and secondary-malignancy data after T-cell products: not retrieved (tier X). Several rows are single arm: no counterfactual, so no lever claim beyond "response occurs". Time pattern: response in weeks (median time to complete response 42 days with glofitamab), durability after.

## 3. Radioligand therapy (slot `l3_radioligand`)
Lever: local kill by targeted radiation (N and g_tumour on receptor-expressing lesions), with the uptake imaging acting as a biomarker. Harm channel includes marrow dose.

| PMID | Setting | What the abstract reports | Level |
|---|---|---|---|
| 34161051 | metastatic castration-resistant prostate cancer, 177Lu-PSMA-617 plus standard care (VISION), 831 randomised | imaging-based progression-free survival 8.7 versus 3.4 months, HR 0.40; overall survival 15.3 versus 11.3 months, HR 0.62 (0.52 to 0.74); grade 3 or worse events 52.7 % versus 38.0 %; quality of life not adversely affected | randomised phase 3, E1 to E2 |
| 34793718 | midgut neuroendocrine tumours, 177Lu-Dotatate (NETTER-1), final analysis | overall survival not significantly improved: 48.0 versus 36.3 months, HR 0.84 (0.60 to 1.17), P = 0.30; grade 3 or worse treatment-related serious events in 3 of 111; myelodysplastic syndrome in 2 of 111, one death | randomised phase 3, E2 (the primary endpoint was progression-free survival; overall survival was a key secondary) |

The two rows disagree on survival: a progression benefit in both, a survival gain only in the prostate trial. The model should not carry "radioligand extends survival" across tumour types. Late risk (marrow, kidney, salivary gland) beyond the MDS signal: not retrieved.

## 4. Proton therapy and stereotactic radiotherapy (slot `l3_proton_sbrt`)
Lever: the same burden removal N and local kill as conventional radiotherapy, with the harm term h shifted by lower dose to normal tissue (proton) or by large dose per fraction (SBRT, SABR). The retrieved trials are mostly non-inferiority or phase 2; none is a modality-level proof that lower integral dose lowers late harm.

| PMID | Setting | What the abstract reports | Level |
|---|---|---|---|
| 39413377 | localised prostate, SBRT versus conventional or moderate hypofractionation, 874 men | 5-year freedom from failure 95.8 % versus 94.6 %, non-inferior (unadjusted HR 0.73, 90 % CI 0.48 to 1.12) | E2 |
| 37478883 | early-stage lung, SABR with or without nivolumab, randomised phase 2 | event-free survival higher with nivolumab; no grade 3 or worse SABR event; grade 3 immune-related events 15 % | E2 |
| 38423047 | primary kidney, SABR single arm | no local failure; grade 3 events 1 to 6 % each | E4 |
| 35802849 | solid-tumour leptomeningeal metastases (lung and breast), proton craniospinal irradiation versus photon involved-field, 63 patients, randomised phase 2 | CNS progression-free survival 7.5 versus 2.3 months; overall survival 9.9 versus 6.0 months; grade 3 or 4 toxicity not different (P = 0.19) | E2, small, interim analysis |
| 37164774 | sinonasal, particle beams among the options, non-randomised | 5-year progression-free survival 38 % | E4 |

Weakness: protons are compared with photons in only one retrieved trial, in a palliative setting and at an interim analysis. The retrieved evidence does not support a protons-reduce-late-harm statement; the late-harm outcome needs decades of follow-up. Refuting observation: no difference in late toxicity between proton and photon arms at matched tumour control.

## Evidence level and status
Per slot: ADC PRIOR (three retrieved abstracts, two randomised phase 3 trials in two cancers); CAR T and bispecific PRIOR (five abstracts, one randomised subgroup, four single-arm); radioligand PRIOR (two randomised phase 3 trials, different tumours, different survival result); proton and SBRT PRIOR (five abstracts, two randomised). The matrix (`../MATRIX.md`) lists cancers with no retrieved source.

## Data requests
Individual-patient data with antigen expression by arm for ADCs; long-term infection and secondary-malignancy registries for T-cell redirection; dosimetry and marrow dose with outcome for radioligands; proton versus photon late-toxicity trials with pre-registered endpoints.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.

## Harm (summary heading added in repair round 2)
Acute: pneumonitis with deruxtecan (15 % against 3 %), cytokine release and infections with T-cell redirection, grade 3 or worse events 52.7 % against 38.0 % with 177Lu-PSMA-617. Late and second cancer: myelodysplastic syndrome 2 of 111 after 177Lu-Dotatate; other late effects harms unquantified in the retrieved abstracts. Interaction, substitution or delay, contamination: not applicable or not retrieved. Details are in each section above.
