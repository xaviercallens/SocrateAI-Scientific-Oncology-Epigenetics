# S3i age-stratified results of randomised aspirin trials (cancer incidence, mainly colorectal): facts only

Written 2026-11-28 by a language model; not human-checked.

Facts only. No interpretation, no model run. Source: PubMed MCP tools (search, metadata, PMC full text). No number below was read through a summariser model, so no (S) marks are needed; every number was copied from the tool output (PubMed abstract or PMC full text). Numbers still need a check against the journal tables before use as model inputs.

Access levels used: FULL = PMC full text opened; ABSTRACT = PubMed abstract only; NOT OPENED = nothing beyond the record.

## Summary table

| Trial / paper | Access | Age strata with results actually seen | Control-arm events >= ~100 in an age stratum? |
|---|---|---|---|
| WHS, Cook 2013 (PMID 23856681, PMC3713531) | FULL (main text and Tables 1-3; Appendix NOT opened) | Strata sizes only (45-54, 55-64, 65+). No age-stratified effect in the main text | Unknown: age-stratified events are in Appendix Table 2, not opened |
| WHS subset, Heart 2015 (PMID 25475110, PMC4536552) | FULL (main text; appendices NOT opened) | <65 vs >=65, colorectal absolute risk reduction only, no event counts | Not stated |
| ASPREE, McNeil/Chan JNCI 2020 (PMID 32778876, PMC7936068) | FULL (Figure 3 forest plot not readable as text) | Age strata exist only in Figure 3 (not read). Text: "no evidence of effect modification" and a non-significant trend with age for cancer mortality | Whole cohort yes (colorectal placebo 137); by age stratum unknown |
| ASPREE + ASPREE-XT, JAMA Oncol 2026 (PMID 41609798, PMC12856742) | ABSTRACT only (PMC returned empty full text) | None in abstract | Not stated |
| Rothwell 2012 Lancet (PMID 22440946) | ABSTRACT only (no PMC) | Abstract says stratified by age, sex, smoking; no age-stratum numbers in abstract | Not stated |
| Rothwell 2010 Lancet (PMID 20970847) | ABSTRACT only (no PMC); abstract text seen in the first search output was truncated before any age statement | None seen | Not stated |
| Rothwell 2011 Lancet (PMID 21144578) | ABSTRACT only | None seen | Not stated |
| JPAD, Okada 2018 Diabetes Care (PMID 29909377) | ABSTRACT only (no PMCID) | <65 vs >=65, total cancer | Not stated; total 318 cancers both arms, so unlikely in each stratum control arm (inference from the total, not a reported count) |
| ASCEND, Bowman 2018 NEJM (PMID 30146931) | ABSTRACT only (no PMCID) | None | Whole cohort only |
| Physicians' Health Study | NOT OPENED; PubMed search returned only an unrelated candidate list, no PHS paper was identified or opened | - | - |
| ARRIVE | NOT FOUND: PubMed search "ARRIVE aspirin cancer incidence randomised" returned no ARRIVE paper | - | - |
| CAPP2 / ASCOLT / ADD-ASPIRIN | NOT OPENED (CAPP2 search only gave PMIDs 32534647, 35878732, 22036019, 23140761, 23880960, none opened); judged not age-stratified for this question | - | - |

## WHS (Women's Health Study), Cook 2013 Ann Intern Med. FULL text (main text, tables)

- Design: 100 mg aspirin every other day vs placebo; women aged 45+, 39,876 randomised (aspirin 19,934; placebo 19,942). Randomisation in blocks within 5-year age groups. Trial period median 10.3 years (survivors); post-trial median 17.5 years (range 10.4-18.8) among 33,682 who opted in; endpoints to 14 March 2012.
- Age at randomisation (Table 1), aspirin / placebo: 45-54 12,010 / 12,015; 55-64 5,876 / 5,878; 65+ 2,048 / 2,049. Among those opting in to post-trial follow-up: 45-54 10,392 / 10,369; 55-64 5,021 / 4,930; 65+ 1,500 / 1,470. Mean age 55 at randomisation.
- Colorectal cancer, whole cohort (Table 2), aspirin cases / placebo cases, HR (95% CI):
  - Overall: 202 / 249, 0.80 (0.67-0.97), p 0.021
  - Trial period: 144 / 150, 0.96 (0.76-1.20)
  - Post-trial: 58 / 99, 0.58 (0.42-0.80), p<0.001
  - Placebo post-trial = 99, so just under 100 even in the whole cohort.
- Age-stratified effect: the text says "There were no apparent interactions with baseline characteristics (Appendix Table 2)". Appendix Table 2 was NOT opened, so no age-stratum events, HR or CI are available here.
- Heart 2015 subset (27,939 women with plasma, so a subset): 168 colorectal cases during trial (median 10.1 y), further 107 post-trial (median 7.2 y); age >65 = 2,968 (11%). Observed 15-year colorectal absolute risk reduction in percent (95% CI): total 0.14 (0.02 to 0.59); women <65 0.17 (0.04 to 0.55); women >=65 -0.11 (-1.15 to 0.93) (negative = more cases on aspirin). Event counts by age and arm are not given in the main text. Text states benefit for colorectal cancer and CVD "increased with higher age" in the predicted ARR (model-based, not an observed stratum HR).

## ASPREE, JNCI 2020 (Table 1, 2, 3 read). FULL text, figure not read

- Design: 100 mg daily vs placebo; Australia and US; age >=70 (US minorities >=65); 19,114 randomised (aspirin 9,525; placebo 9,589); median follow-up 4.7 years (44,007 and 44,382 person-years, cancer-death risk time).
- Age at baseline (Table 1), aspirin / placebo: 65-69 284 / 280; 70-74 5,243 / 5,356; 75-79 2,533 / 2,490; 80-84 1,085 / 1,111; 85+ 380 / 352.
- All first incident cancers: 981 / 952, HR 1.04 (0.95-1.14). Solid tumours 893 / 859, HR 1.05 (0.95-1.15).
- Colorectal incidence: 139 / 137, HR 1.02 (0.81-1.30). Colorectal death: 35 / 20, HR 1.77 (1.02-3.06).
- Age subgroups: Figure 3 (forest plots by age, BMI, prior cancer, family history) is described but its numbers were not in the text. Text: effect "appeared similar across" subgroups; "an aspirin-associated non-statistically significant trend toward increasing cancer mortality, but not cancer incidence, was observed with age"; "no evidence of effect modification on mortality by age". No age-stratum events or HR for incidence were obtained.

## ASPREE long-term, JAMA Oncol 2026 (Orchard et al.). ABSTRACT only

- Median follow-up 8.6 years (IQR 7.4-10.0), ASPREE plus ASPREE-XT, 19,114 people, mean age 75.1 (SD 4.5). 3,448 incident cancers, 1,173 cancer deaths.
- All cancer HR 0.98 (0.92-1.05); colorectal HR 1.01 (0.84-1.21); cancer mortality HR 1.15 (1.03-1.29). Post-RCT period only, 14,907 people without cancer during the RCT: 1,451 incident cancers, HR 0.91 (0.82-1.01); cancer mortality HR 1.02 (0.83-1.25).
- Arm-specific colorectal counts and age strata: not in the abstract; PMC gave no full text.

## Rothwell meta-analyses. ABSTRACT only

- Rothwell 2012 (Lancet 379:1602, PMID 22440946): six trials of daily low-dose aspirin in primary prevention, 35,535 participants; cancer incidence from 3 years onwards, 324 (aspirin) vs 421 (control) cases, OR 0.76 (0.66-0.88); women 132 vs 176, OR 0.75 (0.59-0.94); men 192 vs 245, OR 0.77 (0.63-0.93). Methods say stratification by age, sex, smoking; the abstract gives no age-stratum numbers. (The JNCI ASPREE text states that this paper reported an increase in cancer diagnosis in people aged 70+ when follow-up was limited to 3 years, only in those with low body weight; this is a second-hand statement, not read from Rothwell 2012.)
- Rothwell 2010 (Lancet 376:1741, PMID 20970847): four trials aspirin vs control, 14,033 patients, 391 colorectal cancers (both arms), median follow-up 18.3 years, mean scheduled treatment 6.0 years. Colon cancer incidence HR 0.76 (0.60-0.96); rectal HR 0.90 (0.63-1.30); proximal colon HR 0.45 (0.28-0.74); distal colon HR 1.10 (0.73-1.64); proximal colon with 5+ years of scheduled treatment HR 0.35 (0.20-0.63). No age strata in the abstract.
- Rothwell 2011 (Lancet 377:31, PMID 21144578): cancer death, 25,570 patients, 674 deaths, OR 0.79 (0.68-0.92); individual patient data benefit only after 5 years, all cancers HR 0.66 (0.50-0.87), gastrointestinal HR 0.46 (0.27-0.77); 20-year cancer death in three trials, 1,634 deaths in 12,659 patients, all solid cancers HR 0.80 (0.72-0.88). No age strata in the abstract.

## JPAD (Okada 2018 Diabetes Care). ABSTRACT only

- Japanese type 2 diabetes, 2,536 people, aspirin 81 or 100 mg daily vs no aspirin; median follow-up 10.7 years; 318 cancers in total. Total cancer HR 0.92 (0.73-1.14).
- Age: participants >=65: no effect (numbers not in abstract); participants <65: HR 0.67 (0.44-0.99), p 0.048; adjusted HR 0.66 (0.43-0.99). Event counts per stratum and arm: not given in the abstract. Total cancer only, no colorectal split.

## ASCEND (Bowman 2018 NEJM). ABSTRACT only

- Diabetes, 15,480 randomised, 100 mg daily, mean follow-up 7.4 years. Gastrointestinal tract cancer 157 (2.0%) aspirin vs 158 (2.0%) placebo; all cancers 897 (11.6%) vs 887 (11.5%). No age strata in the abstract; long-term follow-up for cancer was "planned".

## Strata with at least about 100 control-arm events (what could be established)

- Established from reported numbers: only whole-cohort counts. WHS colorectal placebo 249 overall, 150 in trial, 99 post-trial; ASPREE colorectal placebo 137 (in trial, age 65-85+, mostly 70-79); ASPREE all-cancer placebo 952; ASCEND placebo GI cancer 158, all cancer 887; Rothwell 2012 control cancer incidence 421.
- No age-defined stratum with a reported control-arm event count was found. WHS age 65+ (placebo 2,049 at start) and JPAD <65 / >=65 counts are in the appendix or full text that were not opened; WHS age-stratified counts in Appendix Table 2 are the most promising place to look next.

## Not obtained

- WHS Appendix Table 2 (interaction with baseline characteristics including age), and Heart 2015 appendices.
- ASPREE JNCI Figure 3 (age subgroups) and ASPREE JAMA Oncol 2026 full text (PMC returned an empty text).
- Rothwell 2010/2011/2012 full text (no PMC); the age-stratified tables of the 2012 paper.
- JPAD full text; ASCEND full text; Physicians' Health Study; ARRIVE; CAPP2, ASCOLT, ADD-ASPIRIN.
- One tool call failed twice (convert_article_ids for 23856681 and 41609798 returned an API error once; the metadata call supplied the PMCIDs instead).
