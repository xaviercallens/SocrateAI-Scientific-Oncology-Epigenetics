Drafted 2026-11-28 by a language model, not reviewed by a human.

# Grading scheme for layer 6 items (slot l6_evidence_grading)

Every item in a domain file or a cancer card is graded on the seven fields below. Benefit fields and harm fields have equal weight: an item with a benefit and no harm entry is incomplete, and the missing entry reads "harms unquantified", never blank. Grades describe the evidence, not an action.

## 1. Effect
State the outcome (incidence, stage shift, cancer mortality, all-cause mortality), the contrast (exposed against unexposed, invited against not invited, treated against placebo), the measure (rate ratio, hazard ratio, risk ratio, odds ratio) and its interval. Name the denominator population.

## 2. Certainty
Two parts. First the design: randomised trial, pooled cohort, case-control, ecological or model. Second a GRADE-style judgement stated in words when a source gives one, otherwise "not graded by the source". When this layer judges certainty itself, the label is [X] and the reasons are listed (risk of bias, inconsistency, indirectness, imprecision, publication bias). Association from observational data is never labelled as an effect of a change in behaviour; that needs the change to have been studied.

| Label | Meaning in this layer |
|---|---|
| R | randomised comparison of the intervention on the stated outcome |
| R-surrogate | randomised, but the outcome is a precursor or biomarker |
| O-strong | several prospective cohorts, consistent, dose-response, with confounding addressed in the source |
| O-weak | inconsistent, case-control dominated, or confounding obvious |
| M | model-based (attributable fractions, simulation) |
| H | hypothesis, mechanism only |

## 3. Harms and overdiagnosis
List every harm the source reports with a number where there is one: bleeding, perforation, false positives and the biopsies they cause, overtreatment, adverse events, anxiety, radiation. For screening, overdiagnosis is a harm with its own line: the share of detected cancers that would not have caused symptoms. Overdiagnosis estimates differ by method; the method is recorded. "Not reported in the abstract" is a legitimate entry and is a data request.

## 4. Absolute against relative change
A relative effect is shown only with the absolute change beside it. Absolute change = baseline risk in the study population over the study horizon, times (1 minus the relative effect). The baseline comes from the same population, or from layer 2 incidence when the item is moved to another population, with the transfer assumption written down. A relative reduction of the same size gives a very different absolute change in a low-risk and a high-risk population.

Restrictions added in repair round 2. (a) Step 4 and step 5 are computed only for items labelled R or R-surrogate with a measured effect on the stated outcome. Items labelled O-strong, O-weak, M or H appear only as association scenarios carrying the flag `not a causal effect`, and are never turned into cases averted or a number needed. (b) The computation assumes a constant relative effect across risk strata, no competing mortality and no lead-time or length-bias distortion. Each of the three is named in the item; where competing mortality is large (older strata) the absolute change is corrected for it or flagged as an overestimate. (c) Transfer to another population is a scenario, with the transfer assumption written down.

## 5. Number needed to screen (or invite, or treat)
Number needed = 1 divided by the absolute risk reduction, with an interval, and the follow-up time it refers to. Two companion numbers are mandatory for screening: the number needed to diagnose (how many cancers are found per death averted) and the harm count per death averted. A number needed without its follow-up time is rejected by the checklist.

Worked reading of a retrieved result (arithmetic on cited numbers, [X] for the arithmetic (arithmetic only, no ledger row, no audit), [L] for the inputs): in the 23-year follow-up of the European prostate screening trial the absolute risk reduction in prostate cancer mortality was 0.22 percent and one death was prevented per 456 men invited (PMID:41160819, abstract-only). The inverse of 0.0022 is about 455, consistent with the printed 456. The same abstract gives one death averted per 12 men diagnosed, and a cumulative incidence ratio of 1.30, which is the overdiagnosis signal that must be shown beside the benefit.

## 6. Equity and access
Record who was studied and who was not, uptake, and coverage. An item studied in one ancestry, sex, income band or health system carries that restriction forward. Examples already visible in retrieved abstracts: global birth-dose hepatitis B vaccine coverage 45 percent in 2024 (PMID:42081318); 29.2 percent enrolment in a population invitation to concomitant HPV vaccination and screening (PMID:38693149); vitamin D trials with too few participants of non-White ethnicity and too few baseline 25-hydroxyvitamin D measurements to draw conclusions (PMID:37004841). A benefit that depends on access is graded together with the access gap.

## 7. Time to benefit
State when the benefit appears and how long the harm takes to appear. Cancer prevention often shows a lag of years (cessation, screening) while some harms are immediate (procedures, bleeding, adverse events). Retrieved examples: lung cancer mortality ratios fall with years since cessation (PMID:38462148); the prostate trial number needed to invite changed with follow-up (PMID:41160819 and PMID:30824296, which differ in method and horizon); the community Helicobacter pylori trial followed 11.8 years (PMID:39079993). Competing mortality in older strata shortens the useful horizon and is entered explicitly.

## 8. Interactions, uptake and cost (added in round 2)
Three quantities are carried beside the effect when a stratum rather than a single exposure is modelled. Interaction: the contrast between the joint effect of two exposures and the separate effects, reported on the additive and the multiplicative scale (`domains/interactions.md`). Uptake and adherence: the share of a stratum reached and the share that keeps it up over time, never assumed to be 100 percent (`domains/behaviour_change_implementation.md`). Cost: cost per case averted or per quality-adjusted life year, only where cost and utility inputs are published for the health system; otherwise "not computed". Subgroup coverage follows section 6 and `domains/equity_access.md`: a stratum with no performance data carries the flag `no_data`.

## Item template
```
item:            <name>
population:      <who, where, ages, years>
outcome/contrast:<...>
effect:          <measure, interval>            tier
certainty:       <label R | R-surrogate | O-strong | O-weak | M | H>, source statement
absolute change: <baseline, horizon, difference>   tier
number needed:   <value, interval, follow-up>      tier
harms:           <list with numbers or "unquantified">
overdiagnosis:   <estimate and method or "not reported">
equity/access:   <uptake, coverage, groups missing>
time to benefit: <...>
sources:         <PMID or DOI, abstract-only or full text, tier>
unknown:         <data requests>
```

## Checks applied before an item may be shown
1. All seven fields filled or marked unknown.
2. Harms entry present.
3. Absolute change next to every relative change.
4. No instruction wording; the validator lint covers English and French.
5. Every number tiered; every citation retrieved in the run that wrote it.

## 8. Screening biases and trial counting (added in repair round 1)
Stage shift is a surrogate, not a benefit. A screening programme can move diagnoses to earlier stages and still leave mortality unchanged; the UKCTOCS abstract in the ovary card shows this case (fewer stage III or IV cancers in the multimodal arm, no significant mortality reduction, PMID:37183782, abstract only). Four biases must be named whenever a screening item is graded:
| Bias | What it does | What the grading asks for |
|---|---|---|
| Lead time | survival counted from diagnosis grows by the earlier date even with no change in death date | mortality or all-cause endpoint from randomisation, not survival from diagnosis |
| Length bias | screening finds slow cancers more often than fast ones | randomised comparison, not comparison of screen-detected with symptomatic cases |
| Overdiagnosis | detection of cancers that would never have caused harm | excess incidence in the screened arm over the follow-up, interval-cancer rate, and sojourn-time estimates where the data allow; "not reported" is written when absent |
| Volunteer and healthy-screenee bias | people who attend differ from those who do not | intention-to-screen analysis |
Retrieval gaps recorded here and not filled in this round: a randomised colonoscopy mortality trial for colorectal screening, modern breast screening with tomosynthesis or dense-breast imaging, and HPV self-sampling are not in the retrieved set. They are recalled, unretrieved, tier X, and listed as data requests.

Counting rule: evidence lists count trials, not reports. Two reports of one trial (for example the 16- and 23-year European prostate screening reports) are one trial, and a meta-analysis that pools trials already listed is not an extra source for the same trial. Each card states the independent trial count beside its sources.
