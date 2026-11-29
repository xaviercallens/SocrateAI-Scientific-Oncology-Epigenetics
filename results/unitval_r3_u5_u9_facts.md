Written 2026-11-29 by a language model; not human-checked.

# Round 3 retrieval, units U5 (naive T cells by age) and U9 (CRP and IL-6 by age): where each number sits

Data retrieval only. No model was fitted and nothing is interpreted here. Every number below was read in this run from a table or from the text of the source named; none comes from a figure. Outputs: `results/unitval_r3_u5.json`, `results/unitval_r3_u9.json`. Both JSON files carry two additions to the requested layout: a top-level `written` field and a per-entry `note` field.

Reading methods: Europe PMC full-text XML and supplementary archives (downloaded to a scratch directory, parsed with `python3 -I`), and the PubMed full-text tool. Sources retrieved through PubMed are cited with their DOI in the retrieval log.

## Part A (U5): naive CD8 and naive CD4 T cells by age band

### Jia 2023 (PMID 37589027, PMC10425318) — percentages, 11 bands
- Table 1 "Reference values for different immune subsets across age groups", columns 20–24, 25–29, ..., 65–69, "70".
- Row "CD3+ CD8+ CCR7+ CD45RA+ (% CD8+)": 29.76, 30.18, 28.00, 26.44, 23.84, 21.3, 19.57, 17.87, 15.92, 14.07, 11.96.
- Row "CD3+ CD4+ CD45RA+ CCR7+ (% CD4+)": 37.75, 36.16, 34.76, 33.52, 32.16, 31.23, 31.28, 31.41, 31.72, 31.2, 29.54.
- Cells are printed as "x ± y". The table does not name the statistic; it is recorded as mean (± SD) because the methods describe outlier removal at "mean ± 3 × SD". This is a reading, not a statement of the article.
- n per band is not in any table (it is in Figure 1 only): recorded as null. Cohort size 43,096 after outlier removal (65,532 declared healthy before it); the results text introduces Table 1 with the figure 65,532, so which of the two the table uses is not certain.
- No banded absolute counts of naive cells: the absolute-count substudy (153 people, five bands of 30–31) is reported in Figure 5 only and covers T, CD4, CD8 and NK, not naive subsets.
- Sex-specific values are in figures only. Cytomegalovirus status is not reported.

### Kulesh 2025 (PMID 39931065, PMC11808020) — nothing recorded
- The article XML holds no table. Pooled naive counts per age bin are shown only in figures (main figures and Supplementary Figure 8).
- Supplementary DataSheet1.pdf was read: Supplementary Table 3 gives only the bin limits for naive CD4 and CD8 (0, 0.25, 0.5, 2.5, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90 years); no values per bin are tabulated. The Excel database described in the methods is not in the supplementary archive.
- The only naive counts in the text are the childhood peaks (not adult bands, not recorded in the JSON): CD4 naive 2410 cells/µL (CD62L phenotype) against 1589 (CCR7 phenotype); CD8 naive 815 against 467.

### Wertheimer 2014 (PMID 24501199, PMC3989163) — no banded values; text values only
- No table of naive counts by age band. Table 1 gives cohort sizes by age bin and virus status: under 40 y 54 virus-positive / 59 virus-negative; "41–49" 14 in total (split not legible in the text rendering); 50–64 y 92 / 53; 65+ 86 / 33; totals 239 / 152 (391).
- Text (results), regression estimates, not band statistics: naive CD8 in virus-negative subjects 199.8 cells/µL at 21 y and 24.3 at 80 y; in virus-positive subjects 238.1 at 21 y and 21.1 at 80 y; slopes not different (p = 0.14). Naive CD4: no significant age trend in virus-negative subjects (p = 0.1196 for the percentage analysis).
- Regression parameters are in a supplemental table (ST1) that was not obtained.
- Not entered in the JSON (two regression points are not bands).

### Oras 2020 (PMID 32654132, PMC7670136) — counts and percentages, 3 bands
- Supplementary file CEI-202-363-s005.pdf. Columns: number of samples, minimum, 25th percentile, median, 75th percentile, maximum, mean, SD, SE.
- Table headed "Supplementary Table 7" (absolute counts), row "CD8+ T-Naïve (cell/µL)": 20–39 y n 173 median 173.00 (mean 197.20); 40–59 y n 128 median 106.00 (126.90); 60–81 y n 28 median 51.00 (68.68). Row "CD4+ T-Naïve (cell/µL)": medians 361.00, 308.00, 255.50 (means 408.00, 350.10, 327.90).
- Table headed "Supplementary Table 6" (percentages), row "CD8+ T-Naïve (%)": n 174 / 129 / 27, medians 46.50, 29.00, 19.00. Row "CD4+ T-Naïve (%)": medians 49.00, 39.00, 43.00.
- The main text refers to these as Tables S5 and S6; the headings inside the file say 6 and 7. The headings in the file are used here.
- Read from a PDF converted to text with a column layout; the row of the first band of "CD8+ T-Naïve (cell/µL)" has n = 173 and median = 173.00, which is a coincidence checked against the column order of neighbouring rows.

### Botafogo 2020 (PMID 32174910, PMC7056740) — naive CD4 counts, 4 adult bands
- Supplementary Data_Sheet_1.docx, Supplementary Table 9, block "CD4+ naïve T cells", row "Cells/µL", median (range): 18–39 y (n 12) 380 (149–690); 40–59 y (n 17) 343 (147–1432); 60–79 y (n 22) 347 (46–923); >80 y (n 14) 271 (27–589).
- Same row, not entered in the JSON: cord blood (n 15) 1873; <2 y (n 2) 1973; 2–4 y (n 6) 543; 5–9 y (n 12) 977; 10–17 y (n 13) 566.
- No naive CD8 (CD4 tube).

### Qin 2016 (PMID 26886066, PMC4931839) — naive CD4 counts, 3 bands
- Table 1, row "CD4+CD45RA+CD62L+ (cells/ul), Mean ± SD": young 19–44 y (N 781) 247 ± 125; middle-aged 45–64 y (N 246) 221 ± 132; elder 65–80 y (N 41) 206 ± 160; all 240 ± 129.
- Same table, not in the JSON: "CD4+CD45RA+CD62L+/CD4+ (%)" 35.24, 30.55, 27.82; "CD4+CD45RA+ (cells/ul)" 271, 249, 226.
- Table 2 gives counts of people by decade (7, 312, 462, 186, 60, 28, 13 from under 25 to 75 and above) but subset values by decade are in figures only.
- No naive CD8 marker in the panel.

### Li 2019 (PMID 31528179, PMC6739976) — counts by sex, 3 bands
- Additional file 2, Table S2 (medians, cells/µL), columns "Naïve CD4" and "Naïve CD8".
- Men: <20 y (n 11) 273 and 234; 20–60 y (n 22) 181 and 116; >60 y (n 15) 137 and 13.
- Women: <20 y (n 8) 278 and 177; 20–60 y (n 19) 188 and 72; >60 y (n 17) 77 and 16.
- Derivation of band limits: Table 1 of the article gives decade counts 9, 10, 11, 9, 10, 11, 11, 10, 11 (3–9 to 80–88 y); 19, 41 and 32 people in the three groups of Table S2 match 3–19, 20–59 and 60–88 y. The JSON uses these limits.

### Read and found without usable naive values by age
- Yan 2010 (PMID 20233447): regression results only.
- Roszczyk 2024 (PMID 38812608): Table 2 by sex, not by age.
- Yao 2026 (PMID 42723343): four age bands by sex for T, B, NK, CD4, CD8; no naive subsets.
- Gan 2026 (PMID 42483183): model-performance tables only.
- Stervbo 2015 (PMID 26324156): no full text released by PMC; abstract says two age groups only.
- Lin 2016 (PMID 27547234): the XML holds no table.

### Not obtained (U5)
- Xia 2022 (35020890), Valiathan 2014 and 2016 (24661720, 26808160), Bisset 2004 (14962239), Sahmoudi 2020 (32065027), Melzer 2015 (25704947), Kverneland 2016 (27144459), Hong 2004 (15491679): not open in Europe PMC; not attempted further.
- No source read gives naive CD8 or CD4 by age band separately for cytomegalovirus-negative people.

## Part B (U9): CRP and IL-6 by age band

### Puzianowska-Kuznicka 2016, PolSenior (PMID 27274758, PMC4891873) — medians, 6 bands, 65+
- Table 1, median [quartiles], columns "All" / "Successfully aging" / "Others", n and concentration.
- IL-6 (pg/mL), all: 65–69 n 588 1.8; 70–74 n 681 1.9; 75–79 n 596 2.1; 80–84 n 557 2.5; 85–89 n 598 2.8; 90+ n 476 3.5.
- IL-6, successfully ageing: n 296, 308, 231, 163, 173, 87; 1.8, 1.7, 1.9, 2.4, 2.7, 3.3.
- CRP (mg/L, high-sensitivity immunoturbidimetric), all: n 614, 706, 627, 572, 621, 492; 2.2, 2.1, 2.2, 2.4, 2.5, 2.7.
- CRP, successfully ageing: n 311, 321, 245, 169, 177, 89; 2.0, 1.9, 1.9, 2.4, 2.8, 2.6.
- Exclusions (footnotes): all = leukocytosis above 10,000/µL or glucocorticoids excluded; successfully ageing = in addition no past or current cancer, type 2 diabetes, cardiovascular disease, myocardial infarction or stroke, MMSE ≥ 24 and ADL 5–6. The "Others" column was read and not recorded.

### Yang 2026 (PMID 42210961, PMC13212108) — IL-6 medians, 5 bands
- Table 2 "Age-related variations", row "IL-6 (pg/mL)", median (interquartile range): 20–29 y (n 126) 1.24 (1.00–1.85); 30–39 (n 147) 1.20 (1.07–1.37); 40–49 (n 140) 1.20 (1.06–1.47); 50–59 (n 133) 1.24 (1.00–1.70); ≥ 60 (n 182) 1.30 (1.03–1.80); p = 0.103.
- Selection: values of blood count, CRP, liver, kidney, glucose and lipids inside reference ranges were inclusion criteria; long exclusion list (see JSON). The lower limit of quantification of the assay is stated as 1.00 pg/mL, which is where the lower quartiles sit.
- No CRP values by age in this article.

### Wyczalkowska-Tomasik 2016 (PMID 26283530, PMC4863028) — means, 6 bands
- Table 2, mean ± SD with n, bands printed 20–30, 30–40, 40–50, 50–60, 60–70, 70–90 years.
- CRP (mg/L): 1.24 ± 1.18, 1.40 ± 0.86, 1.65 ± 1.45, 2.17 ± 1.91, 3.17 ± 3.47, 2.65 ± 1.92; n = 30 in each band.
- IL-6 (pg/mL): 0.11 ± 0.59 (n 30), 0.48 ± 1.49 (30), 0.26 ± 0.98 (30), 0.82 ± 1.66 (29), 2.63 ± 5.73 (27), 2.18 ± 2.83 (30).
- Means, not medians or geometric means: the task asked for the latter; recorded with the statistic named, no conversion attempted.
- Population: 180 healthy people, no chronic disease in the history, no medication.

### Schoormans 2026 (PMID 42374603, PMC13314718) — means by sex, 6 bands
- Table 2, mean (SD); men n 5, 12, 11, 24, 35, 40 and women n 8, 12, 15, 32, 35, 36 for 18–29, 30–39, 40–49, 50–59, 60–69, 70–88 years.
- CRP, men: 0.17, 1.91, 3.71, 2.35, 2.45, 3.98; women: 2.65, 4.41, 7.16, 3.97, 4.30, 4.17. The row label prints "mg/ml" and the footnote expands "mg/ml" as "microgram per milliliter"; the unit is recorded as printed and not resolved.
- IL-6 (pg/ml), men: 0.26, 0.50, 0.65, 0.82, 0.96, 2.64; women: 0.34, 5.26, 0.48, 1.16, 9.02, 1.19.
- General population, only people ever diagnosed with cancer excluded. The supplementary spreadsheet was read: assay details only, no medians.

### Wang 2016 (PMID 27589783, PMC5036705) — hs-CRP medians by sex, 3 bands, ages 35–64
- Table 2, block "Age, year", median (25th, 75th): men <45 n 1201 0.80; 46–54 n 1488 0.90; ≥55 n 1288 1.00. Women: n 1445 0.50; n 1642 0.80; n 1325 1.10. Total (not in the JSON): n 2646 0.60; n 3130 0.80; n 2613 1.00.
- The unit is not printed in the part of Table 2 that was read; mg/L is assumed from the rest of the article.
- Band limits in the JSON: 35–44, 46–54, 55–64, from the printed labels and the stated recruitment range 35–64.

### Assunção 2012, Bambuí (PMID 23011406, PMC3854233) — log hs-CRP by sex, 3 bands, 60+
- Table 2, mean ± SD of log-transformed hs-CRP: men 60–69 (N 306) 0.7 ± 0.9; 70–79 (N 145) 0.7 ± 1.0; 80+ (N 50) 0.8 ± 1.0. Women 60–69 (N 465) 1.0 ± 0.9; 70–79 (N 237) 0.9 ± 0.9; 80+ (N 83) 0.8 ± 0.9.
- The base of the logarithm is not stated; values are recorded as printed and not back-transformed. People with CRP ≥ 10 mg/L were excluded.

### Read and found without usable values by age
- Milan-Mattos 2019 (PMID 31411315): five decades, 22 people each, but IL-6 and hs-CRP by age are in figures only; people with hs-CRP above 3.0 mg/L were excluded.
- Zhao 2010 (PMID 20683147): the XML holds no table.

### Not obtained (U9)
- Ferrucci 2005 (15572589): PMC releases no full-text XML (PubMed tool and Europe PMC both return none); the PMC web page and the publisher page answered with an anti-bot check and the Europe PMC PDF render with a refusal. Not pursued. Abstract only: 595 men and 748 women, 20–102 years; no numbers by age group in the abstract.
- Stowe 2010 (20018825) and Kim 2012 (21487705): same situation (no XML released; PDF render refused).
- Woloshin 2005 (15829550), Wener 2000 (11036829), Rifai 2003 (12651826), Wong 2001 (11828186), Hutchinson 2000 (10894836): not in PMC or Europe PMC; not attempted elsewhere.
- No NHANES-based CRP table by age was obtained. NHANES files on disk were not read, as instructed.
- No source read gives an adult-wide (20 to 80+) median or geometric mean of high-sensitivity CRP by age band in healthy people: the only adult-wide CRP series are means (Wyczalkowska-Tomasik, Schoormans).

## Retrieval log

| pmid | what was read | what it supports |
|---|---|---|
| 37589027 | Europe PMC XML: Table 1, methods, results; supplementary PDF (figure captions, Table S1 by region) | Naive CD8 and CD4 percentages, 11 bands; exclusions; no n per band; no banded naive counts. doi:10.1007/s43657-023-00106-0 |
| 39931065 | Europe PMC XML (no tables), text searched; supplementary DataSheet1.pdf | Bin limits only; pooled values are in figures; database not supplied. doi:10.3389/fimmu.2025.1475871 |
| 24501199 | PubMed full-text tool: text, Table 1, Table 2 | Cohort sizes by age bin and virus status; regression estimates at 21 and 80 y; no banded naive values. doi:10.4049/jimmunol.1301721 |
| 32654132 | Europe PMC XML (methods); supplementary s005.pdf | Naive CD8 and CD4 counts and percentages, 3 bands |
| 32174910 | Europe PMC XML (methods); supplementary Data_Sheet_1.docx Table 9 | Naive CD4 counts, 4 adult bands and child bands |
| 26886066 | Europe PMC XML: Tables 1 and 2, methods | Naive CD4 counts, 3 bands; exclusions |
| 31528179 | Europe PMC XML: Table 1, methods, figure caption; Additional file 2 Table S2 | Naive CD4 and CD8 counts by sex, 3 groups; band limits from decade counts |
| 20233447 | Europe PMC XML: table list | Regression only; nothing recorded |
| 38812608 | Europe PMC XML: Table 2 (head) | By sex only; nothing recorded |
| 42723343 | Europe PMC XML: Tables 2 and 3 | No naive subsets; nothing recorded |
| 42483183 | Europe PMC XML: table list | Nothing recorded |
| 27547234 | Europe PMC XML: table list (none) | Nothing recorded |
| 26324156 | PubMed full-text tool: abstract only (no full text released) | Two age groups; nothing recorded. doi:10.1007/s11357-015-9829-2 |
| 27274758 | Europe PMC XML: Table 1 with footnotes, methods, results | IL-6 and hs-CRP medians, 6 bands, all and successfully ageing |
| 42210961 | PubMed full-text tool: Table 2, methods (criteria, assay limits) | IL-6 medians, 5 bands |
| 26283530 | PubMed full-text tool: Table 2, methods | CRP and IL-6 means, 6 bands |
| 42374603 | Europe PMC XML: Table 2, methods; supplementary spreadsheet | CRP and IL-6 means by sex, 6 bands |
| 27589783 | PubMed full-text tool: Table 2, methods | hs-CRP medians by sex, 3 bands |
| 23011406 | PubMed full-text tool: whole short article, Tables 1 and 2 | Mean log hs-CRP by sex, 3 bands. doi:10.1590/S0100-879X2012007500154 |
| 31411315 | Europe PMC XML: Table 1, methods | Values by age in figures only; nothing recorded |
| 20683147 | Europe PMC XML: table list (none) | Nothing recorded |
| 15572589 | PubMed full-text tool: abstract only; three open routes refused or behind an anti-bot check | Nothing recorded. doi:10.1182/blood-2004-07-2599 |
| 20018825, 21487705 | PubMed full-text tool: no full text released; PDF render refused | Nothing recorded |
| 15829550, 11036829, 12651826, 11828186, 10894836, 25011077 | Europe PMC index entry only | Access status only |

## Summary

1. U5: seven cohort entries from five articles. Only Jia 2023 gives at least four adult bands for both naive CD8 and naive CD4, and it gives percentages, not counts, without n per band and with the statistic unnamed in the table.
2. Absolute naive counts by band exist only in coarse or small series: Oras 2020 (3 bands, medians, n 28 in the oldest), Botafogo 2020 (naive CD4 only, 4 adult bands, n 12 to 22), Qin 2016 (naive CD4 only, 3 bands, means), Li 2019 (3 groups by sex, n 8 to 22).
3. Kulesh 2025 and Wertheimer 2014 gave no banded values: pooled values are in figures, and Wertheimer reports regression estimates at 21 and 80 years in the text.
4. No source read separates naive counts by age band in cytomegalovirus-negative people.
5. U9: fifteen source entries from six articles. Medians with at least four bands: PolSenior IL-6 and hs-CRP (65 and over only) and Yang 2026 IL-6 (20 to 79, selected on normal CRP, values at the assay's quantification limit).
6. Adult-wide CRP by age was obtained only as means (Wyczalkowska-Tomasik 2016, 30 per band; Schoormans 2026, general population, unit unresolved); Wang 2016 and Assunção 2012 have three bands each.
7. Not obtained: Ferrucci 2005, Stowe 2010, Woloshin 2005, Wener 2000 and every NHANES-based CRP table (no open full text, or an anti-bot check that was not pursued).
8. The JSON files add `written` and `note` fields to the requested layout; several entries have fewer than four bands or a statistic other than median or geometric mean, each flagged in its `note`.
