Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: equity, access and subgroup coverage (slot l6_equity_access)
Population-level evidence only; format follows `../GRADING.md` section 6. Abstract-only readings, retrieved 2026-11-28. Equity is a column in every item and a failure test for pathways: an item with no performance data in a subgroup is shown as unknown there, not extrapolated.

## Evidence retrieved
| Item | Result as printed in the abstract | Design and certainty | Tier |
|---|---|---|---|
| Barriers across cancer screening programmes | 811 studies; 658 covered breast, cervical, lung, colorectal, gastric and prostate programmes. Barriers: unmarried status, deprivation, lower socio-economic status, rural living. Facilitators: older age, family history, previous screening, knowledge, higher education, higher income, insurance, urban residence, access to care and a physician's recommendation | systematic review of observational studies; association | [L] PMID:40842583 |
| Socio-economic determinants, Latin America | 24 articles on breast or cervical screening: low income, low education, no health insurance and single marital status were determinants of under-use; no study on colorectal screening in the region | systematic review | [L] PMID:31765426 |
| Barriers to cervical screening | 17 studies across populations; underserved groups most affected | systematic review, narrative synthesis | [L] PMID:39192892 |
| Interventions for lower socio-economic groups | HPV self-testing improved uptake in two large randomised trials; lay health advisors mixed | systematic review | [L] PMID:29203349 |
| Colorectal outreach in low-uptake settings | mailed outreach RR 3.12 (1.70-5.71) where baseline uptake under 30 percent | network meta-analysis | [L] PMID:41932450 |
| Breast cancer subtype risk factors differ by ancestry | higher parity associated with higher triple-negative risk among Black women | meta-analysis | [L] PMID:38445713 |
| Late-stage presentation in low- and middle-income countries | kidney cancer card cites later stage and higher mortality in low- and middle-income countries | see `../cards/kidney.md` | [L] PMID:38341277 |

## Certainty
Barrier and determinant evidence is consistent in direction but observational. The interventions listed are trial-supported for uptake, not for later outcomes such as mortality.

## Harms and trade-offs
Programmes that raise uptake in lower-resource groups need follow-up capacity (diagnosis and treatment after a positive test); without it, screening adds harm without benefit. Not quantified in the abstracts.

## Populations studied
Mostly high-income and some Latin American settings. African, South Asian and Pacific populations are thin or absent in the retrieved abstracts [X].

## Specification
For each item and each stratum record: coverage (who is invited, who attends), test performance by subgroup, trial enrolment composition, outcome data by subgroup, and a flag `no_data` that blocks extrapolation. Subgroups: ancestry, sex, age, income or deprivation, rural or urban, insurance, disability, migration status. Genetic risk tools (layer 5) have known European-ancestry bias that carries into pathway scenarios.

## What remains unknown
1. Test performance (sensitivity, false-positive rate) by ancestry for most screening tests and for methylation tests.
2. Trial enrolment composition for most items in this layer.
3. Mortality benefit by deprivation group.
4. The effect of reducing barriers on stage shift (not just uptake).
5. Data for low- and middle-income countries, an intake request.
