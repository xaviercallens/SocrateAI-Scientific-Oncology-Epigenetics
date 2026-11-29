Written 2026-11-29 by a language model; not human-checked.

# Inputs for units U7 (crypt fission) and U1 (mutation burden by age): retrieval facts

Data retrieval only. No model was run and no unit was judged. The plan `results/unitval_plan.md` was read and not changed. Values are in `results/unitval_crypt_inputs.json` (17 rows) and `results/unitval_mutation_inputs.json` (34 rows). All sources were retrieved from PubMed and PubMed Central through the PubMed tools; DOIs are in the retrieval log at the end.

## How the sources were read

- Three texts came back whole and were read in full: Olpe 2021 (PMID 33895166), Baker 2014 (PMID 25127143) and its 2019 correction note (PMID 31116993).
- All other PMC full texts were too large to display and were saved to disk. They were read by keyword extraction (rate, "per year", "linear", "exponential", donors, ages) with a few hundred characters of context, plus targeted slices around each number. They were **not** read from start to end. A statement that sits far from those keywords can have been missed.
- Supplementary tables and figures were not accessible. Any number that exists only in a figure (boxplot, scatter) or a supplementary table was not read.
- Five papers are not in PMC and were read as abstracts only: Lee-Six 2019 (31645730), Moore 2021 (34433962), Abascal 2021 (33911282), Lawson 2020 (33004514), Moore 2020 (32350471).
- No number was filled from memory. Where a `lo`/`hi` was computed here from a printed "mean ± x", the row's note says so.

## PART U7: crypt fission and fusion in normal human colon

All rates are per crypt per year, as a fraction (0.0068 = 0.68 % per year).

### Wild-type (neutral clonal marks)

| Rate | Interval | What | Place in source |
|---|---|---|---|
| 0.0068 | 95% CI ± 0.0015 | fission, mPAS+ crypts, patch-size model | 29779891, Results "Clonal Expansion beyond the Crypt"; Fig. 3K legend |
| 0.0072 | 95% CI ± 0.0015 | fission, MAOA− crypts | same |
| 0.007 | 95% CI 0.005–0.009 | mPAS fission, restated | 33895166, Results "Crypt Fission and Fusion Are Regulated Independently" |
| 0.003 | 95% CI 0.001–0.006 | **fusion**, mPAS | 33895166, same paragraph |
| 0.028 | SD 0.007 | fission, CCO− patches, 20 patients aged 42–85; **original value, later corrected** | 25127143, Results "Evolutionary Dynamics of Colonic Crypts" |
| 0.009 | none | the same data with single CCO− crypts included in the fit | 31116993, correction note, point 3 |
| 0.011 | range 0.002–0.024 | fission with fusion modelled at an equal rate, 14 disease-free patients | 30872394, Results "Revision of the crypt fission rate"; Table 1 |
| 0.009 | range 0.002–0.018 | the same data, fission-only model | 30872394, same paragraph |

Notes on what is measured:
- Nicholson 2018 and Olpe 2021 infer the fission rate from the age-related size distribution of mutant patches (pure birth model). Fusion is not subtracted. Nicholson reports a simulation in which fusion has "a very modest effect" on patch size (Fig. S4, not read).
- Olpe 2021 estimates fusion separately from counts of fusion/fission intermediates, under the assumption that both take the same time. The authors state that homeostatic fission and fusion "closely correspond". The source prints no net rate (fission minus fusion).
- Baker 2019 (Gut) sets fusion equal to fission in a birth-death patch model, so the printed number is both the fission and the fusion rate and net crypt growth is zero by construction. Table 1 gives a per-patient rate with a 95% CI for 14 disease-free patients (lowest 0.002 (0.001–0.003), highest 0.024 (0.020–0.028)).
- Baker 2014's 0.028 is superseded. The correction note states that leaving out single CCO− crypts inflated the estimate; with them the rate is 0.009, which the authors call similar to Nicholson's 0.0068. Two smaller corrections each give 0.027.
- Nicholson 2018 cites earlier estimates of 3 % to 22 % of crypts per year (Totafurno 1987; Baker 2014). These older sources were not retrieved.

### Mutant crypts

| Genotype | Rate | Interval | Tissue | Place in source |
|---|---|---|---|---|
| STAG2 loss | 0.0215 | 95% CI ± 0.0027 | normal colon | 29779891, same paragraph and Fig. 3K legend |
| KDM6A loss | 0.036 | 95% CI 0.032–0.041 | normal colon | 33895166, Results "KDM6A-negative Clones Expand by 5-Fold Increased Crypt Fission" |
| KRAS activating (codons 12/13) | 0.12 | 95% CI 0.108–0.137 | normal colon, 256 individuals aged 20–91, 35 with a mutation | 33895166, Results "Defining a Homeostatic Threshold" |
| KRAS G12D / codons 12–13 | 0.07 | none in text | normal colon | 29779891, Results "Clone Dynamics and Kras Mutation" |
| germline APC+/− (AFAP/FAP), non-dysplastic | 0.017 | range 0.0099–0.032 | FAP/AFAP normal mucosa, 7 patients | 30872394, Results; Table 1 |
| germline APC+/− (AFAP), non-dysplastic | 0.028 | SD 0.004 | AFAP normal mucosa; **uncorrected 2014 method** | 25127143, Results |
| germline APC+/− (FAP), non-dysplastic | 0.034 | SD 0.007 | FAP normal mucosa; **uncorrected 2014 method** | 25127143, Results |
| STAG2 loss, fusion | 0.004 | 95% CI 0.003–0.007 | normal colon | 33895166 |
| KDM6A loss, fusion | 0.007 | 95% CI 0.003–0.014 | normal colon | 33895166 |

Notes:
- The two KRAS values are not independent. Olpe 2021 states that the 12 % (17-fold) estimate extends the Nicholson 2018 data set (130 new individuals) and replaces the earlier 7 % (10-fold). The 7 % has an interval only as a boxplot (Fig. 4E), which was not read.
- KRAS rates are inferred from mutant allele frequencies in tissue sections by age through a model with two parameters (fixation rate and fission rate). They are not counted patches.
- The germline APC+/− values describe crypts with one APC allele lost in every cell, not a somatic clone. Baker 2019 found no significant difference from disease-free colon (p = 0.11) and states the study was not powered for small differences. For APC−/− (adenoma) Baker 2014 prints only "an order of magnitude increase", no rate per year. Table 1 of Baker 2019 prints 0.033 (0.024–0.042) for one FAP patient while the prose gives a maximum of 0.032.
- The Baker 2014 FAP/AFAP values carry the fitting error that the correction note describes for the wild-type value. The note gives no revised FAP value.

### Not obtained for U7

- No rate was found for PTEN, BRAF, ARID1A or somatic APC loss in normal (non-polyposis) mucosa. Two PubMed searches on crypt fission with these genes returned nothing usable.
- Lee-Six 2019 (31645730): abstract only; it gives no fission or expansion rate (it states that driver mutations were present in around 1 % of normal crypts in middle-aged individuals).
- Gabbutt 2022 (34980912): full text retrieved; the words "fission" and "fusion" do not occur in the PMC text. No crypt fission rate.
- PMID 18829530 (P-cadherin) came up in a search and is a mouse fission study; not used.
- Intervals for KRAS in Nicholson 2018, and all supplementary material.

## PART U1: mutation burden of normal cells regressed on donor age

Rates are substitutions (single-base) per genome or per cell per year unless stated. The place in the source is the Results paragraph on mutation burden unless stated.

### Sources that state or fit a linear rise

| Tissue, cell | Rate per year (95% CI) | Donors, ages | Statement | PMID |
|---|---|---|---|---|
| Colon, stem cells (organoids) | about 36 (26.9–50.6) | 6; 3–87 over all tissues | linear mixed model; "mutations accumulate steadily" | 27698416 |
| Small intestine, stem cells | about 36 (25.8–43.6) | 9 | same | 27698416 |
| Liver, stem cells | about 36 (11.9–60.1) | 5 | same | 27698416 |
| Colon, crypts | 47 | not extracted | linear regression, non-significant intercept | 35418684 |
| Blood, HSPC clones | 14.2 (6.1–22.4) | 5 adults 26–63, 2 cord blood | "in a linear fashion from birth throughout adult life" | 30485801 |
| Blood, HSC/MPP colonies | 16.8 (16.5–17.1) | 10; 0–81 | "accumulated linearly in HSC/MPPs throughout life" | 35650442 |
| Blood, HSPC | 16 (13–19) | 7; 0–81 | "increased linearly with age across all cell types" | 35948631 |
| Naive B / memory B | 15 (12–18) / 17 (6–28) | same | same | 35948631 |
| Naive T / memory T | 22 (19–25) / 25 (17–32) | same | same | 35948631 |
| Neurons, prefrontal cortex (PTA) | 16.5 | 17; infant to elderly | linear model fitted | 36163278 |
| Skeletal muscle, satellite cells | 13.1 ± 2.7 | 7; 21–24 and 64–78 | linear fit, robust mixed model | 29476074 |
| Kidney tubule KT1 / KT2 | 11.7 / 56.6 | 6; 30–38 and 63–69 | linear mixed models | 31849330 |
| Subcutaneous / visceral fat | 17.5 / 27.2 | subset of the 6 | same | 31849330 |
| Bronchus, basal cells | 22 (20–25) | 16 incl. smokers | SBS5 "accumulating linearly with age" | 31996850 |
| Prostate, epithelium | 16.4 (9.7–23.2) | 8; 22–78 | "The relationship was linear across the age range studied here" | 33657416 |
| Neurons and other tissues (NanoSeq) | not in abstract | — | neurons accumulate "at a constant rate throughout life" | 33911282 (abstract) |

Detail relevant to linearity in adults: Mitchell 2022 (35650442, Methods) prints the slope by age subset: 17.56 (17.32–17.78) with cord blood and the youngest adult, 17.21 (16.12–18.3) for donors aged 29 to 63, and 18.84 (16.82–20.86) for the five donors aged 63 to 81, and calls these "very consistent".

Two studies have only two age clusters (muscle 29476074; kidney and fat 31849330), so a line is fitted through two groups and the shape between them is not observed.

### Sources with a rate but no linearity statement found

| Tissue, cell | Rate per year | Donors, ages | PMID |
|---|---|---|---|
| Neurons, prefrontal cortex (MDA) | about 23 | 15; 4 months–82 years | 29217584 |
| Neurons, dentate gyrus (MDA) | about 40 | 6 of the 15 | 29217584 |
| Pyramidal neurons | 16–21 (range of estimates) | not extracted | 35444284 |
| Cardiomyocytes, tetraploid | 124 per cell (0.010 per Mb) | 12; 0.4–82.7 years | 36051457 |
| Liver, hepatocytes (microdissections) | 33 (−17 to 84), p = 0.18 | 5 normal + 9 cirrhotic | 31645727 |
| Bronchus, never-smokers | "roughly" 28 | 14; 11–86 years | 35410377 |
| Endometrium, glands | about 29 | not in abstract | 32350471 (abstract) |

Luquette 2022 (36163278) reports that the MDA-based neuron rate falls from 31 to 22 after removal of an amplification signature and to 19 without one elderly outlier, and concludes a rate "closer to 16" per year.

### Healthy adult tissue where the authors fitted or stated a non-linear rise

1. **Liver, differentiated hepatocytes, single-cell sequencing** (Brazhnik 2020, PMID 32064334; 12 healthy donors aged 5 months to 77 years, 48 cells). Fig. 1A legend: "Data indicate an exponential increase in mutation frequency with donor age" (R = 0.892, P = 1.16 × 10⁻⁶). Medians: 1222 ± 855 substitutions per cell at 36 years or younger, 4054 ± 1168 at 46 years or older; four outlier cells with 20,557 to 37,897 excluded. No rate per year is printed.
2. **Blood, B lymphocytes, single-cell sequencing** (Zhang 2019, PMID 30992375; 14 healthy donors, newborn to 106 years, 56 cells). Fig. 1A legend: regression "using exponential model nonlinear least squares regression". Median substitutions per cell: 463.4 (newborn), 1,181.9 (27–30 years), 2,101.7 (52–75 years), 3,127.0 (97–106 years). No rate per year is printed.

What these two do and do not show, from the text read:
- In both, the exponential form is the model the authors chose. In the passages extracted, no test of the exponential model against a linear model was found, so a **significant** departure from linearity is not documented by what was read. The full texts were read by keyword only; a test elsewhere in the text or in the supplement cannot be excluded.
- For the same tissues, other sources report a linear rise or fit a linear model: Machado 2022 for naive and memory B cells (35948631), Blokzijl 2016 for liver stem cells (27698416), Brunner 2019 for hepatocytes with a non-significant age effect (31645727).
- Both studies use whole-genome amplification of single cells. Luquette 2022 documents amplification artefacts for that class of method in neurons.

Other non-linear statements found, not about burden against age: Huang 2022 (35410377) reports that the mutation frequency in smokers rises with pack-years up to about 23 pack-years and then stays constant (exposure, not age); Choudhury 2022 (36051457) uses an exponential model for the probability of a gene knockout, not for burden.

### Sources without a usable regression

- Lee-Six 2018 (30185910): one subject; no regression on age.
- Martincorena 2018 (30337457): oesophagus, 9 donors aged 20 to 75; burden "roughly increasing with donor age", from several hundred mutations per cell in the twenties to over 2,000 late in life (lower bounds); no slope printed.
- Lee-Six 2019 (31645730), Moore 2021 (34433962), Lawson 2020 (33004514): abstracts only, no rate. Abascal 2021 (33911282): abstract only, no rate; Luquette 2022 cites it for 17.1 substitutions and 2.5 indels per year in neurons (second-hand, not entered).

### Not obtained for U1

- Per-tissue rates of Moore 2021 (29 cell types, including spermatogonia), Abascal 2021, Lawson 2020 (bladder) and Lee-Six 2019 (colon crypts): full texts are not in PMC.
- Donor numbers and ages for the human colon data in Cagan 2022 and for Miller 2022; age range of the normal livers in Brunner 2019 and of the cohort in Yoshida 2020.
- Skin, stomach, pancreas, placenta and germline (testis) regressions were not searched beyond the list above.
- Two broad PubMed searches for non-linear accumulation returned no hits; the two exponential-model studies were found through a citation lookup of known single-cell papers, so the search for departures is not systematic.

## Retrieval log

| PMID | What was read | What it supports |
|---|---|---|
| 29779891 | PMC5989058 full text, keyword extraction and slices. [DOI](https://doi.org/10.1016/j.stem.2018.04.020) | U7: neutral fission 0.68 % and 0.72 %, STAG2 2.15 %, KRAS 7 % |
| 33895166 | PMC8377717 full text, read whole. [DOI](https://doi.org/10.1053/j.gastro.2021.04.035) | U7: KDM6A 3.6 %, KRAS 12 %, fusion rates |
| 25127143 | PMC4471679 full text, read whole. [DOI](https://doi.org/10.1016/j.celrep.2014.07.019) | U7: original 0.028 wild-type, FAP/AFAP values |
| 31116993 | PMC6533202 correction note, read whole. [DOI](https://doi.org/10.1016/j.celrep.2019.05.035) | U7: corrected wild-type 0.009 |
| 30872394 | PMC6839731 full text, keyword extraction, Table 1 read whole. [DOI](https://doi.org/10.1136/gutjnl-2018-317540) | U7: fission with fusion 0.011, FAP/AFAP 0.017 |
| 31645730 | abstract only. [DOI](https://doi.org/10.1038/s41586-019-1672-7) | U7 and U1: no rate |
| 34980912 | PMC9110299 full text, keyword search. [DOI](https://doi.org/10.1038/s41587-021-01109-w) | U7: no fission rate |
| 18829530 | PMC2561210 full text, keyword search. [DOI](https://doi.org/10.1158/0008-5472.CAN-08-0020) | nothing (mouse) |
| 27698416 | PMC5536223 full text, keyword extraction. [DOI](https://doi.org/10.1038/nature19768) | U1: colon, small intestine, liver stem cells |
| 35418684 | PMC9021023 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-022-04618-z) | U1: human colon crypts 47 per year |
| 30485801 | PMC6289083 full text, keyword extraction. [DOI](https://doi.org/10.1016/j.celrep.2018.11.014) | U1: blood HSPC 14.2 |
| 30185910 | PMC6163040 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-018-0497-0) | U1: no regression |
| 35650442 | PMC9177428 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-022-04786-y) | U1: blood HSC/MPP 16.8, slopes by age subset |
| 35948631 | PMC9402440 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-022-05072-7) | U1: HSPC, B and T lymphocytes |
| 30992375 | PMC6500118 full text, keyword extraction. [DOI](https://doi.org/10.1073/pnas.1902510116) | U1: B lymphocytes, exponential model |
| 32064334 | PMC6994209 full text, keyword extraction. [DOI](https://doi.org/10.1126/sciadv.aax2659) | U1: hepatocytes, exponential statement |
| 31645727 | PMC6837891 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-019-1670-9) | U1: liver 33 per year, not significant |
| 29217584 | PMC5831169 full text, keyword extraction. [DOI](https://doi.org/10.1126/science.aao4426) | U1: neurons 23 and 40 |
| 36163278 | PMC9833626 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41588-022-01180-2) | U1: neurons 16.5; artefact note |
| 35444284 | PMC9357465 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-022-04640-1) | U1: neurons 16–21 |
| 33911282 | abstract only. [DOI](https://doi.org/10.1038/s41586-021-03477-4) | U1: constant rate in neurons (statement only) |
| 36051457 | PMC9432807 full text, keyword extraction. [DOI](https://doi.org/10.1038/s43587-022-00261-5) | U1: cardiomyocytes 124 per cell |
| 29476074 | PMC5824957 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41467-018-03244-6) | U1: muscle satellite cells 13.1 |
| 31849330 | PMC6918713 full text, keyword extraction. [DOI](https://doi.org/10.1186/s13059-019-1892-z) | U1: kidney, fat |
| 31996850 | PMC7021511 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41586-020-1961-1) | U1: bronchus 22 |
| 35410377 | PMC9844147 full text, keyword extraction. [DOI](https://doi.org/10.1038/s41588-022-01035-w) | U1: bronchus never-smokers 28 |
| 33657416 | PMC8260206 full text, keyword extraction. [DOI](https://doi.org/10.1016/j.stem.2021.02.005) | U1: prostate 16.4, linear |
| 30337457 | PMC6298579 full text, keyword extraction. [DOI](https://doi.org/10.1126/science.aau3879) | U1: oesophagus, no slope |
| 32350471 | abstract only. [DOI](https://doi.org/10.1038/s41586-020-2214-z) | U1: endometrium about 29 |
| 33004514 | abstract only. [DOI](https://doi.org/10.1126/science.aba8347) | U1: no rate |
| 34433962 | abstract only. [DOI](https://doi.org/10.1038/s41586-021-03822-7) | U1: no rate |

The task brief listed "Franco 2018" under bronchus and "Grossmann 2021" under kidney/liver. As retrieved, Franco 2018 (29476074) is skeletal muscle satellite cells and Grossmann 2021 (33657416) is prostate.
