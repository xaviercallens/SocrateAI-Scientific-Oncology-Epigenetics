Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: endometrium (uterine corpus carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository.

## 1. Cell of origin and organ
Endometrial glandular epithelium of the uterine corpus. Cell-of-origin detail (stem or progenitor glands) is recalled, unretrieved [X].

## 2. Drivers and molecular programmes (generic, retrieved)
- Four TCGA-based molecular classes: POLE exonuclease-domain mutant (POLEmut), mismatch-repair deficient (MMRd), p53 abnormal (p53abn), no specific molecular profile (NSMP) [L, PMID:36496303, PMID:33290350, abstracts].
- ProMisE classifier (MMR IHC, POLE sequencing, p53 IHC) gave four prognostic subgroups; POLE mutant had the most favourable and p53 abnormal the worst prognosis [L, PMID:28061006, abstract only].
- Multiple-classifier tumours: 107 of 3518 profiled cancers (3%) showed p53abn plus another classifier; many p53 changes looked subclonal, suggesting a later event [L, PMID:31829447, abstract only].
- Epigenetic programme: MLH1 promoter methylation as the usual cause of sporadic MMR loss is recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| BMI, per 5 kg/m2 in women | RR 1.59 (p<0.0001) for endometrial cancer | [L] PMID:18280327, abstract only |
| BMI, premenopausal, per 5 kg/m2 | RR 1.49 (CI 1.39-1.61), graded strong evidence | [L] PMID:30387875, umbrella review abstract (truncated read) |
| Excess weight, all cancers | PAF 13.1% in women worldwide | [L] PMID:30445141, abstract only |
| 53 factors across 171 meta-analyses | only three associations graded strong | [L] PMID:30387875 |

No site-specific attributable fraction retrieved; request below.

## 4. Age and sex pattern, stage structure
Female only; postmenopausal predominance (the risk models below are built for women aged 45-85, PMID:36688725). Stage structure by histology: not retrieved. Low-risk endometrioid disease generally has excellent outcomes (stated in PMID:35992828 as "generally an excellent outcome").

## 5. Subtypes that behave differently
The four molecular classes differ in prognosis [L]. Classical type I (oestrogen-related, endometrioid) versus type II (p53abn, serous-like) is recalled, unretrieved [X], but the retrieved p53abn class maps onto the aggressive end.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r | mutation or epigenetic initiation in glands; in MMRd tumours raised by mismatch-repair loss (mutator) | ASSUMPTION [X] |
| g | promotion by unopposed oestrogen and adiposity-linked signalling; the BMI gradient suggests g and exposure-driven proliferation matter more than r | ASSUMPTION; the BMI RR is [L], the mechanism reading is not |
| rho | hyperplasia to carcinoma conversion | ASSUMPTION [X] |
| clearance | immune clearance; MMRd and POLEmut tumours are hypermutated, so immune pressure is a testable arm (link: docs/IMMUNITE-FACTEURS.md) | ASSUMPTION |
| lag | early symptomatic bleeding shortens the observed lag to diagnosis; this is a detection effect | structural |
| competing removal | hysterectomy for other reasons removes the organ at risk; incidence must be computed on the population still at risk | structural |

## 7. Data that would fill the slot
Registry incidence by age, histology and molecular class; BMI-stratified incidence; hysterectomy prevalence by age (to correct the denominator); cohorts with molecular class and exposure.

## 8. What would refute the mapping
- If incidence by BMI stratum shows a proportional shift at all ages (a change in r) rather than a growth-dependent shape, the promotion reading is not needed.
- If, after correcting for hysterectomy prevalence, incidence still turns down at older ages, a clearance or depletion term is needed; if it does not, the denominator was the cause.
- If molecular classes have identical age-incidence shape, class-specific parameters are not supported.

## 9. Repository links
No fit or doc for endometrium. Colorectal reference fit: C-085 (tier C), not transferable.

## 10. Sources retrieved in this run
PMID:36496303, 33290350, 28061006, 31829447, 18280327, 30387875, 30445141, 36688725, 35992828. All abstract-only reading.
