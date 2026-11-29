Written 2026-11-29 by a language model; not human-checked.

# Unit U2 inputs: prevalence of clonal haematopoiesis by age, stem-cell numbers, clone growth (retrieval only)

Companion of `results/unitval_chip_inputs.json`. Retrieval only: no model was run, the plan `results/unitval_plan.md` was read and not changed, nothing here is compared with a model. All article content was retrieved from PubMed / PubMed Central (PubMed MCP tools) or, where PMC does not release XML, through the WebFetch tool on the PMC HTML page or the publisher page. Every number below was read in this run; nothing was filled from memory.

## How the sources were reached

Three access routes were used, and they are not equally reliable:

- **Direct**: the PMC full text (XML converted to text) or the PubMed abstract was returned to the retrieving model, which read the sentences itself. Figures are not included in this text; tables are, when the article has them as text.
- **WebFetch**: the PMC HTML page was fetched and a small model answered a question with verbatim quotes. The retrieving model saw the quotes, not the page. Used for Acuna-Hidalgo 2017, Zink 2017, Vlasschaert 2023 and Kessler 2022 (publisher page). These values deserve a human check against the article first.
- **Abstract only**: PubMed abstract, nothing else.

No figure was read in this run. Every prevalence that exists only as a curve or bar chart was left out.

## Access log per source

| Source | PMID | DOI | What was opened | Result |
|---|---|---|---|---|
| Jaiswal 2014 NEJM | 25426837 | [10.1056/NEJMoa1408617](https://doi.org/10.1056/NEJMoa1408617) | PMC4306669 full text, direct | 4 age bands from text (3 with counts), detection limit stated |
| Genovese 2014 NEJM | 25426838 | [10.1056/NEJMoa1409405](https://doi.org/10.1056/NEJMoa1409405) | PMC4290021 full text, direct | 2 broad bands from text; no numeric threshold in main text |
| Xie 2014 Nat Med | 25326804 | [10.1038/nm.3733](https://doi.org/10.1038/nm.3733) | PMC4313872 full text, direct | 5 decade bands from text, two versions; no n per band |
| Zink 2017 Blood | 28483762 | [10.1182/blood-2017-02-769869](https://doi.org/10.1182/blood-2017-02-769869) | PMC XML not released; abstract direct; PMC5553576 HTML through WebFetch | no usable band (figure only) |
| Kessler 2022 Nature | 36450978 | [10.1038/s41586-022-05448-9](https://doi.org/10.1038/s41586-022-05448-9) | PMC XML not released; PMC HTML returned a browser check; publisher page through WebFetch (Methods not in the returned text) | no band (Extended Data figure only), threshold not obtained |
| Kar 2022 Nat Genet | 35835912 | [10.1038/s41588-022-01121-z](https://doi.org/10.1038/s41588-022-01121-z) | PMC9355874 full text, direct | no band (figure only) |
| Bick 2020 Nature | 33057201 | [10.1038/s41586-020-2819-2](https://doi.org/10.1038/s41586-020-2819-2) | PMC7944936 full text, direct | no band (figure only); threshold and sensitivity statements |
| Vlasschaert 2023 Blood | 36652671 | [10.1182/blood.2022018825](https://doi.org/10.1182/blood.2022018825) | PMC XML not released; abstract direct; PMC10273159 HTML through WebFetch | no band (figure only); thresholds |
| McKerrell 2015 Cell Rep (added) | 25732814 | [10.1016/j.celrep.2015.02.005](https://doi.org/10.1016/j.celrep.2015.02.005) | PMC4542313 full text, direct | 3 bands from text, threshold stated |
| Acuna-Hidalgo 2017 AJHG (added) | 28669404 | [10.1016/j.ajhg.2017.05.013](https://doi.org/10.1016/j.ajhg.2017.05.013) | PMC XML not released; abstract direct; PMC5501773 HTML through WebFetch (first 100,000 of 129,719 characters, twice) | 5 decade bands with n per band |
| van Zeventer 2021 Blood Adv (added) | 33877299 | [10.1182/bloodadvances.2020004062](https://doi.org/10.1182/bloodadvances.2020004062) | PMC XML not released; abstract direct | 1 band (80 and over) |
| Lee-Six 2018 Nature | 30185910 | [10.1038/s41586-018-0497-0](https://doi.org/10.1038/s41586-018-0497-0) | PMC6163040 full text, direct | stem-cell number and division interval |
| Mitchell 2022 Nature | 35650442 | [10.1038/s41586-022-04786-y](https://doi.org/10.1038/s41586-022-04786-y) | PMC9177428 full text, direct | stem-cell number, N x tau, driver rate, fitness |
| Watson 2020 Science | 32217721 | 10.1126/science.aay9333 | not in PMC or Europe PMC; abstract direct; bioRxiv preprint page returned HTTP 403 | no number obtained from the paper itself |
| Fabre 2022 Nature | 35650444 | [10.1038/s41586-022-04785-z](https://doi.org/10.1038/s41586-022-04785-z) | PMC9177423 full text, direct | growth per gene, age-dependence statements |
| Robertson 2022 Nat Med | 35788175 | [10.1038/s41591-022-01883-3](https://doi.org/10.1038/s41591-022-01883-3) | PMC9307482 full text, direct | two variant fitness values; gene medians in figures only |

Abstracts also read and not used for a value: van Zeventer 2020 Blood (PMID 32243522; Lifelines aged 60 and over, CH at VAF 1 % or more in 39.1 % of controls matched to anaemic individuals, so not a population sample; mean VAF increase 0.56 % over 44 months, an absolute VAF change, not a rate), van Zeventer 2023 Cancer Cell (PMID 37146604; qualitative ranking of growth by gene), Guermouche 2020 Blood Adv (PMID 32761230; 82 healthy volunteers, 1 % threshold, "almost 40 %" over 50 years in bone marrow; one loosely worded band, not entered).

## Prevalence by age: each number and where it comes from

**Jaiswal 2014** (WES, 17,182 persons, median age 58, range 19 to 108; 746 persons with a mutation). Results text: "5.6% (95% CI, 5.0 to 6.3) of persons 60 to 69 years of age, 9.5% (8.4 to 10.8) of persons 70 to 79 years of age (219 of 2300 persons), 11.7% (8.6 to 15.7) of persons 80 to 89 years of age (37 of 317), and 18.4% (12.1 to 27.0) of persons 90 years of age or older (19 of 103)". The three bands with counts are entered as computed from counts (0.0952, 0.1167, 0.1845); 60 to 69 as read (no counts). Below 60: "very rare in samples obtained from patients younger than 40 years", no number; Figure 1 not read. Threshold: depth-dependent limit of detection, "At a sequencing depth of 84 reads, the limit of detection for SNVs was at a variant allele fraction of 0.035; the limit of detection for indels was 0.070"; median depth 84 (range 13 to 144); median VAF of mutations 0.09. Only previously described variants in 160 genes; TET2 and ASXL1 stated to be under-covered. The cohort is enriched in type 2 diabetes (7,860 of 17,182), which the paper associates with a modestly higher mutation frequency (odds ratio 1.3).

**Xie 2014** (WES of blood normals of 2,728 TCGA patients with solid cancers, no prior chemo- or radiotherapy; average coverage 107.5x). Text: "0.9% of the cases were in their 40s, 1.0% in their 50s, 1.8% in their 60s, 5.3% in their 70s, and 6.1% in their 80s". Including low-VAF hotspot calls: "1.2%, 1.3%, 2.2%, 6.1%, and 6.8% in their 40s, 50s, 60s, 70s, and 80s". Wording note: the first sentence reads as prevalence within each decade (it is introduced by "The overall frequency of blood-specific mutations increased with age"), and is entered as such; n per decade is in Figure 1b only. Threshold: first set, variant caller minimum frequency 0.1 for SNVs and 0.2 for indels, "64 mutations ... with VAFs above 10%"; second set adds events "greater than 2% variant allele fraction" with at least 3 reads at six hotspots only. These are people with a solid cancer, not healthy people.

**Acuna-Hidalgo 2017** (smMIP panel, 104 loci, 2,007 population controls aged 20 to 69, Nijmegen Biomedical Study; median unique coverage 845-fold). Through WebFetch, Results: "at least one CHDM was observed in 2.5% of the 20- to 29-year-old group, in 3.2% of the 30- to 39-year-old group, in 8.2% of the 40- to 49-year-old group, in 13.2% of the 50- to 59-year-old group, and in 20.6% of the 60- to 69-year-old group". Methods: samples per group 400, 405, 404, 403, 402 (sum 2,014; 7 later excluded, per-group n after exclusion not stated). 192 carriers overall. Carriers per band are in Figure 3A only and were not entered (the fetching model offered back-calculated counts; they were discarded). Inconsistency inside the paper for the youngest band: 2.5 % (Results), 2.3 % (Discussion), 3 % (abstract). Threshold: design target "VAF >= 0.002" (Introduction), "as low as 0.001" (abstract), observed range 0.0008 to 0.35; the calling rule is a read rule (both replicates with at least 2 reads for SNVs, 5 for indels), so 0.002 is not a hard cut-off.

**McKerrell 2015** (targeted hotspots, 15 loci; 4,219 recruited, 4,067 with adequate coverage, 105 with a clone, 3.24 %). Text: "from 0.2% in the 17–29 to 19.5% in the 90–98 years age group"; "rising from 1.5% in those aged 50–59 to 19.5% in those aged 90–98"; abstract "0.8% of individuals under 60". Threshold: "a threshold VAF of >=0.008 (0.8%)". Hotspots only (no TET2, no ASXL1, DNMT3A only at R882), so these are lower bounds on driver-defined clonal haematopoiesis. Other decades in Figure 1A only.

**Genovese 2014** (WES, 12,380 Swedish persons, mean age 55, range 19 to 93; 11,845 with usable data). Text: clonal haematopoiesis with candidate or unknown drivers "in 0.9% of participants younger than 50 years of age but in 10.4% of those older than 65 years"; candidate drivers only 0.7 % and 5.7 %; unknown drivers only 0.3 % and 4.6 %. No numeric VAF threshold in the main text ("unusual allelic fractions"; details in the Supplementary Appendix, not retrieved).

**van Zeventer 2021** (Lifelines, 621 individuals aged 80 and over, error-corrected panel of 27 genes). Abstract: clonal haematopoiesis "in the majority (62%)" at VAF 1 % or more. One band.

**No band obtained**: Zink 2017 (clonal haematopoiesis defined by more than 20 mosaic mutations genome-wide, WGS at 35.6x; text gives only 0.5 % under 35 "by definition" and "more than 50%" over 85; 1,403 of 11,262 overall); Bick 2020 (4,229 of 97,691; VAF above 2 %, with stated poor sensitivity below 5 % and about half between 5 and 10 % at 40x); Kar 2022 (10,924 of 200,453, 5.45 %); Kessler 2022 (40,208 of 628,388); Vlasschaert 2023 (UK Biobank 15,304, 3.6 %; All of Us 4,617, 4.8 %; VAF 2 % or more, at least 5 or 3 alternate reads, depth 20 or more). In all five the prevalence by age is a figure.

Things a user of these bands should know (facts about the sources, not an interpretation against the model):
- The cohorts with a stated threshold and at least four adult bands are Jaiswal 2014 (4 bands, 60 and over only, n 17,182), Xie 2014 (5 bands, n 2,728) and Acuna-Hidalgo 2017 (5 bands, n 2,007). Their thresholds differ by a factor 50 (0.035 to 0.10 against 0.002) and their gene sets differ.
- No cohort retrieved here gives numeric bands on both sides of age 60 with a conventional 2 % threshold. The large biobank cohorts that would (UK Biobank, TOPMed) publish it as figures or supplementary tables, which were not reachable.
- In whole-exome and whole-genome cohorts the nominal threshold understates the effective one (Bick 2020 and Jaiswal 2014 both say so).

## Stem cells

- Lee-Six 2018 (one man aged 59): "the 90% credibility interval for the number of stem cells actively contributing to circulating granulocytes at one time was 44,000-215,000" (abstract: 50,000 to 200,000); "time between successive self-renewal stem cell divisions is most credibly in the range of 2-20 months".
- Mitchell 2022 (10 subjects, 0 to 81 years): "steady-state haematopoiesis plateaus at an N tau of about 100,000 HSC-years", individual estimates and intervals 50,000 to 250,000; "at most 1-2 divisions per year" (symmetric) from telomere attrition; previous estimates of tau cited as 0.6 to 6 years; "a population of 20,000-200,000 long-term HSCs"; simulations used one year between symmetric divisions. Driver mutations "enter the HSC compartment at 2.0 x 10^-3 per HSC per year" (ABC); 3.6 to 10.0 x 10^-3 from dN/dS including weak drivers. 16.8 substitutions per cell per year (16.5 to 17.1).
- Watson 2020: the abstract says the paper "provide[s] bounds on the number of hematopoietic stem cells"; the bounds themselves were not obtained.

## Growth of clones

- Fabre 2022 (697 clones, 385 individuals aged 55 or older, median 13 years): "92.4% of clones expanded at a stable exponential rate over the study period"; DNMT3A and TP53 "approximately 5% per year"; TET2, ASXL1, PPM1D, SF3B1 "about 10% per year"; SRSF2, PTPN11, U2AF1 "15–20% per yr on average"; abstract range 5 % to more than 50 % per year (SRSF2 P95H); growth of unknown cause "approximately ±5% per year". No pooled all-gene average with an interval is stated in the text read.
- Change with age (Fabre 2022): "many clones grew more rapidly early in life compared with the rate in old age"; DNMT3A, BRCC3, TP53 "early growth was at least twice as fast as that measured during old age"; "almost no deceleration" for U2AF1, SRSF2 P95H, PTPN11, IDH1; TET2 "much less susceptible to deceleration"; splicing-gene clones expand only later in life; "challenging the premise that mutation fitness is constant over the human lifespan"; and, comparing with Watson 2020, "substantially faster in younger individuals (15.0% per year) compared with older individuals (6.2% per year) (from our study) (Supplementary Table 11)". Fabre also quotes "published fitness estimates of 11–19% per year based on cross-sectional VAF measurements" (Watson).
- Mitchell 2022: most drivers "s in the range 5–10%" with a heavy tail above 10 %; the 46 largest clones "s in the range of 10–30%"; "mutations with fitness effects s < 5% are unlikely to expand to more than 1% of HSCs over a human lifespan"; the model with constant fitness, constant population and constant driver acquisition "entirely explained" the late loss of clonal diversity. So Mitchell and Fabre differ on whether growth is constant over life; both statements are recorded.
- Robertson 2022 (Lothian Birth Cohorts, 85 individuals aged 70 to 90, 2 to 5 time points): U2AF1 Q157R fitness 33.5 %, DNMT3A R882H 16 %; TP53, SF3B1, SRSF2 fitter than JAK2 and DNMT3A; gene medians in figures only; no statement on change with age found.
- Watson 2020: abstract only, no numbers.

## What could not be obtained

- Any age-band table from UK Biobank (Kessler 2022, Kar 2022, Vlasschaert 2023), TOPMed (Bick 2020) or Iceland (Zink 2017): figures or supplementary files only. Supplementary files were not attempted.
- Kessler 2022 calling thresholds (Methods not returned).
- Genovese 2014 numeric threshold and Figure 2D curve (Supplementary Appendix).
- Jaiswal 2014 bands below 60 (Figure 1).
- Watson 2020 full text (not in PMC; preprint page refused): fitness per variant, N tau, bounds on stem-cell number.
- Robertson 2022 and Fabre 2022 per-gene values with intervals (figures and supplementary tables).
- Per-band carrier counts for Acuna-Hidalgo 2017, Xie 2014, McKerrell 2015.

## Retrieval log

| pmid | what was read | what it supports |
|---|---|---|
| 25426837 | PMC full text (direct), abstract | Jaiswal bands 60-69, 70-79, 80-89, 90+; counts; detection limit 0.035 at depth 84; n 17,182 |
| 25426838 | PMC full text (direct), abstract | Genovese bands under 50 and over 65; no numeric threshold; n 12,380 |
| 25326804 | PMC full text (direct) incl. Methods and Table 1 | Xie decade bands 40s to 80s, two versions; thresholds 0.10 and 0.02 at hotspots; n 2,728 |
| 28483762 | abstract (direct); PMC HTML via WebFetch | Zink definition of CH, 1,403 of 11,262, 0.5 % under 35 by definition, more than 50 % over 85; no band entered |
| 36450978 | abstract (direct); publisher page via WebFetch (no Methods) | Kessler totals; age prevalence is Extended Data Fig. 1 only |
| 35835912 | PMC full text (direct) | Kar totals (5.45 %), read and depth filters; age prevalence is a figure |
| 33057201 | PMC full text (direct) | Bick totals, VAF above 2 %, depth about 40x, sensitivity by VAF; age prevalence is a figure |
| 36652671 | abstract (direct); PMC HTML via WebFetch | Vlasschaert thresholds and overall prevalence; age prevalence is a figure |
| 25732814 | PMC full text (direct) incl. Table 2 | McKerrell bands 17-29, 50-59, 90-98; threshold 0.008; n 4,067 |
| 28669404 | abstract (direct); PMC HTML via WebFetch, two queries | Acuna-Hidalgo five decade bands, n per band, threshold statements, n 2,007, 192 carriers |
| 33877299 | abstract (direct) | Lifelines 80 and over: 62 % of 621 at VAF 1 % or more |
| 30185910 | PMC full text (direct) | HSC number 44,000-215,000; 2-20 months between symmetric divisions |
| 35650442 | PMC full text (direct) | N tau about 100,000 HSC-years; 20,000-200,000 HSCs; at most 1-2 symmetric divisions per year; driver rate 2.0e-3; fitness 5-10 % and 10-30 %; constant-fitness model statement |
| 32217721 | abstract (direct) only | qualitative statements only; no value |
| 35650444 | PMC full text (direct) | growth per gene group; 92.4 % stable; deceleration statements; 15.0 % against 6.2 % per year comparison with Watson |
| 35788175 | PMC full text (direct) | U2AF1 Q157R 33.5 %, DNMT3A R882H 16 %; cohort ages 70-90; no age-dependence statement |
| 32243522, 37146604, 32761230 | abstracts (direct) | read, no value entered (reasons above) |
