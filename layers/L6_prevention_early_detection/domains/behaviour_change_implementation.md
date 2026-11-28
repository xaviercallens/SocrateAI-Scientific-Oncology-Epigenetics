Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: behaviour change, implementation and cost-effectiveness (slot l6_behaviour_change)
Population-level evidence only; format follows `../GRADING.md`. Abstract-only readings, retrieved 2026-11-28. This domain asks a different question from the others: given an item with an effect on cancer, how much of a population stratum takes it up, keeps it up, and at what cost. A relative risk from a cohort says nothing about adherence. This layer treats uptake and adherence as modelled quantities to be measured, not assumed.

## Evidence retrieved
| Item | Result as printed in the abstract | Design and certainty | Tier |
|---|---|---|---|
| Colorectal screening uptake, strategies | network meta-analysis: patient navigation RR 1.58 (1.23-2.02) and mailed faecal immunochemical test outreach RR 1.36 (1.07-1.74) beat usual care; reminders alone RR 1.24 (0.98-1.57); educational multimedia RR 1.27 (0.91-1.78); colonoscopy outreach and choice-based outreach not better than usual care. With baseline uptake under 30 percent, mailed outreach RR 3.12 (1.70-5.71) | network meta-analysis of randomised trials (2026); indirect comparisons | [L] PMID:41932450 |
| General-practice-led colorectal screening interventions | scoping review of 15 syntheses and 12 randomised trials: reminders, risk tools and kit outreach raised participation; no included trial described implementation strategies | scoping review; effect sizes not in the abstract | [L] PMID:42113183 |
| Cervical screening uptake among lower socio-economic groups | two large randomised trials of HPV self-testing; lay health advisors had mixed success; 16 new studies and 13 earlier | systematic review of mixed quality | [L] PMID:29203349 |
| Primary-care cervical screening interventions | 10 studies: mailed and telephone reminders, SMS, self-sampling, provider prompts; reminder-based interventions consistently increased uptake | systematic review, small | [L] PMID:41556025 |
| Lifestyle programmes for weight and activity | 18 randomised trials: mean 7.9 months, weight loss 4.39 percent and mean daily steps 8,454 against 7,486 at baseline; at a mean 10.3 months the weight loss was 3.28 percent and the step gain was kept | meta-analysis; trials last under 2 years | [L] PMID:42074460 |
| Digital commitment devices | 29 randomised trials, 7,534 participants: steps +665 per day (463-867), weight -1.90 kg (-2.59 to -1.21; I2 70 percent); authors ask for follow-up beyond 12 months | meta-analysis | [L] PMID:42928598 |
| Cessation support in people with cancer | cessation RR 1.36 (1.22-1.51) in 23 trials; see `survivorship_second_cancers.md` | | [L] PMID:41427082 |
| Cost-effectiveness, cervical screening in Europe | 22 economic studies; in 90.1 percent the new strategy was more cost-effective than the current one or no screening; best strategies mostly primary HPV testing alone or with cytology | systematic review of models; model assumptions drive results | [L] PMID:39379247 |
| Cost-effectiveness, gastric, lung and prostate screening | gastric: 31 economic studies; lung: 23 studies, only 1 randomised, quality limited; prostate in Europe: 19 studies. Result sizes not read in the abstracts retrieved | systematic reviews of models | [L] PMID:39001415, PMID:30744276, PMID:38789306 |

## Certainty
Interventions that make screening easier (mailed kits, navigation, self-sampling) have randomised support for uptake in their trials. Evidence for sustained behaviour change toward weight, activity and diet is short (under 2 years) and effects on cancer incidence are not measured. Cost-effectiveness depends on modelled assumptions, which can differ across countries.

## Harms and trade-offs
Raising uptake raises the counts of false positives, work-up and overdiagnosis in the same proportion, and benefit may differ for the people reached last (lower baseline risk, lower follow-up). Mailed-kit programmes shift cost from clinic to laboratory. None of these harms are quantified in the abstracts retrieved.

## Populations studied
Screening-eligible adults in the United States, Europe and Latin America in trials of outreach; adults with obesity in lifestyle trials; people with cancer in cessation trials.

## Model specification
Pathway effect for a stratum = baseline absolute risk (layer 5) x relative effect of the item (graded) x uptake x adherence over time, with overdiagnosis and false-positive burden on the same denominator. Uptake and adherence are distributions by subgroup (see `equity_access.md`) taken from programme data. Decay of adherence is a fitted curve, not a constant. Cost per quality-adjusted life year is an output only when cost, utility and time horizon are published for the target health system.

## What remains unknown
1. Adherence over 5 to 20 years for behaviours whose effect on cancer needs decades.
2. Implementation outcomes (reach, fidelity, cost per person reached) with an implementation framework; the general-practice review found none described.
3. Cost-effectiveness with real-world uptake instead of trial uptake.
4. Whether outreach shifts the risk mix of those screened.
5. Digital and wearable tools: trials with cancer endpoints (none retrieved).
