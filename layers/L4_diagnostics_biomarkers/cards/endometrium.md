Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 card: endometrium diagnostics and biomarkers

Reference ontology: slot l4_ontology. Figures [L] from retrieved abstracts, abstract-only reading. No recommendation.

## Established diagnostic classification (tissue)
| Test | Intended use | Evidence | Limits |
|---|---|---|---|
| Morphology (histotype, grade) | classification and risk grouping | morphological subclassification has suboptimal reproducibility, between biopsy and hysterectomy and between observers [L, PMID:33290350, abstract] | observer variation limits risk prediction |
| Mismatch-repair IHC (MMR proteins) | identify MMRd class | part of a limited panel that can be performed reproducibly on biopsy [L, PMID:33290350] | reflex MLH1 methylation and germline testing are recalled, unretrieved [X] |
| p53 IHC | identify p53abn class | same panel [L, PMID:33290350] | multiple-classifier cases: 107 of 3518 (3%) have p53abn plus another feature; some p53 changes subclonal [L, PMID:31829447] |
| POLE exonuclease-domain sequencing | identify POLEmut class | same panel [L, PMID:33290350] | sequencing access varies (recalled, [X]) |
| ProMisE decision tree (MMR IHC, POLE EDM, p53 IHC) | prognostic classification | categorised all 319 new cases into four groups with distinct overall, disease-specific and progression-free survival (P<.001) [L, PMID:28061006] | single institution confirmation; ESMO low and intermediate risk did not differ in survival in that cohort |

## Computational pathology
im4MEC (interpretable deep learning on H&E whole-slide images) predicts the four classes; trained on 2028 patients across PORTEC trials and cohorts, PORTEC-3 held out as an independent test set, metric macro AUROC [L, PMID:36496303, abstract truncated; AUROC value not read]. Status: research tool, not a replacement for molecular testing.

## Preoperative risk model
ENDORISK (Bayesian network, machine learning) predicts lymph node metastasis and 5-year disease-specific survival; external validation in 425 patients in Brno: AUC 0.84 (0.77-0.90) for lymph node metastasis and 0.86 (0.79-0.93) for survival [L, PMID:35992828, abstract only]. Retrospective, single centre.

## Screening and symptom-triggered tests
- Population screening of average-risk women: no retrieved evidence. Transvaginal ultrasound endometrial thickness, endometrial biopsy and hysteroscopy are recalled, unretrieved [X]; none graded.
- Because early bleeding prompts diagnosis, the observed stage distribution is biased toward early stage (design note).

## Liquid biopsy (emerging)
cfDNA methylation, uterine lavage and cervical-sample tests for endometrial cancer are recalled, unretrieved [X]; evidence status X.

## Data needed
Paired biopsy and hysterectomy classifications; test performance in postmenopausal bleeding cohorts with stratification by BMI; molecular class distribution by age; prospective liquid-biopsy cohorts.

## Sources retrieved in this run
PMID:28061006, 33290350, 31829447, 36496303, 35992828. Abstract-only.
