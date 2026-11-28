# S3f: vitamin D trials, design facts from full text (no effect estimates)

Written 2026-11-28 by a language model; **not human-checked**. Scope: design facts only. No hazard ratio, risk ratio, p-value or CI of the vitamin D effect is recorded here (the full texts contain them; they were not copied). Access is stated per source; where a full text could not be opened it says so and no abstract is substituted unless marked "abstract only".

## Access log

| Source | Full text opened? | How |
|---|---|---|
| VITAL, Manson NEJM 2019 (30415629, PMC6425757) | Yes (author manuscript with Tables 1-3; supplement tables S1-S4 not opened) | PubMed MCP full text |
| VITAL post-trial cancer report | Not found (earlier search: 0 records). A 2-year post-intervention follow-up is stated as ongoing in the Discussion | none |
| D-Health BMJ cardiovascular paper (37380191, PMC10302209), same cohort | Yes | PMC via WebFetch (summariser model, not a raw read) |
| D-Health mortality, Neale Lancet Diabetes Endocrinol 2022 (35026158) | **No**: no PMC record; publisher page returned HTTP 403. Abstract only (marked) | PubMed abstract |
| D-Health cancer incidence, Neale J Steroid Biochem Mol Biol 2025 (40096917) | **No**: no PMC record; not opened. Abstract only (marked) | PubMed abstract |
| WHI CaD, post-intervention, Cauley J Womens Health 2013 (24131320, PMC3882746) | Yes (Tables 1-2 via WebFetch summariser) | PMC |
| WHI CaD, Prentice Osteoporos Int 2013 (23208074, PMC3557387) | Partly: page text truncated at 100,000 characters, remainder checked for 25-OH-D and cancer deaths (none) | PMC via WebFetch summariser |
| WHI CaD colorectal, Wactawski-Wende NEJM 2006 (16481636) | **No**: no PMC record | none |
| WHI CaD long-term, Thomson Ann Intern Med 2024 (38467003) | **No**: publisher page HTTP 403. Abstract only (marked) | PubMed abstract |

WebFetch answers come from a small model summarising the page; numbers taken that way are marked (S) and should be re-read by a human against the PMC page.

## Table

| Item | VITAL | D-Health | WHI calcium + D |
|---|---|---|---|
| n per arm | 12,927 D, 12,944 placebo (Table 1) | 10,662 D, 10,653 placebo randomised; 10,658 / 10,644 analysed in BMJ paper (S) | 18,176 CaD, 18,106 placebo (abstract of 24131320; placebo 18,106 in Table 1 of 23208074 (S)); extension 15,025 CaD, 14,837 placebo (Table 1, 24131320 (S)) |
| Age | mean 67.1 (SD 7.1); eligibility men >=50, women >=55; 12.8% >=75 (Table 1) | mean 69 (SD 5); range 60-84 (S) | postmenopausal 50-79; mean not reported in the texts read |
| Sex | 50.6% women (Table 1) | 54% men in both arms (S) | women only |
| Dose | D3 2000 IU/day (2x2 with omega-3 1 g/day) | D3 60,000 IU once a month | calcium 1000 mg (as carbonate) + D3 400 IU/day |
| Years of treatment | median 5.3, range 3.8-6.1 (Methods) | up to 5; median 5 (S) | average 7.0 (to 30 March 2005) |
| Follow-up | median 5.3 (end 31 Dec 2017); mortality follow-up over 98%; max stated only as range of intervention, 6.1 | median 5.7 (IQR 5.4-6.7) in mortality paper (abstract only); max not stated; BMJ paper: median 5 and follow-up ended at 5 y + 1 month or 31 Dec 2019 (S) | 7.0 on trial + 4.9 post-intervention = 11.1 mean (S); Ann Intern Med 2024: median cumulative 22.3 years to Dec 2020 (abstract only) |
| Placebo events: all incident cancer | 824 invasive (Table 2) | 1,304 (cancer excluding keratinocyte; abstract only, 40096917; full text not opened) | 1,411 invasive in trial phase (Table 1, 23208074 (S)); 2,617 "total cancer" over the combined 11 y (Table 2, 24131320, summed over age groups (S)) |
| Placebo: colorectal | 47 | not retrieved | 154 (trial phase (S)); 267 combined 11 y (S) |
| Placebo: breast | 122 | not retrieved | 546 invasive (trial phase (S)); 816 combined (S) |
| Placebo: prostate | 219 | not retrieved | not applicable (women) |
| Placebo: cancer death | 187 (Table 2) | not retrieved (mortality paper not opened) | trial phase: "data not shown" (24131320); 1,943 over 22.3 y (Ann Intern Med 2024, abstract only) |
| Placebo: all-cause death | 493 (Table 2) | 538 (mortality paper, abstract only) | 807 trial phase (S); 1,823 combined 11 y (S); 7,748 over 22.3 y (abstract only) |
| Person-years | not stated in the text read | not stated | not stated (annualised rates only) |
| Baseline 25-OH-D | measured in 15,787 of 25,871 (analysable); mean 30.8 ng/mL (SD 10.0) = about 77 nmol/L; 12.7% below 20 ng/mL (50 nmol/L); 32.2% 20 to <30 ng/mL; so about 45% below 30 ng/mL (30 ng/mL = 75 nmol/L); below 20 nmol/L not reported | not measured at baseline; predicted (boosted regression trees) from a placebo subset; 24.0% (D) and 24.8% (placebo) predicted below 50 nmol/L; placebo mean during trial 77 (SD 25) nmol/L (abstract); shares below 25 or 30 nmol/L not reported (S) | not reported (intake in IU/day only) |
| Post-trial follow-up | planned 2 years, ongoing at publication; cancer result not found | none found | yes: 4.9 y (2013), to 22.3 y (2024) |

## Verdict per trial

- **VITAL**: 187 placebo cancer deaths (>=100) and 824 placebo incident cancers (>=400): **reaches both**. Only 12.7% were below 20 ng/mL (about 2,000 of 15,787 measured), none below 20 nmol/L reported; essentially a replete cohort. Colorectal only 47 placebo cases.
- **D-Health**: 1,304 placebo cancers (abstract only) reaches 400; placebo cancer deaths not retrieved (538 all-cause placebo deaths; cancer deaths likely above 100, inference not read). Verdict: **reaches the incidence threshold; the cancer death threshold not confirmed**. Deficiency: about one quarter predicted below 50 nmol/L; the prediction had a positive predictive value of 0.23 (S), so the deficient share is not known; the placebo mean was 77 nmol/L.
- **WHI CaD**: 1,411 placebo invasive cancers in the trial phase: **reaches 400**; cancer death count by arm only in the 2024 abstract (1,943 over 22.3 y: reaches 100, abstract only). Deficiency unknown (no baseline 25-OH-D); calcium 1000 mg co-intervention and a low D dose (400 IU) make it a weak vitamin D test.

## Participants deficient

- VITAL: about 2,000 measured below 20 ng/mL (50 nmol/L, the bone-health cut-point), roughly 12.7% of 15,787. The paper itself says a trial in people with very low levels is not feasible.
- D-Health: no baseline blood; about a quarter predicted below 50 nmol/L, with a poor predictive value.
- WHI: not measured.
- No trial here tested people selected for deficiency.

## Limits

- D-Health mortality and cancer papers and the WHI NEJM 2006 and Annals 2024 papers could not be opened; their numbers are abstract only and marked. VITAL supplement tables not opened. Person-years not found in any text read.
- (S) numbers come from a summarising model and are not verified against the page.
- Prostate placebo counts for D-Health not retrieved.
