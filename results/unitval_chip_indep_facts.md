Written 2026-11-29 by a language model; not human-checked.

# Prevalence of clonal haematopoiesis by age band in cohorts other than UK Biobank: third retrieval pass

Companion of `results/unitval_chip_inputs_indep.json`. Retrieval only: no model was run, nothing is compared with a model, no existing file was changed, no file named `results/unitval_*plan.md` was opened. `results/unitval_chip_facts.md` and `results/unitval_chip_young_facts.md` were read first. Every number below was read in this run from a table or from a sentence. No figure was read.

## Result in short

- **No population-based cohort outside UK Biobank gave a numeric table or sentence with two bands under 60 and one at 60 or over.** In every large healthy cohort reached (TOPMed, Tohoku Medical Megabank, Iceland, All of Us, Geisinger, China-PAR and others) the prevalence by age is a figure or a supplementary figure.
- **Nine cohorts meet the band rule; all nine are patient cohorts** (seven cancer, one stroke, one mixed lymphoma and myeloma). The three large ones:
  - Bolton 2020, MSK-IMPACT, 24,146 solid-cancer patients, VAF 2 % or more, counts per decade from 20 to 90.
  - Xu 2021, 11,725 Chinese cancer patients, VAF 0.3 % or more, counts in seven bands.
  - Qiu 2023, 6,016 first-ever stroke patients (China National Stroke Registry), VAF above 5 % on 30x genomes, counts in six bands.
- The only population-based numbers found are one sentence for three TOPMed community cohorts pooled (Kestenbaum 2023: 6.6 % at 50-60, 9.0 % at 60-70, 12.2 % over 70; n 12,004). One band under 60, no n per band: stored under `cohorts_not_qualifying`.
- MacGregor 2023 preprint: it is **UK Biobank**. Its bands were not looked for.

## How the sources were reached

- **Europe PMC search API** (`/search`): two full-text queries gave the list of papers on clonal haematopoiesis that have a copy in PubMed Central (1,862 with "clonal hematopoiesis" or "clonal haematopoiesis" in title or abstract, plus 600 from a narrower open-access query on age-band words).
- **NCBI E-utilities** (`efetch db=pmc`): the XML of 1,861 of these articles was downloaded to scratch. `efetch db=pubmed`: 3,214 abstracts.
- **Machine scan, then reading**: scripts (run with `python3 -I`) listed (a) every table with at least two rows or two column headers that are age bands and that mentions CHIP, clone, mutation or carrier (50 tables), (b) every body sentence with at least three age bands and three percentages (70 sentences), (c) every abstract sentence with at least two of each (51 sentences). The retrieving model read these lists and then read the table and the method passages of each candidate. An age table worded in an unusual way, bands given as column groups, or a paper without the words "clonal h(a)ematopoiesis" in title or abstract can have been missed.
- **PubMed tool**: searches, metadata, and the full text of the Tohoku Medical Megabank paper (read whole).
- **bioRxiv tool**: metadata and abstract of the MacGregor preprint.
- **Not working today**: Europe PMC `/fullTextXML` and `/supplementaryFiles` returned HTTP 500 (an error page) on every try, so **no supplementary file was obtained in this run**. The PMC open-access file service returned 404.
- Not attempted: publisher pages, PMC HTML pages, anything behind a login or a browser check.
- Articles for which PubMed Central releases no body through E-utilities (abstract only): Zink 2017, Ptashkin 2018, Hinds 2016, Gibson 2017, among others.

## Where each entered number sits

Prevalence is carriers divided by band size, computed here, unless marked "read from text". Sums were checked by script against the stated totals.

**Bolton 2020, Nat Genet, PMID 33106634, [10.1038/s41588-020-00710-0](https://doi.org/10.1038/s41588-020-00710-0)** (cancer patients). Extended Data Table 1, block "Age", columns CH− and CH+:

| Row | CH− | CH+ | Printed % CH+ |
|---|---|---|---|
| 0–10 | 324 | 13 | 3.9 |
| 10–20 | 284 | 13 | 4.4 |
| 20–30 | 672 | 36 | 5.1 |
| 30–40 | 1,398 | 121 | 8 |
| 40–50 | 2,757 | 420 | 13 |
| 50–60 | 4,490 | 1,298 | 22 |
| 60–70 | 4,499 | 2,575 | 36 |
| 70–80 | 2,127 | 2,092 | 50 |
| 80–90 | 379 | 648 | 63 |

Columns sum to 16,930 and 7,216, the stated totals (24,146 patients, 30 % with CH). The two rows under 20 are not in the JSON. Band limits are printed with shared boundaries. Threshold, Methods: "We required a variant allele fraction of at least 2% and at least 10 supporting reads"; blood VAF at least twice the tumour VAF; "median VAF of CH mutations was 5.0% (range, 2–78%)". Any gene of the MSK-IMPACT panel counts; 52 % of the mutations were putative drivers. Therapy row of the same table: 5,978 treated, 4,160 untreated, 14,008 unknown.

**Xu 2021, J Cell Mol Med, PMID 34658138, [10.1111/jcmm.16966](https://doi.org/10.1111/jcmm.16966)** (cancer patients, China). Table 1 "Prevalence of clonal hematopoiesis (CH)", columns carriers, total, percent: ≤40: 179 / 684 (26.17); 40–50: 512 / 1,685 (30.39); 50–60: 1,237 / 3,207 (38.57); 60–70: 1,925 / 4,015 (47.95); 70–80: 1,025 / 1,795 (57.10); 80–90: 217 / 332 (65.36); >90: 5 / 7 (71.43). Totals 11,725 and 5,100. Threshold, Methods: cfDNA variants at depth 100 or more, 2 or more variant reads, "VAF of the mutation was not smaller than 0.3%"; then a variant also present in leukocyte DNA below 20 % VAF with the same allele ratio is called CH if it has 2 or more variant reads in both samples. Leukocyte DNA "at a depth of at least 200×". 468-gene cancer panel, all genes.

**Qiu 2023, Stroke Vasc Neurol, PMID 36137598, [10.1136/svn-2022-001756](https://doi.org/10.1136/svn-2022-001756)** (stroke patients, China). Table 1, block "age, n (%)", columns Total (n=6016), Non-CHIP (5796), CHIP (220): <40: 171, 170, 1; 40–49: 700, 687, 13; 50–59: 1,613, 1,578, 35; 60–69: 2,017, 1,946, 71; 70–79: 1,186, 1,122, 64; ≥80: 329, 293, 36. The text confirms the last band ("up to 10.94% (36..."). Threshold, Methods: "a coverage of 10, variant allele frequency (VAF) of 0.05 and minimum variant read counts of 3"; whole genomes at "greater than 30 times"; 74 genes; 3.70 % overall.
Other analyses of the same registry, not entered (same people, different subsets):
- Weng 2025, PMID 39581597: n 4,699, 180 carriers; <40: 1 / 108; 40-49: 13 / 485; 50-59: 22 / 1,185; 60-69: 57 / 1,606; 70-79: 54 / 1,022; ≥80: 33 / 293.
- Qiu 2023, Eur J Med Res, PMID 38104193: n 3,396, 110 carriers; <40: 0 / 71; 40–49: 4 / 368; 50–59: 12 / 912; 60–69: 42 / 1,199; 70–79: 34 / 682; ≥80: 18 / 164.
- Lyu 2024, PMID 39006763: DNMT3A only, n 8,524, 90 carriers; <40: 0 / 221; 40–49: 2 / 927; 50–59: 20 / 2,268; 60-69: 30 / 2,927; 70–79: 24 / 1,718; ≥80: 14 / 463.
Thresholds of these three were not read.

**Mouhieddine 2020, Nat Commun, PMID 32533060, [10.1038/s41467-020-16805-5](https://doi.org/10.1038/s41467-020-16805-5)** (myeloma patients at transplant). Table 1, "Age at transplant", columns Total, CHIP no, CHIP yes: 20–29: 2, 2, 0; 30–39: 16, 14, 2; 40–49: 89, 82, 7; 50–59: 251, 203, 48; 60–69: 252, 182, 70; 70–79: 19, 10, 9. Results: 88 (14 %) at VAF 0.02 or more, "136 (21.6%) patients when including smaller clones with a VAF of 0.01 or higher"; Table 1 uses 136, so the bands are at 0.01.

**Vijenthira 2024, Blood Adv, PMID 39321421, [10.1182/bloodadvances.2024013414](https://doi.org/10.1182/bloodadvances.2024013414)** (untreated CLL patients; myeloid CHIP only). Table 1, cohort A, "Age (y) category", columns M-CHIP, no M-CHIP, all: <40: 0, 14, 14; 40-50: 3, 59, 62; 50-60: 15, 158, 173; 60-70: 35, 241, 276; 70-80: 25, 152, 177; >80: 14, 31, 45. No lower VAF cut-off found in the passages read.

**Gelli 2024, Sci Rep, PMID 39592674, [10.1038/s41598-024-79748-7](https://doi.org/10.1038/s41598-024-79748-7)** (76 myeloma patients). Table 1, "Age at diagnosis", columns all, CHIP, no CHIP: <50: 4, 1, 3; 50–59: 13, 6, 7; 60–69: 17, 7, 10; 70–79: 29, 15, 14; >80: 13, 6, 7. Abstract: VAF "ranging from ~ 1 to 34%".

**Jensen 2021, JAMA Oncol, PMID 33151258, [10.1001/jamaoncol.2020.5161](https://doi.org/10.1001/jamaoncol.2020.5161)** (69 men with advanced prostate cancer). Results sentence: "0% (0/6) of men aged 40 to 50 years, 12.5% (2/16) of men aged 51 to 60 years, 6.3% (1/16) of men aged 61 to 70 years, 20.8% (5/24) of men aged 71 to 80 years, and 71% (5/7) of men aged 81 to 90 years". Threshold: VAF "of at least 2% in both the whole blood and plasma". The band 51 to 60 includes age 60.

**Rhee 2025, J Natl Cancer Inst, PMID 40637687, [10.1093/jnci/djaf181](https://doi.org/10.1093/jnci/djaf181)** (1,931 lymphoma or plasma-cell-disorder patients at autologous transplant). Results sentence, read from text: "4.8% (<50 y), 17.6% (50-59 y), 28.7% (60-69 y), and 42.5% (≥70 y)". No n per band. 389 with CH. VAF 2 % or more. Two earlier papers give the two halves of this cohort and are not entered: lymphoma, Rhee 2025 JACC CardioOncol, PMID 39896122, n 861: 4.2 %, 20.4 %, 36.8 %, 52.2 % for the same four bands; myeloma, Rhee 2024 JAMA Cardiol, PMID 37938837, n 1,036: 5.8 %, 16.1 %, 25.1 %, 30.5 % (the first band is printed "older than 50 years", read here as a misprint for younger).

**Yun 2023, Genome Med, PMID 38087308, [10.1186/s13073-023-01266-4](https://doi.org/10.1186/s13073-023-01266-4)** (415 Korean lung-cancer patients before surgery). Results sentence, read from text: "10.4%, 14.9%, 23.8%, and 34.5% in patients in their 40s, 50s, 60s, and 70s". No n per band, threshold in the supplement (not obtained).

## Stored but not qualifying

**Kestenbaum 2023, Am J Kidney Dis, PMID 36241009, [10.1053/j.ajkd.2022.08.014](https://doi.org/10.1053/j.ajkd.2022.08.014)** (ARIC, CHS, MESA in TOPMed; 12,004 people; population-based). Results sentence: "6.6% in persons 50–60 years old, 9.0% in persons 60–70 years old, and 12.2% in persons greater than 70 years of age". Threshold: "variant allele frequency (VAF) > 2% in 74 pre-specified genes", whole genomes, median VAF of carriers 16 %. One band under 60, no n per band. The earlier pass searched this paper and missed the sentence.

## Read, nothing entered

| Source | What was read | Outcome |
|---|---|---|
| MacGregor, Easton, Blundell 2023, bioRxiv [10.1101/2023.12.21.572706](https://doi.org/10.1101/2023.12.21.572706) | bioRxiv tool: metadata and abstract. Current title: "Modelling the age-related deceleration of clonal haematopoiesis in UK Biobank" | **UK Biobank**, exomes of 420,000 cancer-free participants. Qualitative statement: "substantial deceleration of clonal expansion with age" for DNMT3A, TP53, TET2, "more consistent growth throughout life" for SRSF2, SF3B1, IDH2; the deceleration "happens mostly before the age of 40". Not published in a journal according to bioRxiv. No band entered. |
| Chi 2026, Cancer Sci, PMID 42053152, [10.1111/cas.70406](https://doi.org/10.1111/cas.70406), Tohoku Medical Megabank | PubMed tool, whole article | Population-based, 49,982 genomes at 30x, 1,234 carriers (2.5 %), VAF 2 % or more with 3 or more reads. By age: Figure 4A only; text gives "exceeding 5% in individuals aged ≥ 70 years" and "3.4% increase ... with each additional year of age". Median age 44. Best population-based candidate if the figure data can be had. |
| Coombs 2017, PMID 28803919 (cancer patients) | PMC XML: Table 1, methods | 8,810 patients, CH in 25 %; VAF 2 % or more and 8 reads in leukaemia genes, 5 % elsewhere. By age: Figure 1F only. No band. |
| Duployez 2020, PMID 32708264 | PMC XML, sentences | Lille comparison series of 1,833 patients "free of hematological malignancy": 10 %, 21 %, 37 %, 44 % at <60, 60–70, 70–80, >80. One band under 60, hospital patients, n per band not given. COVID-19 patients (122): 25 %, 38 %, 56 %, 82 %. Not entered. |
| Bhattacharya 2024, PMID 38197863, REPRIEVE (people with HIV) | PMC XML: tables, sentences | 223 / 4,486 (4.97 %), "38 of 373 (10.2%) among those aged ≥60 years"; VAF 0.02 or more, exomes. Bands 40-49 and 50-59 are in supplemental Table 4, not obtained (Europe PMC supplementary endpoint down). |
| Xue 2026, PMID 41195533, REPRIEVE targeted sequencing | PMC XML: Table 1 | Age distribution of the 4,490 sequenced (40–49: 2,266; 50–59: 1,852; ≥60: 372) but no carriers by age in the main tables. |
| Shannon 2024, PMID 38608257, CHIVE registry | PMC XML: Table 1, abstract | 181 people recruited from clonal-haematopoiesis clinics (99 with CH): enrolment depends on CH status, so the split by age (0/3, 1/15, 24/51, 74/112 at 18-29, 30-49, 50-64, 65+) is not a prevalence. Not entered. |
| Jakubek 2025, PMID 41025350, Women's Health Initiative | PMC XML: Table 1 | Women 60 and over only (bands 60 to 64, 65 to 69, ...). No band under 60. |
| Haring 2021, PMID 33619969, Women's Health Initiative | PMC XML: Table 1 | Age bands 50–54 to 75–79 by lifestyle score, not by CHIP. |
| Liu 2024, PMID 39764177; Sun 2025, PMID 40779931; Zhang 2025, PMID 40264090 | PMC XML: Table 1 | UK Biobank. Not entered. |
| Afridi 2026, PMID 43081625 (review) | PMC XML: Table 1 | Table by age group, but it repeats Jaiswal 2014 (5.6, 9.5, 11.7, 18.4 %) and gives words only under 60. |
| Reviews found by the sentence scan (Jaiswal and Libby 2020, Natarajan 2018, Evans 2020, Sano 2018, Kirmani 2025 and others) | sentences | All repeat Jaiswal 2014, Genovese 2014, Xie 2014, Acuna-Hidalgo 2017 or McKerrell 2015. No review table of prevalence by decade and cohort was found. |
| Eur J Prev Cardiol 2024, PMID 38349357 (4,300 asymptomatic Koreans aged 40-79; first author not read) | abstract only (no PMC copy) | 363 carriers (8.4 %), "prevalence increased with age". No band. A population-like cohort worth a later try. |
| Buscarlet 2017, PMID 28655780 | abstract only (no PMC copy) | 2,530 people aged 55 to 101, 13.7 % overall. No band; one band under 60 at most. |
| Cordua 2019, PMID 31217187, Danish General Suburban Population Study | abstract only | JAK2 V617F and CALR only, 19,958 people, 3.2 % positive. No band. |
| Arends 2018, PMID 29491455; stem-cell donor study in J Clin Oncol, PMID 30403573 | abstracts | Elderly only (437 elderly, 27.7 %; 500 donors aged 55 or more). No band. |
| Zink 2017, Ptashkin 2018, Hinds 2016, Gibson 2017 | E-utilities | No body released. Not read. |
| Small patient series with bands only at 55 or over (Mas-Peiro 2020, Vieceli Dalla Sega 2022, Kiefer 2021, Lassalle 2023, Moon 2023) | sentences | No band under 55. Not entered. |

## What could not be obtained

- Any numeric prevalence by age band from a population-based cohort other than UK Biobank with two bands under 60: TOPMed (Bick 2020 and later), Iceland, All of Us, BioVU, Mass General Brigham, Geisinger, FinnGen, Estonian Biobank, BioBank Japan gene mutations, China Kadoorie Biobank, China-PAR, HUNT, Rotterdam, Framingham, Swedish cohorts. For those with a PMC copy, the table and sentence scans found nothing; their age data are figures or supplements.
- All supplementary files (Europe PMC endpoint returned HTTP 500 today): REPRIEVE supplemental Table 4, Yun 2023 Additional file 1, Rhee 2025 supplement, Tohoku supplementary tables.
- Uddin 2022, Rossi 2021, Cook 2019, Guermouche 2020: not identified as separate full texts in this run beyond what the scans covered; no claim is made about them.
- n per band for Rhee 2025, Yun 2023, Kestenbaum 2023.
- Thresholds for Vijenthira 2024, Gelli 2024, Yun 2023.
- Preprints were not scanned (only the MacGregor preprint was opened).

## Things a user of these bands should know (facts about the sources)

- All nine qualifying cohorts are patients. Cancer patients carry more clonal haematopoiesis than healthy people of the same age, partly through therapy (Bolton 2020 is about exactly that), and three cohorts are sampled after chemotherapy (Mouhieddine, Rhee, part of Bolton).
- Thresholds span 0.3 % (Xu) to 5 % on 30x genomes (Qiu). Bolton, Xu and Jensen count mutations in any gene of a cancer panel, not only myeloid driver genes; Vijenthira counts myeloid-type CHIP only.
- Bolton, Xu and Vijenthira print bands with shared limits (40–50, 50–60). The JSON keeps the printed limits and the printed label.
- The JSON has three keys beyond the requested schema: `label` per band, `note` and `doi` per cohort, and a top-level `cohorts_not_qualifying` list holding Kestenbaum 2023.

## Retrieval log

| pmid | what was read | what it supports |
|---|---|---|
| 33106634 | PMC XML (E-utilities): Extended Data Table 1, results and methods passages | Bolton bands 0–10 to 80–90 with counts; VAF 2 %, 10 reads; n 24,146 |
| 34658138 | PMC XML: Table 1, methods passages | Xu seven bands with counts; VAF 0.3 %; n 11,725 |
| 36137598 | PMC XML: Table 1, methods and results passages | Qiu six bands with counts; VAF 0.05; n 6,016 |
| 39581597, 38104193, 39006763 | PMC XML: Table 1 | same registry, overlapping subsets; counts recorded above, not entered |
| 32533060 | PMC XML: Table 1, results passages | Mouhieddine six bands with counts; VAF 0.01; n 629 |
| 39321421 | PMC XML: Table 1, methods passages | Vijenthira six bands with counts; no threshold found; n 747 |
| 39592674 | PMC XML: Table 1, abstract | Gelli five bands with counts; n 76 |
| 33151258 | PMC XML: results sentence, methods passage | Jensen five bands with counts; VAF 2 %; n 69 |
| 40637687 | PMC XML: results sentence, Table 1 head, methods passages | Rhee four bands, percentages only; VAF 2 %; n 1,931 |
| 39896122, 37938837 | PMC XML: results sentences, Table 1 heads | sub-cohorts of Rhee 2025; not entered |
| 38087308 | PMC XML: results sentence, methods passages | Yun four bands, percentages only; n 415 |
| 36241009 | PMC XML: results sentence, methods passage | Kestenbaum three bands, percentages only; VAF above 2 %; n 12,004; not qualifying |
| preprint 10.1101/2023.12.21.572706 | bioRxiv tool: metadata, abstract | MacGregor 2023 uses UK Biobank; qualitative statement |
| 42053152 | PubMed tool: whole article | Tohoku: totals and threshold; age by figure only |
| 28803919 | PMC XML: Table 1, methods | Coombs: totals and thresholds; age by figure only |
| 32708264 | PMC XML: sentences | Lille series, one band under 60; not entered |
| 38197863, 41195533 | PMC XML: tables, sentences | REPRIEVE: totals, 60 and over; bands in a supplement |
| 38608257, 41025350, 33619969, 39764177, 40779931, 40264090, 43081625 | PMC XML: Table 1 | not usable (reasons above) |
| 38349357, 28655780, 31217187, 29491455, 30403573 | abstracts | no band |
| 28483762, 29872864, 27365426, 28068180 | E-utilities | no body released |
| 1,861 PMC articles and 3,214 abstracts | machine scan for age-band tables and sentences | candidates above; nothing else found |

Downloads are in `/mnt/data/xdev-cache/tmp/claude-1000/-home-<user>-SocrateAI-Scientific-Oncology-Epigenetics/e9d37158-00e1-4a47-89a4-f6d4381c7ee5/scratchpad/chip_indep` (subdirectories `dl`, `abs`) and the scripts in `/mnt/data/xdev-cache/tmp/claude-1000/-home-<user>-SocrateAI-Scientific-Oncology-Epigenetics/e9d37158-00e1-4a47-89a4-f6d4381c7ee5/scratchpad/chip_indep_scripts` (`mkjson.py` rebuilds the JSON and checks the sums). Neither is durable.
