Written 2026-11-29 by a language model; not human-checked.

# U3 data retrieval: share of normal epithelium carrying driver mutations, by donor age

Companion of `results/unitval_r3_u3.json`. Retrieval only: no model, no interpretation. Every number below was read in this run from a table or from text; nothing was read from a figure. `results/unitval_round3_plan.md` and `sim/unitval_round3.py` were not read.

## 1. What was obtained, in one table

| Tissue | Source | Age bands with a number | Kind of number |
|---|---|---|---|
| Endometrium | Yamaguchi 2022 (35177608) | 4 decade bands (20-29, 30-39, 40-49, 50-59), 32 donors | Driver mutations per gland (upper bound of the share of glands with a driver), computed from the per-donor source-data table |
| Endometrium | Moore 2020 (32350471) | 6 decade bands (10-19, 20-29, 30-39, 40-49, 60-69, 80-89), 17 donors | Share of glands with at least one driver, computed from the authors' per-gland table (public repository) plus two donors from the preprint text |
| Oral epithelium | Lawson 2025 (41062696) | 1 band (65-85) | Range and per-gene approximate values, from text |
| Oesophagus | Martincorena 2018 (30337457) | 2 coarse groups (under 40; middle-aged or elderly) | Ranges, NOTCH1 only, from text |
| Oesophagus | Yokoyama 2019 (30602793) | none | Abstract only, no number |
| Colon | Lee-Six 2019 (31645730) | 1 value (50-60 years) | About 1 % of crypts, from text |
| Skin (eyelid) | Martincorena 2015 (25999502) | 1 group (55-73) | Range, from abstract |

Only the two endometrium sources reach four age bands. The largest cohort (oral epithelium, 1,042 donors) has its age pattern only in a figure.

## 2. Oral epithelium: Lawson et al., Nature 2025 (PMID 41062696, PMC12611758)

Read: full text (Europe PMC XML), Supplementary Information PDF (Supplementary Notes 1-8), Supplementary Tables 1 to 9 (headers and first rows), Supplementary Code (HTML).

Numbers and where they sit:

- Results, section on the driver landscape: "10–20% of all buccal cells carrying driver mutations in older individuals (Extended Data Fig. 5)". Extended Data Fig. 5d legend: "restricted to 65-85 year old donors, n = 583". Recorded as band 65-85, n = 583, range 0.10 to 0.20, no point value.
- Same section: "in donors aged 65–85 years, the average fraction of cells carrying a driver mutation is approximately 10% for NOTCH1, 3% for TP53, 1% for NOTCH2, CHEK2 and ATM, and less than 1% for other driver genes". Recorded as per-gene approximate shares.
- Definition (Methods and Extended Data Fig. 5d legend): fraction of cells with a mutation in a gene = 2 × sum of duplex variant allele fractions of non-synonymous mutations in the gene; called "an upper bound estimate"; Supplementary Code notes values are bounded between the sum and twice the sum.
- Cohort: 1,042 oral epithelium samples (one per donor), targeted NanoSeq, 239 genes.

Not obtained:

- The share by age. The text only says the fraction "increases roughly linearly with age" (Fig. 4a). The Supplementary Code computes it by decade (breaks 20, 30, ... 90) for NOTCH1, TP53, CHEK2, FAT1, PPM1D and only plots it; no numeric output is printed in the HTML.
- A per-donor derivation. Supplementary Table 8 (mutations in oral epithelium, 47 MB spreadsheet) has columns chr, pos, ref, mut, type, tri, times_called, duplex_vaf, bam_vaf, ... with no sample identifier and no age. The Data availability statement says "Patient metadata are managed by TwinsUK". So decade bands cannot be rebuilt from the public files.
- No regression slope of mutant cell fraction on age is printed in the text.

## 3. Endometrium: Yamaguchi et al., Nat Commun 2022 (PMID 35177608, PMC8854701)

Read: full text (Europe PMC XML), Supplementary Information PDF (Supplementary Table 1 and legend of Supplementary Fig. 3), Source Data zip (files 01 to 15 opened).

Where the numbers sit:

- Source Data file `source_data_11(Supplementary_Fig3b).xlsx`: columns subject, age, cum_num_menstrual_cycles, driver_mutation_burden; 32 rows (S1 to S32). Ages match Supplementary Table 1 (21 to 53 years).
- Source Data file `source_data_15(Supplementary_Fig5).xlsx`: num_glands per subject (sum 891, as in the text).
- Definition (Methods, "Calculation of the burden of driver mutations", and legend of Supplementary Fig. 3): "the number of non-silent mutations in these nine genes per gland in each subject"; genes ARID1A, CTNNB1, FBXW7, KRAS, PIK3CA, PIK3R1, PPP2R1A, PTEN, TP53; high MAF (>= 0.25) only. Check done: the sum of the nine per-gene burdens in `source_data_10` equals `driver_mutation_burden` for every subject (difference below 1e-14).

Warning on the meaning: this is a count of driver mutations per gland, not a share of glands. It is an upper bound on the share of glands with at least one clonal driver; two subjects have values above 1 (S26 1.036, S27 1.111). The source does not give the number of glands with at least one driver per subject.

Derivation (decade bands, unweighted mean of the per-subject values; gland-weighted mean alongside):

| Band | Subjects | Ages present | Glands | Mean per subject | Gland-weighted | Min, max per subject |
|---|---|---|---|---|---|---|
| 20-29 | 10 | 21-29 | 262 | 0.2814 | 0.2977 | 0.0417, 0.5667 |
| 30-39 | 8 | 30-38 | 239 | 0.3896 | 0.3808 | 0.1429, 0.7000 |
| 40-49 | 12 | 41-49 | 285 | 0.6625 | 0.6772 | 0.1500, 1.1111 |
| 50-59 | 2 | 51-53 | 105 | 0.7580 | 0.7714 | 0.7368, 0.7791 |

Other text values: 61.8 % (551/891) of glands carried at least one high-MAF SNV in any of the 112 genes (all ages pooled, not drivers only); correlation of driver burden with age r = 0.63 (P = 9.9e-5), with cumulative number of menstrual cycles r = 0.69.

Limits: the 32 subjects are gynaecological patients "with no endometrial gynecological disease" (cervical neoplasia, endometriosis, myoma, dermoid cyst; two with cancers outside the endometrium), not healthy volunteers. No donor above 53. Four further subjects (33 to 36, spatial sampling) are not in this table.

## 4. Endometrium: Moore et al., Nature 2020 (PMID 32350471)

The journal article is not in PMC (abstract only, no number by age). Two other routes were served directly:

- bioRxiv preprint 10.1101/505685 v1 (2018-12-24), JATS XML. Not the peer-reviewed version.
- The authors' public repository cited in the preprint, github.com/LuizaMoore/Endometrium (last commit 2020-12-28): `endom_burden_summary_file_for_model.final.csv`, 156 rows (one per gland), columns PatientID, SampleID, Age, BMI, Parity, Driver_status, sensitivity, Subs, Sample_Median_Vaf, Total_drivers, Seq_X. The accompanying script says it holds "sample level data for 15/18 donors with data on BMI and parity". SHA-256 of the file as downloaded: e0f50c98def1566aecc0ac0be6f9075777d0e3eaaa90af5320b23ee800cb9160.

Per donor, from the table (share = glands with Driver_status 1 / glands):

| Donor | Age | Glands | With driver | Share |
|---|---|---|---|---|
| PD40535 | 24 | 7 | 1 | 0.1429 |
| PD37605 | 29 | 9 | 2 | 0.2222 |
| PD37601 | 31 | 10 | 4 | 0.4000 |
| PD37607 | 34 | 19 | 19 | 1.0000 |
| PD39444 | 35 | 10 | 6 | 0.6000 |
| PD39953 | 37 | 8 | 5 | 0.6250 |
| PD37613 | 39 | 11 | 6 | 0.5455 |
| PD37594 | 42 | 17 | 5 | 0.2941 |
| PD39952 | 44 | 11 | 11 | 1.0000 |
| PD39954 | 44 | 10 | 4 | 0.4000 |
| PD37595 | 46 | 9 | 3 | 0.3333 |
| PD36804 | 47 | 13 | 4 | 0.3077 |
| PD36805 | 49 | 7 | 6 | 0.8571 |
| PD40107 | 69 | 10 | 8 | 0.8000 |
| PD40659 | 81 | 5 | 5 | 1.0000 |

Two donors added from the preprint text (not in the table):

- 19-year-old (PD37506): "all 10 glands ... no driver mutations identified" → 0/10.
- 60-year-old: "in four women, aged 34 (19 glands), 44 (11 glands), 60 (14 glands) and 81 (5 glands), all glands analysed carried driver mutations" → 14/14. The other three of these four agree with the table.

Cross-check: preprint text "youngest carrier was a 24 year old (PD40535) with a KRAS G12D mutation in 1/7 glands" agrees with the table.

Decade bands (unweighted mean of per-donor shares; pooled glands alongside):

| Band | Donors | Ages | Mean of donor shares | Pooled glands |
|---|---|---|---|---|
| 10-19 | 1 | 19 | 0.0000 (text) | 0/10 |
| 20-29 | 2 | 24, 29 | 0.1825 | 3/16 = 0.1875 |
| 30-39 | 5 | 31, 34, 35, 37, 39 | 0.6341 | 40/58 = 0.6897 |
| 40-49 | 6 | 42, 44, 44, 46, 47, 49 | 0.5320 | 33/67 = 0.4925 |
| 60-69 | 2 | 60 (text), 69 | 0.9000 | 22/24 = 0.9167 |
| 80-89 | 1 | 81 | 1.0000 | 5/5 |

Other preprint text values: 215 glands from 18 women aged 19 to 81; driver analysis on 182 glands; 58 % (105/182) carried at least one driver, 19 % (35/182) at least two; 163 driver mutations in 17/18 women; mixed-model coefficient of driver count on age 0.0336 (SE 0.0131), on parity -0.330 (SE 0.117).

Limits: 5 to 19 glands per donor; the table has 156 of the 182 glands; the 18th donor (PD38812, few samples) is missing; no donor aged 50-59 or 70-79; the script header says drivers are "substitutions only" in one plot title, so `Driver_status` may differ slightly from the text definition; it was not checked whether the published article used a larger cohort than the preprint. Six donors were biopsied for infertility assessment.

## 5. Oesophagus: Martincorena et al., Science 2018 (PMID 30337457, PMC6298579)

Read: author-manuscript text (NCBI efetch XML). No table in the text. Sentences used:

- "On average across the nine donors, 25 to 42% of the cells in normal esophagus harbored NOTCH1 mutations."
- "Approximately 30 to 80% of normal esophagus was NOTCH1-mutant in five of the six middle-aged or elderly individuals compared to 1 to 6% in the three individuals under 40 years of age."
- Abstract: "In middle-aged and elderly donors ... NOTCH1 and TP53 mutations affecting 12 to 80% and 2 to 37% of cells, respectively."
- "Across the nine donors, 5 to 10% of the epithelium carried a TP53 mutation ... the oldest donor having TP53 mutations in 20 to 35% of cells"; elsewhere "20 to 37%"; oldest donor "aged 72-75 years".
- Nine donors, "age range 20 to 75 years"; 844 samples.

Recorded: two groups for NOTCH1 only, as ranges (20-39: 0.01 to 0.06, n = 3; 40-75: 0.30 to 0.80, covering five of six donors). The lower bound 40 of the second group is inferred from "under 40" for the first. No share for all drivers together by age.

Not obtained: the per-donor values (Fig. 2G, supplementary tables). The supplementary files of the author manuscript returned HTTP 403 from Europe PMC, and Europe PMC's bundle service answered "not open access"; no further attempt was made.

## 6. Oesophagus: Yokoyama et al., Nature 2019 (PMID 30602793)

Not in PMC, no preprint found. Abstract only: 682 micro-samples; driver-mutated clones "ultimately replace almost the entire oesophageal epithelium in the extremely elderly". No number by age. Nothing recorded.

## 7. Colon: Lee-Six et al., Nature 2019 (PMID 31645730)

Not in PMC. PubMed abstract: "Probable driver mutations were present in around 1% of normal colorectal crypts in middle-aged individuals". bioRxiv preprint 10.1101/416800 v1 (JATS XML): "∼1% of normal colorectal crypts (∼150,000 crypts) in a 50–60 year old carries a driver mutation"; 2,035 crypts from 42 individuals aged 11 to 78; "No crypt carried more than one putative driver mutation". One value, no banding. Supplementary tables not obtained.

## 8. Skin: Martincorena et al., Science 2015 (PMID 25999502, PMC4471149)

Read: author-manuscript text (NCBI efetch XML). Abstract: "Positively selected 'driver' mutations were found in 18-32% of normal skin cells at a density of ~140/cm2"; 234 biopsies from four individuals who "ranged from 55 to 73 years of age". One group, a range. No age gradient possible.

## 9. Not searched

No further sources beyond the list were looked for (bladder, bronchus, stomach, liver were ranked as not assessable by age in the design screen).

## 10. Retrieval log

| PMID | What was read | What it supports |
|---|---|---|
| 41062696 | Europe PMC full-text XML of PMC12611758; Europe PMC supplementary bundle: Supplementary Information PDF, Supplementary Tables 1-9 (structure), Supplementary Code HTML | Band 65-85 (range 10-20 %, per-gene values, n = 583); absence of by-age numbers and of donor ages in public tables |
| 35177608 | Europe PMC full-text XML of PMC8854701; supplementary bundle: Supplementary Information PDF (Supplementary Table 1, Supplementary Fig. 3 legend), Source Data files 01-15 | Four decade bands of driver mutations per gland, 32 subjects; definition of the burden; gland counts |
| 32350471 | PubMed abstract; bioRxiv preprint 10.1101/505685 v1 JATS XML; repository github.com/LuizaMoore/Endometrium (file list, per-gland CSV, model script) | Six decade bands of share of glands with a driver, 17 donors; pooled 58 % (105/182) |
| 30337457 | NCBI efetch XML of PMC6298579 (author manuscript); supplementary files refused (403) | Two NOTCH1 ranges by coarse age group; TP53 ranges |
| 30602793 | PubMed abstract | Nothing numeric |
| 31645730 | PubMed abstract; bioRxiv preprint 10.1101/416800 v1 JATS XML | About 1 % of crypts at 50-60 years |
| 25999502 | NCBI efetch XML of PMC4471149 (author manuscript) | 18-32 % of cells, four donors aged 55-73 |

Sources: PubMed and PubMed Central for the abstracts and full texts; DOIs: [10.1038/s41586-025-09584-w](https://doi.org/10.1038/s41586-025-09584-w), [10.1038/s41467-022-28568-2](https://doi.org/10.1038/s41467-022-28568-2), [10.1038/s41586-020-2214-z](https://doi.org/10.1038/s41586-020-2214-z), [10.1126/science.aau3879](https://doi.org/10.1126/science.aau3879), [10.1038/s41586-018-0811-x](https://doi.org/10.1038/s41586-018-0811-x), [10.1038/s41586-019-1672-7](https://doi.org/10.1038/s41586-019-1672-7), [10.1126/science.aaa6806](https://doi.org/10.1126/science.aaa6806); preprints [10.1101/505685](https://doi.org/10.1101/505685), [10.1101/416800](https://doi.org/10.1101/416800).

Downloads and the scripts that computed the bands are in the session scratch space (directories `u3dl`, `u3supp_lawson`, `u3supp_yama`, `u3gh`, `u3biorxiv`, `u3scripts`); they are not kept in the repository.
