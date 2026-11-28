Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: cross-domain interactions (slot l6_interactions)
Population-level evidence only; format follows `../GRADING.md`. Abstract-only readings, retrieved 2026-11-28. Interaction means that the joint effect of two exposures differs from what the separate effects predict. The scale matters: additive (risk differences) and multiplicative (ratios) can disagree, and public-health arithmetic uses the additive one.

## Evidence retrieved
| Pair | Result as printed in the abstract | Design and certainty | Tier |
|---|---|---|---|
| Smoking with alcohol, oesophageal cancer, Japan | 162,826 men in 8 cohorts, 954 cases. HR ever-smoking 2.92 (1.59-5.36), ever-drinking 2.73 (1.78-4.18), both 8.86 (4.82-16.30). Interaction significant on the additive scale, not on the multiplicative scale. Population attributable fractions 55.4 percent (smoking), 61.2 percent (drinking), 81.4 percent (both) | pooled prospective cohorts; men only; certainty moderate to high for direction | [L] PMID:31475462 |
| Tobacco, alcohol and HPV, head and neck, French West Indies | 145 cases, 405 controls. Current smoking OR 11.6 (6.7-20.1); more than five drinks per day OR 2.7 (1.2-4.7); high-risk oral HPV OR 2.4 (1.1-5.0). Tobacco with alcohol: synergistic effect; effects of tobacco and alcohol were lower in HPV-positive than in HPV-negative tumours; HPV raised risk in never-smokers and non-drinkers | small case-control study; Afro-Caribbean population | [L] PMID:32750236 |
| HPV16, smoking and alcohol, oral squamous cell carcinoma | 377 cases, 433 controls. aOR smoking 1.4 (1.0-2.0), alcohol 1.6 (1.1-2.2), HPV16 seropositivity 3.3 (2.2-4.9). HPV16 positive and ever-smoker aOR 6.8 (3.4-13.4); HPV16 positive and ever-drinker 4.8 (2.9-8.0) | case-control, small | [L] PMID:37202767 |
| Adiposity with device-measured physical activity, all cancers | 70,747 UK Biobank participants, accelerometers, median follow-up 6.1 years, 2,625 events. Overweight or obesity: 6 to 36 percent higher cancer hazard across activity levels; high moderate-to-vigorous activity (top tertile about 500 min per week) attenuated the hazard; normal weight carried no higher hazard at any activity level. Authors: normal weight comparatively more important than activity | prospective cohort; short follow-up; one country; physical activity and BMI both confounded by health | [L] PMID:39675506 |
| Rotating night shift with unhealthy lifestyle, type 2 diabetes (not cancer) | 143,410 women, 22 to 24 years of follow-up, 10,915 diabetes cases. HR 1.31 (1.19-1.44) per 5 years of night shifts; the paper decomposes the joint effect into shift only, lifestyle only and interaction | cohort; kept here as a method example for the sleep and shift domain, with no cancer outcome | [L] PMID:30464025 |
| MHT with adiposity, breast cancer | MHT excess attenuated by adiposity, with little risk from oestrogen-only MHT in women with obesity | see `reproductive_hormonal.md` | [L] PMID:31474332 |

## Certainty
Alcohol with tobacco for upper aerodigestive cancers is supported by several designs with a consistent super-additive pattern. Adiposity with activity is one cohort. The rest of the matrix is empty.

## Harms and trade-offs
A joint effect larger than additive means that removing one exposure removes more than its separate effect, which is the reason to model it; it also means that a population attributable fraction cannot be split among exposures without stating the assumption. Per-factor attributable fractions that are summed overstate the total when exposures overlap [L, PMID:31475462 gives a combined fraction of 81.4 percent against 55.4 and 61.2 for each].

## Populations studied
Japanese men (cohorts), Caribbean and US case-control groups, UK Biobank volunteers (healthier than the UK average, a known selection effect [X]).

## Interaction matrix, status
| | tobacco | alcohol | adiposity | activity | infection | radiation | hormones |
|---|---|---|---|---|---|---|---|
| tobacco | | retrieved | not searched | not searched | retrieved (HPV) | not searched | not searched |
| alcohol | retrieved | | not searched | not searched | retrieved (HPV) | not searched | not searched |
| adiposity | not searched | not searched | | retrieved | not searched | not searched | retrieved (MHT) |
| activity | not searched | not searched | retrieved | | not searched | not searched | not searched |

## Specification for layer 6 and layer 5
1. Report every pairwise effect with its scale (additive, multiplicative) and the reference group.
2. Store interaction contrasts (relative excess risk due to interaction, synergy index) with intervals, not only product terms.
3. Population scenarios use joint exposure strata from layer 5 inputs instead of independent fractions.
4. A missing cell in the matrix is shown as unknown; no product of separate effects is substituted.

## What remains unknown
Interaction of tobacco, alcohol and adiposity on the digestive tract cancers; interaction of air pollution with smoking; of radiation with genetic predisposition; of diet with the microbiome. Pooled consortium data with harmonised exposure would be needed (intake request).
