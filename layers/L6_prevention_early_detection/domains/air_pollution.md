Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: outdoor air pollution (slot l6_air_pollution)
Population-level evidence only; format follows `../GRADING.md`. Abstract-only readings, retrieved 2026-11-28. Extends the single air-pollution mention in `sun_radiation_environment_occupation.md`. Exposure is a property of place, so the lever is policy and not individual action; the item is an input to population scenarios.

## Evidence retrieved
| Item | Result as printed in the abstract | Design and certainty | Tier |
|---|---|---|---|
| PM2.5 and PM10, lung cancer mortality and incidence | 19 prospective cohorts. Lung cancer mortality RR 1.09 (1.06-1.11) per 10 µg/m3 PM2.5 (12 studies) and 1.05 (1.03-1.07) per 10 µg/m3 PM10 (7 studies). For incidence, PM10 (3 studies) and PM2.5 (2 studies) were not significantly associated; the authors ask for more studies | meta-analysis of cohorts; moderate; few incidence studies | [L] PMID:25201901 |
| PM, high-quality cohorts adjusted for smoking and socio-economic status | PM2.5: RR 1.16 (1.09-1.23) per 10 µg/m3 (15 studies); PM10: RR 1.23 (1.05-1.40) (7 studies). Higher in studies on mortality and in East Asia; no difference by sex, smoking status or age. No publication bias suggested | meta-analysis of cohorts | [L] PMID:33181136 |
| PM components and lung cancer in Europe | 14 cohorts, 245,782 people, 1,878 incident lung cancers. Hazard ratios elevated for all elements except V, none significant in the main analysis; in non-movers, PM2.5 Cu HR 1.25 (1.01-1.53) per 5 ng/m3, PM10 Ni 1.59 (1.12-2.26) per 2 ng/m3 and others | pooled cohorts with land-use regression exposure; hypothesis-generating, subgroup analysis | [L] PMID:26641521 |
| PM and gastrointestinal cancers | 20 studies, 14 countries. PM2.5 and any GI cancer RR 1.12 (1.01-1.24, 13 studies); liver RR 1.31 (1.07-1.56); colorectal RR 1.35 (1.08-1.62). Evidence rated moderate quality and limited | systematic review with Navigation Guide rating | [L] PMID:35234536 |

## Certainty
Lung: consistent positive association, mortality better supported than incidence; magnitude varies between meta-analyses (1.09 and 1.16 per 10 µg/m3), partly because of study selection. Gastrointestinal: limited, few studies per site.

## Harms and trade-offs
No harm of exposure reduction is reported in the abstracts. Costs of emission policy and the displacement of exposure to other groups are not retrieved [X].

## Populations studied
Adult cohorts in Europe, North America and East Asia. Exposures are modelled at home address; the studies do not capture indoor air, occupational exposure or mobility.

## Time to benefit
Not estimable from these abstracts: they study long-term average exposure and do not give the change in incidence after exposure falls [X].

## Absolute change
A relative risk per 10 µg/m3 can be turned into a population scenario only with baseline lung cancer incidence by age and smoking status from layer 2, which is held in `l6_absolute_change_scenarios`; no absolute figure is computed here.

## What remains unknown
1. Effect of falling concentrations (policy natural experiments) on incidence.
2. Lung cancer in never-smokers, and adenocarcinoma specifically.
3. Indoor and household solid-fuel exposure, not searched.
4. Interaction with smoking and with genetic susceptibility.
5. Subgroup exposure differences by income and neighbourhood (see `equity_access.md`).
