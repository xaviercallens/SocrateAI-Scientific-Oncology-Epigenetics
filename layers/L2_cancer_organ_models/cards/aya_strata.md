Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: adolescent and young adult (AYA, 15 to 39 years) strata

Status target: DESIGNED with two retrieved descriptive sources (PRIOR for the descriptive part only). Tiers: [L] cited and retrieved in this run, [X] unverified. Sister cards: paediatric_solid.md, paediatric_leukaemia_cns.md.

## 1. What the stratum is
AYA is a bridge between paediatric and adult oncology; incidence and survival are masked when it is reported as one block [L, PMID:32940362, abstract only; PMID:35259660, abstract only]. Strata used here: 15-19, 20-29, 30-39 years, the split used in the US statistics [L, PMID:32940362].

## 2. Pattern as retrieved
| Item | Figure | Source |
|---|---|---|
| US, 2020 projection | about 89,500 new cases and 9,270 deaths | [L] PMID:32940362 |
| Trend 2007-2016 | overall incidence rising in all AYA age groups, largely thyroid (about 3% a year at 20-39, 4% at 15-19); kidney 3% a year; uterine corpus 3% at 20-39; colorectum 0.9%-1.5% at 20-39; melanoma falling 4%-6% a year at 15-29 | [L] PMID:32940362 |
| 5-year relative survival | similar across AYA age groups for all cancers (83%-86%); ALL 74% at 15-19 vs 51% at 30-39; brain tumours 77% vs 66% | [L] PMID:32940362 |
| India registries 2012-2016 | adjusted incidence 22.2 (men) and 29.2 (women) per 100,000; rises with age to 35-39; myeloid leukaemia and non-Hodgkin lymphoma highest at 15-24; breast, thyroid, mouth and tongue lead at 30-39; most patients locoregional at diagnosis | [L] PMID:35259660, registry data |
Increases in obesity-linked cancers in the US are noted by the authors as a link, not a tested cause.

## 3. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r | AYA incidence mixes tails of developmental tumours (germ-cell, sarcoma, leukaemia, recalled [X]) and the early tail of adult epithelial cancers; r must be tumour-specific, with a stratum label | ASSUMPTION [X] |
| g, rho, clearance, lag | no AYA-specific source retrieved; inherited from the tumour card and tested for age dependence | ASSUMPTION [X] |
| Birth-cohort effect | the rise in thyroid, kidney, uterine and colorectal cancers suggests a cohort exposure term, as a hypothesis | HYPOTHESIS, [L] only for the trend |
Rising incidence in part reflects detection (thyroid) [X, recalled; not retrieved here]; the model must carry a detection factor, as E24 and E24-b did for adults (C-048, C-049).

## 4. Data that would fill the slot
Registry counts by single year 15 to 39, by ICCC-3 or adult site code, sex, stage, and year of diagnosis (SEER, NORDCAN, CI5 in layers/intake/COHORTS.psv); germline status where tested.

## 5. What would refute the mapping
- If age-specific incidence for epithelial sites across 20 to 39 continues the adult log-log slope without a break, no separate AYA stratum is needed for them.
- If birth-cohort effects vanish after restricting to stage-stable or mortality outcomes, the rise is detection.

## 6. Sources retrieved in this run
PMID:32940362, 35259660. Abstract-only.
