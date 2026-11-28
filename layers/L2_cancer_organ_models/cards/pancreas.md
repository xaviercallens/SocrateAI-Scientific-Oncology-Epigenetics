Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Pancreas (ductal adenocarcinoma): cancer-organ card, layer 2

Slot: l2_pancreas. Target status of this card: PRIOR (descriptive priors only; no fit exists in this repository).

## 1. Cell of origin and organ

- The dominant tumour is pancreatic ductal adenocarcinoma (PDAC). Over 95 % of cases carry KRAS mutations; TP53, SMAD4 and CDKN2A are the usual tumour-suppressor hits [L, PMID:40694876].
- In genetically engineered mice, KRAS activation with Trp53 loss gives PDAC from both acinar and ductal cells. Ductal-derived tumour signatures are enriched in the human basal-like subtype and acinar-derived signatures in the classical subtype [L, PMID:34009137; mouse model, abstract only].
- Cystic precursors (intraductal papillary mucinous neoplasm, IPMN) are named as a surveillance population [L, PMID:40187844]. Other precursor lesions (PanIN) are recalled, unretrieved [X].

## 2. Drivers and epigenetic programmes

- Genetics alone does not explain PDAC variability; a review argues that heterogeneity is shaped by epigenetic regulation and by tumour-stroma interaction, and that classical and basal-like states form a gradual, reversible continuum driven by stromal crosstalk and chromatin remodelling [L, PMID:40694876; a review and a position, not a measurement].
- The classical/pancreatic-progenitor and basal-like/squamous signatures align across several published classifiers (Moffitt, Collisson, Bailey, Puleo, Chan-Seng-Yue). Basal-like is more chemoresistant and has shorter survival than classical [L, PMID:34805152].
- Targeted therapy on actionable mutations helps only 3 to 5 % of advanced cases [L, PMID:34805152]. This card does not discuss therapy; see layer 3.

## 3. Established exposures (effect sizes retrieved; attributable fractions not retrieved)

| Exposure | Retrieved effect | Source | Note |
|---|---|---|---|
| Current cigarette smoking | RR 1.8 (95 % CI 1.7-1.9) vs never; former smokers RR 1.2 (1.1-1.2) | PMID:30347287 | 78 studies; risk rose with few cigarettes; RR 0.6 (0.5-0.7) for former vs current after 20 years quit |
| Obesity | RR 1.19 (1.10-1.29) for BMI 30 vs 22; per BMI unit 1.02 (1.01-1.03) | PMID:12888824 | 2003 meta-analysis; authors say confounding cannot be excluded |
| Gallstones or cholecystectomy | RR 1.39 (1.28-1.52) | PMID:26684857 | independent of diabetes, obesity, smoking in stratified analysis; reverse causation not excluded here [X] |
| Proton-pump inhibitor use | OR 1.75 (1.12-2.72), I2 99 % | PMID:31928106 | very high heterogeneity; protopathic bias (drug started for early symptoms) is a plausible explanation [X] |
| New-onset diabetes after 50, pancreatic steatosis, chronic pancreatitis, hereditary syndromes | named as priority groups for targeted surveillance | PMID:40722803 | a review; no effect size taken |

Population attributable fractions: none retrieved. The slot stays open for them (section 8).

## 4. Age, sex and stage

- Matched comparator patients in a US registry sample had a mean age at diagnosis of 66.8 years and 51.3 % were female (n = 1504) [L, PMID:38959011]. This is a matched comparison sample, not an incidence curve.
- Age-specific incidence by sex: not retrieved. Needed for the layer-1 fit (section 8).
- Stage at diagnosis: in the same comparison, stage I was 10.3 % and stage II 25.1 % of registry controls; among surveillance-detected cases stage I was 38.5 % and stage II 30.8 % (n = 26) [L, PMID:38959011].
- Survival is poor: 5-year survival about 13 % in one review, below 12 % in another [L, PMID:40187844, PMID:40722803].

## 5. Subtypes that behave differently

| Subtype | Behaviour as retrieved | Source |
|---|---|---|
| Classical / pancreatic progenitor | better survival, enriched among acinar-derived signatures in mice | PMID:34805152, PMID:34009137 |
| Basal-like / quasi-mesenchymal / squamous | more chemoresistant, shorter survival, enriched by prior chemotherapy | PMID:34805152 |
| Hereditary or familial | surveillance eligibility defined by family history or germline status | PMID:31672839 |

## 6. Mapping to layer-1 parameters

| Parameter | Proposed reading for pancreas | What is assumption |
|---|---|---|
| r (initiation) | rate at which a duct or acinar cell acquires an oncogenic KRAS state | entire mapping: the two-stage model has one initiating event, while PDAC is multi-step with precursor lesions [X] |
| g (net growth) | net expansion of a KRAS-initiated clone, possibly different in classical and basal-like programmes | that growth is exponential and that the subtype sets g; no retrieved estimate |
| rho (conversion) | rate of progression from precursor (IPMN or PanIN) to invasive tumour | rho as a single rate; conversion is probably heterogeneous [X] |
| clearance | immune or stromal removal of initiated clones | the stroma may suppress rather than clear; direction unknown [X] |
| lag | time from first malignant cell to diagnosis, long because disease is asymptomatic until late | length of the lag; the retrieved reviews give no estimate |

Smoking acts plausibly on r and obesity or diabetes on g or on the stroma; both are hypotheses, not retrieved findings.

## 7. Repository material

- No pancreas-specific fit exists. cellmodel/tissues.json holds a mixed all-cancer fit (tier fitted, not a tissue) and a prostate fit; neither is used here.
- docs/MODELE-BIOLOGIQUE.md describes the reference model and its evolution rule; layers/L1_general_biology/manifest.json defines r, g, rho, clearance and lag.
- docs/litterature-par-cancer/conventionnels.md covers treatments and is outside this card.

## 8. Data that would fill the slot

1. Registry incidence by single year of age and sex (SEER, national registries) for PDAC, separated from neuroendocrine tumours.
2. Stage distribution by age and period.
3. Attributable fractions for smoking, excess weight, diabetes and alcohol in named populations.
4. Precursor prevalence (IPMN, PanIN) from imaging or autopsy series.
5. Clone-level data: sequencing of precursor lesions to anchor g and rho.

## 9. What would refute the mapping

- An incidence-by-age curve that a single two-stage model cannot fit within the registered tolerance, with a multi-stage model fitting clearly better.
- Precursor lesions that do not carry KRAS in a large fraction (the single-initiating-event reading would fail).
- Parameters r and g that do not differ between current and former smokers once the cohort data are in (the exposure-to-parameter map would fail).

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 34805152 | 10.3389/fcell.2021.743908 | subtyping review; abstract only | L |
| 40694876 | 10.1016/j.tranon.2025.102479 | heterogeneity review; abstract only | L |
| 34009137 | 10.1158/2159-8290.CD-20-0633 | mouse cell of origin; abstract only | L |
| 30347287 | 10.1016/j.ejca.2018.09.007 | smoking dose-response meta-analysis; abstract only | L |
| 12888824 | 10.1038/sj.bjc.6601140 | obesity meta-analysis; abstract only | L |
| 26684857 | 10.1097/MPA.0000000000000502 | gallstones meta-analysis; abstract only | L |
| 31928106 | 10.1080/14740338.2020.1715939 | PPI meta-analysis; abstract only | L |
| 38959011 | 10.1001/jamaoncol.2024.1930 | surveillance cohort vs registry; abstract only | L |
| 40187844 | 10.1016/S0140-6736(25)00261-2 | Lancet seminar; abstract only | L |
| 40722803 | 10.3390/biomedicines13071733 | early detection review; abstract only | L |
| 31672839 | 10.1136/gutjnl-2019-319352 | CAPS consensus; abstract only | L |
