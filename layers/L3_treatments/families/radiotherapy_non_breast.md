# Family card: radiotherapy outside breast

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_radiotherapy_non_breast`. Extends `radiotherapy.md`, which is breast only and carries a breast bias that this card is meant to correct. Sources are PubMed abstracts retrieved in round 2, tier L, abstract only.

## Lever mapping
Burden removal N plus local kill on the irradiated volume (a g_tumour term, mapping assumption). Harm channel h carries a dose-dependent late term on the normal tissue inside the field. Site changes the normal tissue and therefore the shape of h: heart in breast (`radiotherapy.md`), rectum and bladder in pelvis, brain tissue in glioma, kidney function in renal SABR.

Modality sub-types handled here as variants of the same lever: conventional fractionation, hypofractionation, stereotactic body radiotherapy and ablative radiotherapy (SBRT, SABR), particle beams. Proton and SBRT trials have their own slot (`l3_proton_sbrt`, `novel_conventional_modalities.md`); the same abstracts are listed there only by reference.

## Sources (retrieved, abstract only, tier L)
| PMID | Site | What the abstract reports | Design, level |
|---|---|---|---|
| 39413377 | prostate | PACE-B, 874 men with localised disease, SBRT (a five-fraction schedule; the dose figure is in the source) versus conventional or moderately hypofractionated radiotherapy, no androgen deprivation: 5-year freedom from biochemical or clinical failure 95.8 % versus 94.6 %, unadjusted HR 0.73 (90 % CI 0.48 to 1.12), non-inferiority met (P = 0.004). Late grade 2 or worse toxicity figures were cut off in the retrieved text and were not read | randomised phase 3 non-inferiority, E2 |
| 35405085 | prostate, metastatic | PEACE-1, 2 x 2 design, radiotherapy of the primary as one factor with abiraterone as the other; the abiraterone result is the abstract's main reported result (grade 3 or worse events 63 % versus 52 % in the docetaxel population, hypertension 22 % versus 13 %); the radiotherapy factor result was not read | randomised phase 3, background only |
| 33301740 | rectal | RAPIDO, short-course radiotherapy then chemotherapy then surgery versus chemoradiotherapy, surgery and optional adjuvant chemotherapy: lower probability of disease-related treatment failure in the experimental arm; treatment-related deaths 4 versus 4 | randomised phase 3, E1 to E2; the gain is read by the authors as likely due to preoperative chemotherapy, not to the radiotherapy schedule |
| 15758009 | glioblastoma | radiotherapy plus temozolomide versus radiotherapy alone, 573 patients: median survival 14.6 versus 12.1 months, HR 0.63 (0.52 to 0.75); 2-year survival 26.5 % versus 10.4 %; grade 3 or 4 haematological toxicity 7 % with temozolomide | randomised phase 3, E1 (radiotherapy is the backbone in both arms; the trial tests the added drug) |
| 19001332 | cervix | individual-patient meta-analysis, 13 trials: chemoradiotherapy versus the same radiotherapy, 6 % absolute improvement in 5-year survival, HR 0.81; larger benefit in two trials with chemotherapy after chemoradiotherapy; benefit with platinum (HR 0.83) and non-platinum regimens (HR 0.77); suggestion that benefit differs by stage; acute haematological and gastrointestinal toxicity is reported in the abstract (figures not read) | meta-analysis, E1 |
| 37478883 | lung, early stage | SABR with or without nivolumab, randomised phase 2: 4-year event-free survival higher with SABR plus nivolumab (the abstract gives P = 0.0080, HR confidence interval 0.22 to 0.80); no grade 3 or worse event linked to SABR; grade 3 immune-related events in 15 % of the nivolumab arm, no grade 3 pneumonitis | randomised phase 2, E2 |
| 38423047 | kidney | FASTRACK II, single-arm phase 2 of SABR for primary renal cell cancer in patients not undergoing surgery: no local failures and no cancer-related deaths at the reported follow-up; grade 3 events nausea and vomiting 4 %, pain 6 %, colonic obstruction 3 %, diarrhoea 1 %; no grade 4 or treatment-related deaths | single arm, E4 |
| 37164774 | head and neck, sinonasal | SINTART 1, non-randomised phase 2, induction chemotherapy then surgery or photon, proton or carbon-ion radiotherapy, 35 evaluable patients: 5-year progression-free survival 38 %, overall survival 46 %; volumetric response to induction predicted outcome | single arm, E4 |

## Evidence level
E1 for glioblastoma (backbone with an added drug) and cervix chemoradiotherapy; E1 to E2 for rectal; E2 for prostate SBRT and lung SABR; E4 for kidney and sinonasal. This is not a modality-level E1: only one of these abstracts is a head-to-head test of radiotherapy against its absence in the site, and none repeats the breast pattern (recurrence reduction translating to death reduction in a meta-analysis).

## Harms (equal weight)
Acute: haematological and gastrointestinal toxicity of chemoradiotherapy (19001332, figures not read); renal SABR grade 3 events listed above (38423047); temozolomide haematological toxicity 7 % (15758009). Late: prostate and rectal late effects are named in the sources only as outcomes (PACE-B late toxicity figures cut off); brain necrosis, bowel and bladder late effects, and second cancers in the field are recalled, unretrieved, tier X. The breast heart-dose slope (`radiotherapy.md`) must not be assumed for other sites.

## Interactions
Concurrent drugs change tolerance (cisplatin, temozolomide, immunotherapy). The only retrieved interaction datum here is immune-related grade 3 events in 15 % when nivolumab is added to SABR (37478883). Antioxidant supplements and herbs during radiotherapy: no retrieved human source (`combinations_interactions.md`).

## Time pattern
Benefit in recurrence or progression endpoints within years; survival tail depends on site; harm term starts early and extends for decades. SBRT compresses the treatment into a few fractions and moves late-harm risk into dose per fraction, which this layer cannot yet model.

## Refuting observation
N reading: an effect on local failure with no effect on any distant endpoint in a site where the model predicts a distant gain would not refute N but would show the gain is local only. For SBRT non-inferiority (PACE-B): a late-toxicity excess outside the non-inferiority margin in a replication would refute "equal harm". For concurrent drugs (cervix): benefit unrelated to which agent is given (platinum or not, 19001332) argues for a radio-sensitisation reading, not a drug-specific kill; a benefit confined to one agent would refute that reading.

## Data requests
Dose-volume histograms by organ at risk linked to cancer and non-cancer death over decades; per-site recurrence patterns by arm; randomised comparisons of radiotherapy against none in oesophagus, bladder, pancreas, lung and head and neck; individual-patient data for SBRT toxicity.

## Status
PRIOR requested in round 2: eight retrieved abstracts at seven sites, abstract only. The radiotherapy bias toward breast is corrected in coverage, not in depth. The matrix (`../MATRIX.md`) lists the sites still uncovered.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
