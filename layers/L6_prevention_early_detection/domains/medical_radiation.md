Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: medical radiation exposure (slot l6_medical_radiation)
Population-level evidence only; format follows `../GRADING.md`. Abstract-only readings, retrieved 2026-11-28. Medical imaging has diagnostic benefit that these papers do not measure; no item below is a statement about whether any scan is warranted.

## Evidence retrieved
| Item | Result as printed in the abstract | Design and certainty | Tier |
|---|---|---|---|
| CT in childhood and leukaemia or brain tumour, Great Britain | 178,604 patients for leukaemia (74 cases) and 176,587 for brain tumours (135 cases), first CT before age 22, 1985-2002. Excess relative risk per mGy 0.036 (0.005-0.120) for leukaemia and 0.023 (0.010-0.049) for brain tumours. Cumulative 30 mGy or more against under 5 mGy: leukaemia RR 3.18 (1.46-6.94). Absolute: about one excess leukaemia and one excess brain tumour per 10,000 head CT scans in the 10 years after the first scan, under age 10 | retrospective cohort with registry linkage; O-strong dose-response, small event counts, wide intervals | [L] PMID:22681860 |
| CT in childhood, Netherlands | 168,394 children, 1979-2012. Brain dose ERR per 100 mGy 0.86 (0.20-2.22) for brain tumours; no association of leukaemia with bone-marrow dose (44 cases). Incidence in the CT cohort was above general-population rates for all sites, so the authors call for cautious reading | retrospective registry cohort; confounding by indication likely | [L] PMID:30020493 |
| CT cohorts, state of the science | 17 eligible studies, 13 with estimates. Summary ERR per 100 mGy 1.78 (0.01-3.53) for leukaemia and myelodysplasia (5 studies) and 0.80 (0.48-1.12) for brain tumours (4 studies). Reverse causation may inflate the brain estimate. Authors: growing evidence that CT can cause cancer; absolute risks to individuals likely small | review and meta-analysis of cohort studies | [L] PMID:34545766 |
| Radiotherapy-induced second cancers | see `survivorship_second_cancers.md` | | [L] PMID:37777927 |

## Certainty
Direction is consistent across most cohorts for brain tumours and, less consistently, for leukaemia. The size of the effect per mGy has wide intervals and is open to confounding by the reason for the scan and to reverse causation (a tumour symptom prompting the scan).

## Harms and benefits
The cancer excess is a harm of exposure. The benefit side (diagnoses made, treatment changed, outcomes) is not in these abstracts and is a data request: an item without it is shown as "benefit unmeasured here". Screening scans (low-dose CT for lung, mammography) trade a radiation harm for a detection benefit and sit in `screening_surveillance.md`.

## Populations studied
Children and young adults scanned in public hospitals in Great Britain and the Netherlands. Adults, other scanners and other countries were not read. A search for adult diagnostic exposure and population attributable fractions returned titles that were not read in this run [X].

## Time to benefit and harm
Follow-up windows excluded the first 2 years (leukaemia) and 5 years (brain) after the first scan to avoid scans prompted by disease [L, PMID:22681860]. Latency beyond the window is not given in the abstracts.

## Absolute change
One excess case per 10,000 head CT scans for each of the two cancers in the 10 years after the scan under age 10 is the authors' estimate [L, PMID:22681860]. It uses their dosimetry and does not carry to other scanners, ages or protocols; layer 6 keeps it only as a worked input for `l6_absolute_change_scenarios`.

## What remains unknown
1. Adult exposure and cumulative multi-scan effects.
2. Dose from current scanners (lower than the 1985-2002 doses is plausible but not retrieved) [X].
3. Individual dose records linked to registries across countries (the pooled European and US cohorts are ongoing per the review).
4. Benefit of the scans in the same cohorts, to give a benefit and harm pair.
5. Dental, nuclear medicine and interventional radiology exposures, not searched.
