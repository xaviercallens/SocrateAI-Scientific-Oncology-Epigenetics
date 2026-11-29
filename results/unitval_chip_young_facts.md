Written 2026-11-29 by a language model; not human-checked.

# Prevalence of clonal haematopoiesis by age band, bands under 60: second retrieval pass

Companion of `results/unitval_chip_inputs_young.json`. Retrieval only: no model was run, nothing is compared with a model, no existing file was changed, and the unit-validation plans were not opened. `results/unitval_chip_facts.md` and `results/unitval_chip_inputs.json` were read first. Every number below was read in this run. No figure was read; anything that exists only as a curve or bar chart is listed under "not obtained".

## Result in short

- One biobank gave numeric bands on both sides of 60 with the conventional 2 % threshold: **UK Biobank exomes**, through two later papers that re-analyse it, not through Kessler, Kar or Vlasschaert.
  - Yu 2026 (n 360,451): 40-49 **1.41 %**, 50-59 **2.90 %**, 60-69 **5.70 %**. These are back-calculated (see below), not direct table values.
  - Zhang 2025 (n 454,168): under 60 **1.80 %** (4,508 / 249,933), 60 and over **4.68 %** (9,551 / 204,235). Direct counts from Table 1.
  - The two are the same people with different exclusions: one cohort, not two.
- Small studies with bands under 60: Midic 2020 (DNMT3A only, 1 % sensitivity, 40 people per band) and Young 2016 (20 women aged 51 to 76, threshold about 0.0001, 19 of 20 with a clone; the band cannot be split at 60).
- Nothing numeric by age band was obtained for TOPMed, Iceland, Geisinger, Mass General Brigham, All of Us, BioVU, FinnGen, China Kadoorie, BioBank Japan (gene mutations) or Lifelines under 60.

## How the sources were reached

- **PubMed tool**: PubMed search, metadata, ID conversion, and PMC full text returned directly to the retrieving model (Niroula 2021, Young 2016, Young 2019, Kamphuis 2023; abstracts only for Kessler 2022, van Zeventer 2021, Guermouche 2020, for which PMC releases no XML).
- **Europe PMC REST API** (`/fullTextXML`, `/supplementaryFiles`, `/search`): open-access XML and supplementary bundles downloaded to scratch and searched with small Python scripts (`python3 -I`). The retrieving model read the matching passages, not whole articles, for the papers marked "searched" below.
- **NCBI E-utilities** (`efetch db=pmc`): PMC XML, including author manuscripts, same treatment.
- **Publisher supplementary host** (static-content.springer.com): two supplementary workbooks of Kessler 2022 (an open-access article) were served directly and opened.
- Not attempted: PMC HTML pages (the earlier pass met a browser check there), NEJM, Blood and Cell Press supplementary hosts, anything behind a login.

Passages were located by pattern search (age-band patterns, "prevalence", "VAF"). A sentence worded in an unusual way can have been missed in the papers that were only searched; the papers from which numbers were entered had the relevant passage read in full.

## Where each entered number sits

**Yu 2026, BMC Med, PMID 41709299, [10.1186/s12916-026-04720-3](https://doi.org/10.1186/s12916-026-04720-3)** (UK Biobank). Methods: 502,411 participants, minus 45,181 without exome data, 22 with haematological malignancy, 96,757 with a psychiatric disorder at baseline, leaving 360,451; 13,602 (3.6 %) with CHIP; VAF 2 % or more, 74 genes, Mutect2, pipeline adapted from Vlasschaert 2023. Additional file 2, Supplementary Table 7, "The incidence of PDs in different age groups according to CHIP status":

| Age group | Overall | Non-CHIP | Any CHIP |
|---|---|---|---|
| 40-49 | 10,296 | 10,135 (12.26%) | 161 (13.64%) |
| 50-59 | 14,615 | 14,127 (12.17%) | 488 (14.09%) |
| 60-69 | 25,163 | 23,491 (15.85%) | 1,672 (18.66%) |

The cells are numbers of incident psychiatric disorders and their percentage within the stratum, not numbers of participants. The stratum sizes were obtained by dividing events by percentage, which is a derivation made here:

| Age group | Non-CHIP n (rounding range) | CHIP n (rounding range) | Prevalence (range) |
|---|---|---|---|
| 40-49 | 82,667 (82,634-82,701) | 1,180 (1,180-1,181) | 0.01408 (0.01407-0.01409) |
| 50-59 | 116,081 (116,033-116,128) | 3,463 (3,462-3,465) | 0.02897 (0.02895-0.02899) |
| 60-69 | 148,208 (148,161-148,255) | 8,960 (8,958-8,963) | 0.05701 (0.05698-0.05704) |

Check: CHIP strata sum to 13,604 against 13,602 stated; non-CHIP strata sum to 346,956 (range 346,828 to 347,084) against 346,849 stated. The reading rests on the percentages being "events / participants in the stratum"; the totals agreeing is the evidence for that. This is the entry a human should check first. The JSON marks the three bands "computed from counts" with the derivation in the note.

**Zhang 2025, BMC Med, PMID 40264090, [10.1186/s12916-025-04077-z](https://doi.org/10.1186/s12916-025-04077-z)** (UK Biobank). Table 1, rows "Age < 60: 4508 (32.1) | 245,425 (55.8)" and "≥ 60: 9551 (67.9) | 194,684 (44.2)", columns with CHIP (14,059) and without CHIP (440,109). Methods: 3,296 with prevalent haematological malignancy and 12,058 with autoimmune thyroid disease excluded; filters "total read depth of ≤ 20, minimum read depth for the alternate allele < 5, and VAF < 2%" removed.

**Midic 2020, Leukemia, PMID 32457355, [10.1038/s41375-020-0869-y](https://doi.org/10.1038/s41375-020-0869-y)**. Results, section "Age-associated increase of somatic DNMT3A mutations in healthy individuals": 0/40 (0-19), 2/40 (20-39), 1/40 (40-59), 3/40 (60-79) with the DNMT3A assay at 1 % sensitivity; 7/50 (80 and over) from the 30-gene panel at 5 % sensitivity. Two assays in one series.

**Young 2016, Nat Commun, PMID 27546487, [10.1038/ncomms12484](https://doi.org/10.1038/ncomms12484)**. Results: 19/20 individuals with a clonal SNV "in at least one time point"; VAF 0.0003 to 0.1451; Methods: VAF > 0.0001; Table 1: ages 51.2 to 65.1 and 63.0 to 76.2.

**Kamphuis 2023, HemaSphere, PMID 36698617, [10.1097/HS9.0000000000000821](https://doi.org/10.1097/HS9.0000000000000821)** (Lifelines, 60 and over). Results: CH in 39.3 % of controls matched to thrombocytopenia cases and 37.7 % of controls matched to thrombocytosis cases; n 613 and 175 from the legend of Figure 2; VAF at least 1 %, 27 genes. Matched controls, so not a population sample. Age groups within 60 and over: Figure 2A,B only.

## Entered without bands (totals and thresholds only)

- **Niroula 2021, Nat Med, PMID 34663986, [10.1038/s41591-021-01521-4](https://doi.org/10.1038/s41591-021-01521-4)**: UK Biobank 2,708 / 46,706 (5.8 %) myeloid CHIP, age 40-70; Mass General Brigham Biobank 431 / 8,677 (5.0 %), age 18-92, median 48. VAF 0.02 or more, depth 20 or more, 3 or more variant reads. By age: Fig. 1a and Extended Data Fig. 4b (fitted curves).
- **Stacey 2023, Nat Genet, PMID 37932435, [10.1038/s41588-023-01555-z](https://doi.org/10.1038/s41588-023-01555-z)**: Iceland 45,510 + UK Biobank 130,709 genomes; clonal haematopoiesis defined by a count of low-VAF singleton mutations (0.10 to 0.25), not by drivers; 16,306 with CH (9.3 %); "uncommon in under 45-year-olds ... approaching 50% by age 80". The definition was calibrated to "around 1% at age 40". By age: Extended Data Fig. 1b,c.
- **Yang 2026, Fundam Res, PMID 42846414, [10.1016/j.fmre.2025.09.012](https://doi.org/10.1016/j.fmre.2025.09.012)**: China-PAR, 1,085 / 6,113 (17.7 %), mean age 53.8. By age: Figure S2.
- **Terao 2020, Nature, PMID 32581364, [10.1038/s41586-020-2426-2](https://doi.org/10.1038/s41586-020-2426-2)**: BioBank Japan, 179,417 participants. **Mosaic chromosomal alterations, not gene-mutation CHIP**; kept as a separate, labelled entry. Only "more than 35.0% (s.e. 1.4%) of individuals older than 90 years".

## Not obtained, and why

| Source | What was tried | Outcome |
|---|---|---|
| Kessler 2022 Nature (PMID 36450978), UK Biobank + Geisinger | PMC XML not released (PubMed tool, Europe PMC, E-utilities all return abstract only); Europe PMC: "not open access one"; supplementary workbook MOESM5 (Tables S1 to S33) and MOESM3 (consortium names) downloaded from the publisher host | No table of prevalence by age in S1-S33 (they are association, fine-mapping and PheWAS tables). Extended Data Fig. 1 remains the only place. Methods and thresholds still not read. |
| Kar 2022 Nat Genet (PMID 35835912), UK Biobank | Europe PMC supplementary bundle; workbook MOESM3 (Tables ST1 to ST42) opened | No prevalence-by-age table (ST4 lists 11,697 driver mutations with VAF but without age). The two supplementary PDFs (MOESM1, MOESM2) were downloaded and not read. |
| Bick 2020 Nature (PMID 33057201), TOPMed | Europe PMC supplementary bundle | Bundle holds one empty image; author manuscript, supplementary tables not served. Not obtained. |
| Zink 2017 Blood (PMID 28483762), Iceland | Europe PMC and E-utilities | No XML released, no supplementary bundle. Not obtained. |
| Vlasschaert 2023 Blood (PMID 36652671), UK Biobank + All of Us | Europe PMC and E-utilities | No XML released, no supplementary bundle. Not obtained. |
| van Zeventer 2021 Blood Adv (PMID 33877299), Guermouche 2020 Blood Adv (PMID 32761230) | PubMed tool, Europe PMC | Abstract only (already in the first pass). Guermouche: 82 volunteers, 1 % threshold, "almost 40 %" over 50, mean age 62.8 with CH against 38.6 without; no band. |
| Lifelines under 60 | Kamphuis 2023 (read), Kamphuis 2025 BJH (PMID 40754673, abstract) | Both sequenced only people aged 60 and over. No Lifelines data under 60 found. |
| Young 2019 Haematologica (PMID 31004019) | Full text read | 97 % of 105 participants (AML cases and controls together) at VAF 0.0001 or more; no control-only figure, no age split. Not entered. |
| Jakubek 2023 Transl Res (PMID 36414227), review | PMC XML searched | Prose only: "CHIP is present in <1% of the population at age <40, but rises to a prevalence >50% by age 90" (the second half depends on sensitive assays); mLOY about 40 % by age 70; autosomal mCA about 1 to 5 % over 70. No table by decade. |
| All of Us | Zhang and Cheng 2025 J Hematol Oncol (PMID 41137150; 9,476 carriers of 245,388) and Zhao 2026 Arthritis Rheumatol (PMID 41847932; UK Biobank, All of Us, BioVU, Mass General Brigham) searched | Age trends in supplementary figures only (S1; S2A,B). Zhao notes BioVU has "the highest prevalence at all age groups" and excluded people under 40. No numbers. |
| Kestenbaum 2023 AJKD (PMID 36241009), ARIC / CHS / MESA | PMC XML searched | Mean ages only (ARIC 57, CHS 72); no prevalence by band. |
| Wong 2023 Nature, Gu 2023 Nat Genet, Agrawal 2022 Blood, Dawoud 2022 Leukemia, Zhao 2026 Stroke, Brogan 2025, Nandi 2026, Lai 2025, Cui 2026, Ding 2026 (UK Biobank and other biobank re-analyses) | PMC XML searched for age-category counts by CHIP status | No such table found by the search. |
| Tian 2023 J Clin Oncol, Flynn 2026 and Schuermans 2025 JAMA Cardiol, Bhattacharya 2021 JAMA Cardiol, Li 2026 Geroscience | E-utilities | No body released. Not read. |
| Wang 2024 PNAS (PMID 38359296) | Europe PMC XML searched | Elderly only (90 and over against "common elderly"): 78 / 105 (74.3 %) with CH in the longevous group. No band under 60. Not entered. |
| Ronchini 2024 PLoS One (PMID 38198467) | Europe PMC XML searched | COVID-19 patients and 19 controls; 3/5 controls aged 50-59 and 4/6 aged 60-69 with a clone at high sensitivity. Too small and not a population sample. Not entered. |
| MacGregor et al. 2023, preprint "The age-related deceleration of clonal haematopoiesis in 420,000 healthy adults" | Seen in a Europe PMC search result only | Not opened. Its title suggests it tabulates or models UK Biobank prevalence by age; a candidate for a later pass. |
| Uddin 2022, Buscarlet 2017 (PMID 28655780, no PMC copy), Rossi 2021, Cook 2019, FinnGen, China Kadoorie, BioBank Japan gene-mutation CHIP (Saiki 2021), Geisinger alone, BioVU alone | Not reached in this run | Not attempted beyond the searches above; no claim is made about them. |

## Things a user of these bands should know (facts about the sources)

- The UK Biobank bands are the only ones here from a large cohort with a 2 % nominal threshold on both sides of 60, and both come from secondary analyses whose purpose was something else (psychiatric and thyroid outcomes). Each excludes people with the outcome at baseline. Neither is the cohort definition of Kessler, Kar or Vlasschaert.
- UK Biobank covers 40 to about 70 only; there is no band under 40 and none over 70.
- Exome depth: with a minimum of 5 (Zhang) alternate reads, a 2 % clone is called only at depth 250 or more; the effective threshold is higher than 2 % and depends on gene coverage. Neither paper quantifies this.
- The two UK Biobank entries disagree a little on the pooled under-60 prevalence (1.80 % in Zhang; 4,643 / 203,392 = 2.28 % from the Yu strata) and on the overall prevalence (3.1 % against 3.6 %). Same biobank, different filters and exclusions.
- Midic 2020 and Young 2016 are small (40 per band; 20 in all). Young 2016's single band covers ages 51 to 76 and counts a person as positive if a clone was seen at either of two samples ten years apart.

## Retrieval log

| pmid | what was read | what it supports |
|---|---|---|
| 41709299 | Europe PMC XML (methods, results passages); Additional file 2 (.docx) Supplementary Tables 7 and 8 | UK Biobank bands 40-49, 50-59, 60-69 (back-calculated); n 360,451; 13,602 carriers; VAF 2 % |
| 40264090 | PMC XML via E-utilities: abstract, methods passages, Table 1 | UK Biobank bands under 60 and 60 and over (counts); n 454,168; filters |
| 32457355 | Europe PMC XML: abstract, methods and results passages | Midic bands 0-19, 20-39, 40-59, 60-79, 80 and over; sensitivities 1 % and 5 % |
| 27546487 | PMC full text (PubMed tool), whole article and Table 1 | Young 2016: 19/20, VAF > 0.0001, ages |
| 31004019 | PMC full text (PubMed tool), whole article | Young 2019: 97 % of 105, no age split; not entered |
| 36698617 | PMC full text (PubMed tool), whole article | Lifelines matched controls 60 and over: 39.3 % of 613, 37.7 % of 175; VAF 1 % |
| 34663986 | PMC full text (PubMed tool), whole article | Niroula totals for UK Biobank and Mass General Brigham; filters; age by figure only |
| 37932435 | Europe PMC XML, searched | Stacey barcode-CH definition, totals, calibration at age 40; age by figure only |
| 42846414 | Europe PMC XML, searched | China-PAR total 1,085 / 6,113; age by figure only |
| 32581364 | PMC XML via E-utilities, searched | Terao mCA (not CHIP): 179,417; more than 35.0 % over 90 |
| 36450978 | abstract (PubMed tool); supplementary workbooks MOESM3, MOESM5 (sheet list and headers) | Kessler: no age table in S1-S33 |
| 35835912 | supplementary workbook MOESM3 (sheet list and headers) | Kar: no age table in ST1-ST42 |
| 33057201, 28483762, 36652671 | Europe PMC supplementary endpoint; E-utilities | nothing served; not obtained |
| 33877299, 32761230, 40754673 | abstracts (PubMed tool) | no new band |
| 36414227 | PMC XML via E-utilities, searched | review prose on prevalence under 40 and at 90; no table |
| 41847932, 41137150 | Europe PMC / E-utilities XML, searched | All of Us, BioVU, MGB: age in supplementary figures only |
| 36241009, 37046084, 37620601, 35714308, 34413458, 41948817, 40524801, 42871440, 40679991, 41779596, 42983463, 38359296, 38198467, 40569832 | XML searched for age-band counts | nothing usable (reasons in the table above) |
| 36480766, 41206888, 40884495, 34106216, 40830311 | E-utilities | no body released; not read |

Downloads and helper scripts are in the session scratch directory `/mnt/data/xdev-cache/tmp/claude-1000/-home-xavkal-SocrateAI-Scientific-Oncology-Epigenetics/e9d37158-00e1-4a47-89a4-f6d4381c7ee5/scratchpad/chip_young` (subdirectories `dl`, `kar_supp`, `kessler_supp`, `yu_supp`, `scripts`); it is not durable.

## Independent machine check of the UK Biobank back-calculation (2026-11-29, main session; not a human check)
The three rows of Supplementary Table 7 were re-read from the .docx by a separate script: 40-49: 10,296; 10,135 (12.26%); 161 (13.64%). 50-59: 14,615; 14,127 (12.17%); 488 (14.09%). 60-69: 25,163; 23,491 (15.85%); 1,672 (18.66%). They match the cells transcribed above. Recomputed: carriers 1,180, 3,463, 8,960 (sum 13,604 against 13,602 stated); prevalence 1.408 %, 2.897 %, 5.701 %. What stays an assumption: that each percentage is events over participants of the stratum (supported by the totals). Cross-check: Zhang 2025, same biobank with a stricter read filter, gives 1.80 % under 60 against 2.28 % pooled here: the level differs by about a quarter between the two analyses; the unit uses the shape within one analysis.
