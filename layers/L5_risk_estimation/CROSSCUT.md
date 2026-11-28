# Cross-cancer slots for layer 5 (round 2)

Drafted 2026-11-28 by a language model, not reviewed by a human.

Specifications only. No person-level output. Policy rule 4 applies to every slot here. Tiers: L retrieved (abstract only), X recalled and unretrieved.

## 1. Competing risks and multistate integration (slot `l5_competing_multistate`)
Problem: a person is exposed to several cancers and to death from other causes at once. A per-cancer model that ignores the other hazards overstates absolute risk, most at older ages.
| Item | Specification |
|---|---|
| Structure | states: well, each cancer type, post-cancer, death from other causes; transitions are age-specific hazards; the cancer-specific cards supply the cause-specific hazards |
| Estimators | cause-specific hazards with cumulative incidence by product-limit or Aalen-Johansen type calculation; subdistribution (Fine-Gray) models for the cumulative incidence of one event; multistate models when history matters |
| Retrieved evidence | a multistate model of age-specific transitions across 10 cardiometabolic states with a polygenic score, 480 638 UK Biobank participants, reported better discrimination than a 30-year Framingham score in held-out data (PMID:38849421, DOI:10.1038/s41467-024-49296-9, abstract only, cardiometabolic not cancer) [L]; a Fine-Gray competing-risks analysis in a registry cohort, prognostic and not incidence (PMID:32756116, DOI:10.1097/MD.0000000000021322) [L] |
| Data needs | registry-linked cohort with all-cause death and cause of death, several cancer outcomes, age at entry, follow-up long enough for older ages |
| Failure modes | sparse transitions; informative censoring by screening exit; cause-of-death misclassification; competing-risk sum exceeding the all-cause hazard |
| Validation | calibration of cumulative incidence by cause at stated horizons; sum of cause-specific incidences consistent with all-cause mortality in the registry; per-cancer gate rows G1 to G11 unchanged |
| Acceptance for DESIGNED | structure, estimators, data needs and checks written; no fit |

## 2. Multi-cancer joint risk (slot `l5_multicancer_joint`)
Problem: shared exposures (smoking, adiposity, alcohol, ageing biology, germline) induce correlation between cancer risks; separate models double count or miss it.
| Item | Specification |
|---|---|
| Structure options | shared latent factors with cancer-specific loadings (Bayesian hierarchical); multi-output survival network with shared trunk; independent models plus a joint calibration layer |
| Retrieved evidence | none for multi-cancer joint prediction: two PubMed searches returned no matching article; this is a gap [X for any recalled source] |
| Data needs | one cohort with several cancers recorded, enough events per site; pooled consortia |
| Failure modes | rare cancers borrowing strength from common ones in a way that hides heterogeneity; shared factors absorbing screening intensity; confounding by shared exposures |
| Validation | per-cancer calibration must not worsen against the single-cancer model; joint coverage of prediction intervals; subgroup tables per cancer |
| Rule | a joint model is released only if each marginal cancer card has passed its gate |

## 3. Fairness, ancestry and low- and middle-income calibration (slot `l5_fairness_ancestry_calibration`)
| Item | Specification |
|---|---|
| Problem | models built in European-ancestry, high-income data mis-calibrate elsewhere; incidence baselines and risk-factor distributions differ by group and country |
| Retrieved evidence | BOADICEA adapted with ethnicity-specific risk-factor distributions and incidences, with the authors stating that prospective validation is needed (PMID:40676226) [L]; endometrial models mostly developed in White or European postmenopausal data, with calibration overestimating in some models (PMID:41257634) [L]; a Korean-specific polygenic model built because European-trained scores transfer less well (PMID:38200428) [L]; uneven transfer of genetic risk prediction across populations (PMID:28366442, retrieved in round 1) [L] |
| Method | replace the baseline hazard by the local registry incidence (recalibration in the large); re-estimate risk-factor distributions by group; ancestry-adjusted polygenic scores for admixed people; per-group slope and O/E |
| LMIC gap | no LMIC-specific incidence or model source was retrieved in this round [X]; registry coverage is the limiting input |
| Validation | gate row G7 extended: group-wise slope, O/E, C statistic and net benefit with intervals; any group with too few events is reported as unvalidated; no pooled figure claimed fair |
| Failure modes | self-reported ethnicity as a proxy for ancestry; registry under-ascertainment in LMIC; screening-intensity differences read as biology |

## 4. Risk updating over time (slot `l5_risk_updating_landmark`)
| Item | Specification |
|---|---|
| Problem | exposures, biomarkers and screening results change; a one-time baseline model ignores new information |
| Options | landmark models (a system of models refitted at landmark times); joint longitudinal-survival models; multistate with covariates updated at transitions |
| Retrieved evidence | a review of landmark and joint-model approaches with a kernel-weighted landmark framework, illustrated on chronic kidney disease (PMID:29250207, DOI:10.1007/s12561-016-9183-7, abstract only) [L]; the multistate model above (PMID:38849421) [L]; both non-cancer |
| Data needs | repeated measures with timestamps, irregular spacing, screening and diagnostic events recorded with dates |
| Failure modes | immortal-time bias at landmarks; informative visit patterns (people with symptoms are measured more); feedback from a screening result into later measurement; drift |
| Validation | time-dependent discrimination and calibration at each landmark and horizon; temporal split; drift monitor per `VALIDATION.md` section 9 |

## 5. Sex-specific variants (slot `l5_sex_specific_variants`)
| Group | Cancers | Handling |
|---|---|---|
| sex-exclusive organ | prostate (male); ovary, cervix, endometrium (female) | one model, population restricted; the other sex has no variant |
| sex-dependent incidence and exposure | lung, colorectal, bladder, kidney, liver, stomach, oesophagus, head and neck, melanoma, pancreas, thyroid, lymphoma, leukaemia, myeloma, glioma | separate baseline hazards by sex at minimum; sex-specific coefficients tested, not assumed; separate calibration by sex |
| breast | female model; male breast cancer is rare and needs a separate specification, not a reuse | held as a data request |
| Retrieved evidence | a Chinese lung screening cohort used a sex-specific risk score, with a passive-smoking item for women only (PMID:35276087, DOI:10.1016/S2213-2600(21)00560-9, abstract only, used to select who was offered CT, not validated as a risk model here) [L]; a review that lung cancer treatment and screening guidelines do not incorporate sex-specific differences (PMID:37940410) [L]; repository proxy for head and neck, men to women ratio 4.47 (C-049) [C] |
| Validation | sex-stratified gate rows; reporting of events per sex; sex never used only as a proxy for exposure that can be measured |
| Failure modes | pooling both sexes hides slope differences; hormone-related exposures coded for one sex only |
