# Family card: targeted and hormonal therapy
Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_conventional_targeted_hormonal` (PRIOR in the manifest).

> Repair note r1: the earlier version of this card said "abstract only, tier L" for KATHERINE and PROfound while reading titles only. In repair round 1 the four abstracts below were retrieved from PubMed and read (abstract only), and the numbers re-tiered. The slot still covers four sources in four settings (HER2 breast antibody-drug conjugate, mCRPC PARP inhibitor, ER-positive breast endocrine therapy, CML kinase inhibitor). Each is a single trial or a single meta-analysis; androgen deprivation, aromatase inhibitors and other targeted classes are not retrieved. Whether PRIOR is earned by this breadth is for the owner to decide; the agent cannot lower a status.

## Lever mapping
g_tumour down (a mapping assumption, not the fitted C2 g; see `../README.md`, "Reading the symbols") in a biomarker-defined subgroup (HER2, homologous-recombination defect, hormone receptor, BCR-ABL1), with modifier = biomarker status. Resistance is the dominant time pattern in several settings: response, then regrowth. The lever is conditional on a measurable state, which makes it testable against L4.

## Sources (retrieved in repair round 1, abstract only, tier L)
| PMID | Setting and design | What the abstract reports | Tier |
|---|---|---|---|
| 30516102 | KATHERINE, phase 3 open-label, adjuvant T-DM1 versus trastuzumab, residual HER2-positive breast cancer after neoadjuvant therapy, 1,486 patients | 3-year invasive disease-free 88.3 % versus 77.0 %, HR 0.50 (0.39 to 0.64); distant recurrence as first event 10.5 % versus 15.9 %; more adverse events with T-DM1, no figure in the abstract | L |
| 32343890 | PROfound, phase 3 open-label, olaparib versus enzalutamide or abiraterone, mCRPC with homologous-recombination gene alterations, cohort A 245 patients | imaging-based PFS 7.4 versus 3.6 months, HR 0.34 (0.25 to 0.47); median OS 18.5 versus 15.1 months with 81 % of progressing control patients crossing over; anaemia and nausea the main toxicities | L |
| 21802721 | EBCTCG individual-patient meta-analysis, 20 trials, 21,457 women, about 5 years of tamoxifen versus none | ER-positive disease (n = 10,645): recurrence RR 0.53 (years 0-4), 0.68 (years 5-9), 0.97 (years 10-14); breast cancer mortality reduced by about a third over 15 years; little or no effect in ER-negative disease; small absolute increases in thromboembolic and uterine cancer mortality, only in women over 55 | L |
| 28273028 | IRIS long-term follow-up, imatinib in newly diagnosed chronic-phase CML, median follow-up 10.9 years | estimated 10-year overall survival 83.3 % in the imatinib group; 82.8 % complete cytogenetic response; related serious adverse events uncommon and mostly in the first year; 65.6 % crossover in the comparator arm, so analyses focus on the imatinib arm | L |

Independent sources: four reports, four different drugs and cancers. Repo review numbers for DESTINY-Breast03 (pneumonitis 15 % versus 3 %) remain tier X (`docs/litterature-par-cancer/conventionnels.md`).

## Evidence level
E1 to E2 inside biomarker strata. The same agent has no benefit claim outside the stratum; that absence is part of the lever definition. Weakest source: PROfound and KATHERINE are single open-label trials; IRIS is analysed mainly on one arm after crossover.

## Harms (equal weight)
Adverse events were higher with T-DM1 than trastuzumab (no counts in the abstract); anaemia and nausea were the main toxicities of olaparib; tamoxifen carried small absolute increases in thromboembolic and uterine cancer mortality in women over 55; related serious adverse events of imatinib were uncommon. Pneumonitis and endocrine symptoms are listed in the repo review (tier X). Counts of grade 3 or more events: not in the retrieved abstracts (harms unquantified).

## Interactions
Strong CYP3A4 inducers lower exposure of many oral targeted agents (St John's wort and imatinib appear in a retrieved review, PMID:15350151); see `combinations_interactions.md`.

## Refuting observation
Benefit in biomarker-negative patients equal to benefit in biomarker-positive patients refutes a biomarker-conditional lever (the tamoxifen meta-analysis shows the reverse pattern: little or no effect in ER-negative disease). Early regrowth with the same clone profile refutes a resistance-selection reading. The observation must come from a dataset other than the one that suggested the lever.

## Data requests
Biomarker-by-arm tables, resistance mutation timing from serial cfDNA (intake request to L4); retrieval of androgen-deprivation, aromatase-inhibitor and a second kinase-inhibitor source.

## Status
PRIOR in the manifest. Four retrieved abstracts, four settings, two cancers drawn from breast; none for androgen deprivation or aromatase inhibitors. Needs owner decision whether this breadth justifies PRIOR for a family-level slot.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
