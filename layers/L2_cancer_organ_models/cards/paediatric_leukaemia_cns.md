Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: childhood leukaemia and central nervous system tumours

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository. Tiers: [L] cited and retrieved in this run, [X] unverified or recalled. Adult leukaemia card: layers/L2_cancer_organ_models/cards/leukaemia.md. Glioma (adult) card: layers/L2_cancer_organ_models/cards/glioma.md. Sister cards: paediatric_solid.md, aya_strata.md.

## 1. Cell of origin and organ
- Acute leukaemia is the major subtype of paediatric cancer, cumulative risk about 1 in 2000 to age 15; the commonest translocation in childhood ALL is t(12;21) ETV6-RUNX1 [L, PMID:28299660, review abstract only].
- Medulloblastoma accounts for nearly 10% of childhood brain tumours and occurs only in the posterior fossa [L, PMID:26336203, abstract only].

## 2. Drivers and epigenetic programmes
- Childhood ALL: a natural history almost entirely silent and well advanced at diagnosis; monoclonal prenatal origin in identical twins; infection patterns in early childhood proposed as the promotion step for pre-leukaemic ETV6-RUNX1 clones [L, PMID:28299660].
- Medulloblastoma: four consensus molecular subgroups (WNT, SHH, Group 3, Group 4) [L, PMID:27040285]; DNA-methylation profiling of 1501 tumours supports eight Group 3/Group 4 subtypes [L, PMID:31076851, abstract only]. This makes methylation the classifying layer for this tumour, which suits the repository's epigenetic scope.

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Medical CT in childhood, leukaemia | excess relative risk 0.036 per mGy (95% CI 0.005-0.120); RR 3.18 (1.46-6.94) at cumulative 30 mGy or more vs under 5 mGy; 74 cases among 178,604 | [L] PMID:22681860, abstract only; retrospective cohort, Great Britain |
| Medical CT, brain tumours | ERR 0.023 per mGy (0.010-0.049); RR 2.82 (1.33-6.03) at 50-74 mGy; 135 cases among 176,587 | [L] PMID:22681860 |
| Absolute size | about one excess leukaemia and one excess brain tumour per 10,000 head CT scans in the 10 years after the first scan, under age 10 | [L] PMID:22681860 (authors' estimate) |
| Breastfeeding 6 months or more, childhood leukaemia | OR 0.81 (0.73-0.89); ever vs never OR 0.89 (0.84-0.94); authors estimate 14% to 19% of cases preventable | [L] PMID:26030516, 18 case-control studies, abstract only; association, not trial |
| Breastfeeding, ALL | OR 0.85 (0.76-0.94); other early diet factors inconclusive | [L] PMID:37686807, 38 studies, 37 case-control |
| Background gamma radiation, parental smoking | see leukaemia card (PMID:33895630, 27483500, 31305478) | retrieved in the earlier run, not re-retrieved here |
Case-control recall bias and reverse causation (CT for early symptoms) limit all rows; the CT study excluded the first 2 years (leukaemia) and 5 years (brain) after the scan to reduce it.

## 4. Age and sex pattern, stage structure
- Acute leukaemia peaks at 2 to 5 years [L, PMID:37686807]. Leukaemia 35.4%, lymphoma 17.8%, CNS 11.9% of childhood cancers in one Iraqi registry [L, PMID:30141312, abstract only].
- Medulloblastoma risk groups by survival: low over 90%, average 75-90%, high 50-75%, very high under 50% [L, PMID:27040285]; about 85% and 70% long-term survival for standard and high risk in children over 3 [L, PMID:26336203].
- Age pattern by single year: not retrieved. Data request below.

## 5. Subtypes that behave differently
ALL (B-lineage, T) and AML differ; ETV6-RUNX1 is one of many ALL subtypes [L, PMID:28299660]. CNS tumours split into medulloblastoma subgroups, ependymoma, low- and high-grade glioma, and others [X, recalled]; only medulloblastoma was retrieved. Brainstem glioma survival nomogram retrieved (PMID:35912147) was found to be a retracted publication and is excluded from every use.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r | initiation in utero for ETV6-RUNX1 ALL: a prenatal clone count with a postnatal promotion step | partly sourced [L, PMID:28299660]; rate itself ASSUMPTION [X] |
| g | net growth of the pre-leukaemic clone under infection-driven promotion | ASSUMPTION [X] |
| rho | conversion of a pre-leukaemic clone to overt disease; the observable conversion fraction is small (a minority of carriers) [X, recalled; neonatal blood-spot frequency not retrieved] | ASSUMPTION |
| clearance | immune control of the pre-leukaemic clone; links to the infection hypothesis | ASSUMPTION |
| lag | birth to diagnosis at 2 to 5 years | peak age sourced [L]; lag ASSUMPTION |
| radiation term | linear excess relative risk in dose, from the CT cohort | [L, PMID:22681860] |
Medulloblastoma subgroups need their own age distributions; none retrieved.

## 7. Data that would fill the slot
Registry incidence by single year 0 to 19 by ICCC-3 group; neonatal blood spot or cord blood cohorts with ETV6-RUNX1 frequency; CT dose cohorts with follow-up (the 2012 Great Britain cohort, PMID:22681860; a European pooled cohort is recalled, unretrieved [X]); methylation class by age for CNS tumours.

## 8. What would refute the mapping
- If neonatal screening for the translocation shows carrier frequency equal to or below the cumulative incidence, a prenatal-clone plus conversion model is not needed.
- If leukaemia incidence by age does not peak at 2 to 5 years across registries, an age-bound promotion window is not supported.
- If the CT excess risk disappears with longer lag exclusion or dose-reconstruction error correction, the radiation term collapses to confounding.

## 9. Repository links
layers/L2_cancer_organ_models/cards/leukaemia.md (adult and general; shares PMID:28299660); no fit.

## 10. Sources retrieved in this run
PMID:28299660, 26336203, 27040285, 31076851, 22681860, 26030516, 37686807, 30141312, 35912147 (retracted, excluded). Abstract-only reading.
