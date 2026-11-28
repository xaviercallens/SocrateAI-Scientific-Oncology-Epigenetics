Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 catalogue: modalities and biomarker classes

Cross-cutting, class level. Ontology fields: `README.md` section 2. Per-cancer detail is in `cards/`. No recommendation, no performance claim for a person. Where this file names a class without a retrieved source, the performance column is `unknown` and the evidence tier is X (recalled, unretrieved or not looked up). Only the multi-cancer row below carries a retrieved figure.

## Classes
| class | analyte and matrix | typical intended uses | main validity questions | failure modes to test | evidence in this file |
|---|---|---|---|---|---|
| Imaging (mammography, low-dose CT, MRI, ultrasound) | tissue density and morphology, image | screening, diagnosis, staging, response | reader variability, spectrum, interval cancers, overdiagnosis, radiation | lead-time and length bias, protocol drift across scanners | X |
| Endoscopy (colonoscopy, cystoscopy, gastroscopy, bronchoscopy) | direct view plus biopsy | diagnosis, surveillance, polyp removal | operator quality, miss rate, procedure harm | detection depends on operator and preparation | X |
| Cytology (cervical, urinary, fine-needle) | cells on slide | screening, triage, diagnosis | inter-observer agreement, sampling adequacy | low sensitivity of single reads, adequacy | X |
| Histopathology | tissue section, H and E | diagnosis, grade, stage margin | inter-observer variation, sampling | tumour heterogeneity, small biopsy | X |
| Immunohistochemistry | protein in tissue (receptors, PD-L1, mismatch-repair proteins) | classification, prediction of response, triage | pre-analytic (fixation time), antibody clone, scoring cut-off, assay-drug pairing | cut-offs differ across clones and scorers | X |
| Germline testing | DNA from blood or saliva, variants in cancer-predisposition genes | hereditary risk assessment, cascade testing | variant classification (uncertain significance), penetrance by ancestry and ascertainment | ascertainment bias in penetrance, reclassification over time | X |
| Somatic panels, whole-exome, whole-genome | tumour DNA, RNA | classification, actionability, trial matching | tumour purity, depth, variant calling, interpretation tiers | clonal haematopoiesis in plasma assays, panel content drift | X |
| MSI, HRD, TMB | tumour genome-wide signatures | classification, prediction of response | assay concordance, threshold definition, panel size effect on TMB | thresholds not transferable across assays | X |
| Serum and urine protein markers (PSA, CA-125, CEA, AFP, CA 19-9, others) | protein, serum or urine | monitoring, triage, sometimes screening | non-cancer causes of elevation, threshold, age and sex dependence | low specificity at screening prevalence, biological variation | X |
| ctDNA (tumour-informed or tumour-agnostic) | tumour-derived DNA fragments, plasma | minimal residual disease, monitoring, therapy selection | limit of detection, input volume, clonal haematopoiesis, shedding differences | low shedding in some tumours, false negatives at low burden | X |
| cfDNA methylation and fragmentomics | methylation patterns, fragment length, end motifs, nucleosome footprint, plasma | early detection, tissue-of-origin prediction, monitoring | training cohort spectrum, stage mix, specificity at screening prevalence, tissue-of-origin accuracy | batch and site effects, case-control artefacts, age and inflammation confounding | retrieved, below |
| Multi-cancer early detection (MCED) | cfDNA signal plus classifier, plasma | candidate complement to single-cancer screening | specificity, sensitivity by stage, tissue-of-origin accuracy, harm of work-up after a positive, utility on mortality | stage I sensitivity, overdiagnosis, case-control optimism | retrieved, below |
| Digital pathology and radiomics | features or deep models from slides or images | diagnosis support, grading, outcome prediction | external validation across scanners and sites, calibration, shortcut learning | site stain or scanner shortcuts, label noise, spectrum | X |
| Wearables and breath tests (emerging) | physiological streams, volatile organic compounds | candidate early-signal sources | analytic validity first (repeatability, confounders such as diet, smoking), then clinical validity | uncontrolled confounding, tiny cohorts, no prospective validation | X |
| Polygenic and clinical risk scores as inputs | germline variants plus covariates | stratification input to layer 5 | calibration by ancestry, transport across populations | miscalibration outside development population | X |

## Retrieved anchor, MCED
| item | value | tier and reading |
|---|---|---|
| Design | prospective, case-controlled, observational, third CCGA substudy, independent validation set of 4077 participants (2823 cancer, 1254 non-cancer) | [L, PMID:34176681, abstract only] |
| Specificity | 99.5% (95% CI 99.0% to 99.8%) | [L, same] |
| Overall sensitivity | 51.5% (49.6% to 53.3%); stage I 16.8%, II 40.4%, III 77.0%, IV 90.1% | [L, same] |
| Tissue-of-origin accuracy in true positives | 88.7% (87.0% to 90.2%) | [L, same] |
| Not in the abstract | prevalence in a screened population, mortality benefit, harms of work-up | unknown; clinical utility rung empty |

Sensitivity rising steeply with stage is the pattern the ontology asks to record, because early-stage sensitivity is what an early-detection use needs. See `README.md` section 4 for what a given specificity implies at low prevalence.

## Cross-class gaps (data requests)
- Prospective cohorts with stored plasma and long follow-up, to measure sensitivity at screening prevalence rather than in case-control sets.
- Paired comparisons of assays on the same samples, to estimate how correlated their errors are (needed for serial-test arithmetic).
- Reader and site variability data for imaging and pathology models.
- Cost and harm data for follow-up work-up after a false positive.

## Acceptance for catalogue slots (see updates file)
An entry counts as DESIGNED when the ontology fields are listed with their sources. It counts as PRIOR when at least two retrieved sources, each with tier and reading depth, are recorded in a card or file of this layer. Nothing here is above PRIOR.
