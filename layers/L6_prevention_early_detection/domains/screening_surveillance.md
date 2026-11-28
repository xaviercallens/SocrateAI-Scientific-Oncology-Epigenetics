Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: screening programmes and surveillance schedules (slot l6_screening_programmes)
Population-level evidence only. No schedule for any person is given. Format follows `../GRADING.md`. Abstract-only readings retrieved 2026-11-28. Colorectal screening evidence sits in `../cards/colorectal.md` and was not re-retrieved in this unit.

## Evidence retrieved
Independent trials: the lung row is a meta-analysis of 8 trials (which contains NLST and NELSON, listed separately on the lung card); the breast row pools the older mammography trials that the breast card lists through several reviews; the prostate rows are reports of one trial (ERSPC) at 13, 16 and 23 years and count once; the cervix row pools 4 trials. A meta-analysis row and a row for one of its trials are overlapping, not additive. Ages and intervals in these rows are the studied populations as the sources define them, not eligibility statements.
| Programme | Benefit as printed | Harms and overdiagnosis as printed | Design, certainty | Tier |
|---|---|---|---|---|
| Lung, low-dose CT in people with a smoking history | 8 trials, 91,122 participants: lung cancer mortality RR 0.79 (0.72-0.87), moderate-certainty; all-cause mortality RR 0.95 (0.91-0.99), moderate-certainty. Entry mostly 20 or more pack-years, age 40 and over, Europe and USA | invasive tests RR 2.60 (2.41-2.80); false positives and recall higher, low-certainty; overdiagnosis estimate 18 percent (0 to 36), low-certainty; 60-day postoperative mortality not different | Cochrane review of randomised trials; GRADE stated by the authors | [L] PMID:35921047 |
| Breast, mammography | 8 trials about 600,000 women, 39-74: all seven eligible trials RR 0.81 (0.74-0.87) for breast cancer mortality at 13 years, adequately randomised trials RR 0.90 (0.79-1.02); the review argues breast cancer mortality is biased in favour of screening; no effect on all-cause mortality (RR 0.99) or total cancer mortality | lumpectomies and mastectomies RR 1.31 (1.22-1.42); the authors give a conditional example: if mortality falls 15 percent and overdiagnosis and overtreatment are 30 percent, then per 2000 women invited over 10 years one avoids death from breast cancer (the rest of the sentence was beyond the part of the abstract read; its remaining figure is not used here) | 2013 Cochrane review, older trials, a contested reading; R with bias concerns | [L] PMID:23737396 |
| Prostate, PSA, European randomised trial 23 years | prostate cancer mortality rate ratio 0.87 (0.80-0.95), absolute reduction 0.22 percent; one death prevented per 456 invited (306-943); per 12 diagnosed (8-26). At 16 years the number to invite was 628 (419-1481) in this report | cumulative incidence ratio 1.30 (1.26-1.33): excess diagnoses, the overdiagnosis signal; the authors call for risk-based approaches | randomised, R | [L] PMID:41160819 |
| Prostate, PSA, 16-year report | rate ratio 0.80 (0.72-0.89); invite 570 (16 years), 742 (13 years); diagnose 18 (26 at 13 years); first-round cases had higher PSA and higher mortality | not itemised in the abstract | randomised, R; differs from the 2025 report in method and horizon | [L] PMID:30824296 |
| Prostate, PSA plus kallikrein plus MRI, Finland | 61,193 men 50-63 randomised 1:3; participation 51 percent; among participants 32 low-grade and 128 high-grade cancers (0.41 and 1.65 percent cumulative incidence); the abstract was cut before the invited-group totals | the aim is to limit low-grade detection; mortality not an endpoint in this report | randomised, first-round descriptive; R-surrogate | [L] PMID:38581254 |
| Cervix, HPV testing against cytology | 4 randomised trials, 176,464 women aged 20-64, 6.5 years: rate ratio of invasive carcinoma 0.60 (0.40-0.89); 0.30 (0.15-0.60) if negative at entry; benefit after 2.5 years; lowest at 30-34 | not itemised in the abstract; follow-up for CIN overtreatment not shown | randomised, R | [L] PMID:24192252 |

## Certainty
Reading differs by site. Moderate-certainty mortality benefit for lung (selected high-exposure population). A contested, small mortality benefit and quantified overtreatment for breast in the older trials; modern programmes are not covered by this abstract. A benefit for prostate with large excess diagnosis. A benefit for cervix on invasive cancer when HPV testing is added to a system that already screens.

## Surveillance schedules
Surveillance (people with polyps, Barrett oesophagus, hereditary syndromes, treated cancers) is a different question from screening. No surveillance-interval source was retrieved in this unit: empty of evidence, listed in the data requests. Layer 4 `l4_screening_tests` supplies test performance; layer 5 supplies the stratification; both are not yet at a status that permits a schedule.

## Populations studied
Europe and the USA, ages 39-74, smokers with 20 or more pack-years for lung, men 55-69 for ERSPC (core age group), women 20-64 for cervix. Ancestry and socio-economic subgroups are not in the abstracts.

## Time to benefit
Prostate numbers fell from 628 to 456 invited per death averted between 16 and 23 years (PMID:41160819), and from 742 to 570 between 13 and 16 years (PMID:30824296): the benefit accrues over decades, so competing mortality matters in older strata. Lung trials followed 5 to 12 years.

## Absolute change and numbers needed
Printed for the prostate trial. For the others the abstracts give relative effects; absolute changes need baseline mortality by stratum from layer 2 and layer 5.

## What remains unknown
1. Overdiagnosis measured in the same trials and the same denominators as the benefit.
2. Modern breast programmes (digital mammography, tomography, density-based supplemental imaging).
3. Multi-cancer detection tests: mortality benefit unknown; evidence belongs to layer 4 cfDNA slots.
4. Risk-stratified programmes against age-only programmes: this is what layer 5 would feed once validated.
5. Equity: participation 51 percent in ProScreen and 29.2 percent in the Swedish HPV invitation; outcomes by access.
6. Colorectal, ovarian, pancreatic, liver, gastric surveillance sources.
