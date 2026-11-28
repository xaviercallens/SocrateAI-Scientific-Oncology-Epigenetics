Drafted 2026-11-28 by a language model, not reviewed by a human.

# Coverage: where the registered cohorts are, and where they are not

Slot: `intake_cohort_registry`, with `intake_coverage_equity` in the update file. Purpose: state the geographic and evidence-tier skew of `COHORTS.psv` instead of leaving it implicit. Region labels are the author's grouping from the population column of each row. Tier column: L means the row cites at least one retrieved PubMed abstract (abstract only); X means every statement in the row is recalled and unretrieved. The last column says whether the row names a cancer outcome in what was read; it is not a statement about the cohort as a whole.

## 1. Rows
| cohort id | region | source tier | cancer outcome named |
|---|---|---|---|
| `coh_ukb` | Europe (UK) | L | cancer outcome |
| `coh_epic` | Europe | L | cancer outcome |
| `coh_nlst` | North America | L | cancer outcome |
| `coh_nelson` | Europe | L | cancer outcome |
| `coh_plco` | North America | L | cancer outcome |
| `coh_whi` | North America | L | cancer outcome |
| `coh_aspree` | Oceania and North America | L | cancer outcome |
| `coh_vital` | North America | L | cancer outcome |
| `coh_nhs` | North America | L | cancer outcome |
| `coh_nhanes` | North America | L | cancer outcome |
| `coh_seer_medicare` | North America | L | no cancer outcome stated |
| `coh_allofus` | North America | L | no cancer outcome stated |
| `coh_mvp` | North America | L | cancer outcome |
| `coh_cps3` | North America | L | cancer outcome |
| `coh_ckb` | East Asia | L | no cancer outcome stated |
| `coh_nutrinet` | Europe | X | cancer outcome |
| `coh_tcga_icgc` | International (tumour series) | L | no cancer outcome stated |
| `coh_seer` | North America | X | cancer outcome |
| `coh_nordcan` | Europe | X | cancer outcome |
| `coh_ecis` | Europe | X | cancer outcome |
| `coh_ci5` | International (registries) | X | cancer outcome |
| `coh_globocan` | International (modelled) | X | cancer outcome |
| `coh_francim` | Europe | X | cancer outcome |
| `coh_golestan` | Middle East (Iran) | L | cancer outcome |
| `coh_elsa_brasil` | Latin America (Brazil) | L | cancer outcome |
| `coh_mexico_city` | Latin America (Mexico) | L | no cancer outcome stated |
| `coh_kerala_oral` | South Asia (India) | L | cancer outcome |
| `coh_osmanabad` | South Asia (India) | L | cancer outcome |
| `coh_swhs` | East Asia | L | cancer outcome |
| `coh_jphc` | East Asia | L | cancer outcome |
| `coh_tohoku` | East Asia | L | cancer outcome |
| `coh_awigen` | Africa | L | cancer outcome |
| `coh_pure` | International (17 countries) | L | cancer outcome |
| `coh_korea_nhis` | East Asia | L | cancer outcome |
| `coh_singapore` | South-East Asia | X | cancer outcome |
| `coh_qatar_biobank` | Middle East | X | no cancer outcome stated |
| `coh_icmr_ncrp` | South Asia (India) | X | cancer outcome |
| `coh_afcrn` | Africa | X | cancer outcome |

## 2. Counts by region (computed from the table above)

| region | rows | rows with a retrieved abstract |
|---|---|---|
| North America | 11 | 10 |
| Europe | 7 | 3 |
| East Asia | 5 | 5 |
| International | 4 | 2 |
| South Asia | 3 | 2 |
| Middle East | 2 | 1 |
| Latin America | 2 | 2 |
| Africa | 2 | 1 |
| Oceania and North America | 1 | 1 |
| South-East Asia | 1 | 0 |
| total | 38 | 27 |

## 3. What the skew means
- 18 of 38 rows are North America or Europe, and the four international rows draw largely on the same settings, so the registry is still weighted to high-income settings. The added rows lift Africa, Latin America, the Middle East and South Asia from none to between two and three rows each, which is a start, not coverage.
- A row with a retrieved abstract is not a row with usable data: several added rows describe cardiometabolic or screening cohorts (ELSA-Brasil, AWI-Gen, PURE) and name no cancer outcome in the abstract read.
- Africa and the Middle East have no cohort here with both cancer outcomes and stored specimens documented in a retrieved abstract. The registry rows `coh_afcrn` and `coh_icmr_ncrp` are tier X.
- Ancestry and setting change base rates, exposures, assay behaviour and screening performance. A layer 5 model fitted to one registry cannot be assumed to transport to another (policy rule 4: external validation on the target population).

## 4. Next entries sought (none is a claim of access)
| region | what would close the gap | where to look first | tier of the lead |
|---|---|---|---|
| Africa | population cancer registries with stage; cohorts with stored plasma and cancer follow-up | AFCRN network documents; H3Africa publications | X |
| Latin America | cancer incidence and screening cohorts beyond cardiometabolic ones | Mexico City Prospective Study full text; national registries | X |
| Middle East | cohorts beyond Golestan with specimens and incident cancer | Qatar and Gulf biobank publications | X |
| South Asia | tobacco-related and HPV-related cancer cohorts with biospecimens | ICMR registry reports; Kerala and Osmanabad trial follow-ups | L for the trials, X for the rest |
| South-East Asia | Singapore Chinese Health Study retrieval; Thai and Vietnamese cohorts | PubMed cohort profiles | X |
| all | every new row states a region and whether a cancer outcome is documented | the validator requires each cohort id to appear in this file | na |

## 5. Maintenance
Regenerate sections 1 and 2 when `COHORTS.psv` changes; the validator reports any cohort id missing from section 1.
