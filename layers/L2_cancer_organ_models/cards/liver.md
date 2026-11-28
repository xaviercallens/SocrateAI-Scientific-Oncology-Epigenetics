Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Liver (hepatocellular carcinoma): cancer-organ card, layer 2

Slot: l2_liver. Target status of this card: PRIOR. No fit exists in this repository for liver cancer.

## 1. Cell of origin and organ

- Hepatocellular carcinoma (HCC) is the most common primary liver cancer and typically arises on a background of cirrhosis [L, PMID:36940070]. In an Indian multicentre series (2,664 HCC cases), 27.9 % had no cirrhosis [L, PMID:36940070].
- The organ-level process is chronic injury, inflammation, fibrosis and regeneration; the cell of origin (mature hepatocyte or progenitor) is recalled, unretrieved [X].

## 2. Drivers and epigenetic programmes

- The most frequently altered genes in HCC are TERT, CTNNB1 and TP53 (a review plus 36 local tumours). Many molecular classifications have been proposed, none univocal [L, PMID:35978866].
- Epigenetic programmes in HCC (promoter methylation, chromatin regulators) were not retrieved in this run; recalled, unretrieved [X]. Slot stays at prior descriptive level for drivers only.
- Virus-specific mechanisms (HBV integration, HCV-driven inflammation) are recalled, unretrieved [X].

## 3. Established exposures

| Exposure | Retrieved effect | Source | Note |
|---|---|---|---|
| Chronic HBV infection | 12.5-fold HCC risk | PMID:39834076 | umbrella review of 175 meta-analyses; risk moderated by antiviral treatment and virological response, higher with higher HBsAg, anti-HBc positivity and co-infection |
| Chronic HCV infection | 11.2-fold | PMID:39834076 | same |
| Smoking, obesity, NAFLD, diabetes, low platelets, raised liver enzymes, liver fluke | increase risk (direction from abstract; fold changes not read) | PMID:39834076 | 31 of 101 factors reached evidence classes I to III |
| Heavy alcohol | increases risk; much more frequent in cirrhotic HCC (17.5 %) than non-cirrhotic (4.7 %) in India; harmful drinking OR 3.47 (2.39-5.05) for cirrhotic HCC | PMID:36940070, PMID:39834076 | |
| Coffee, healthy diet, bariatric surgery | lower risk (direction only) | PMID:39834076 | observational |
| Metformin, GLP-1 receptor agonists, aspirin, statins, SSRIs | associated with lower risk; proton-pump inhibitors with higher risk | PMID:39834076 | authors state further research is needed; confounding by indication is likely [X] |
| Male sex, older age, blood group non-O | male and older higher; group O lower | PMID:39834076 | |

Attributable fractions: not retrieved as population fractions. Etiologic shares are available for one country: in the Indian series NAFLD was the most common etiology (35.5 %), then HBV, HCV and harmful alcohol; among non-cirrhotic HCC NAFLD was 48.2 % vs 30.6 % in cirrhotic [L, PMID:36940070; hospital-based, not population attributable].

## 4. Age, sex, stage, geography

- Aged, male and Asian populations have the highest risk. Asia reported 72.5 % of the world's liver cancer cases in 2020. HBV and HCV remain leading causes with a slight decline in most Asian countries, which the review attributes to newborn HBV vaccination, prevention of HCV transmission and treatment; metabolic causes (obesity, NAFLD, metabolic syndrome) are rising [L, PMID:35319165; review].
- India series: mean age 58.2 years, 84.3 % male, diabetes in 39.5 % [L, PMID:36940070].
- Stage structure: not retrieved. The Barcelona-type staging and the link between surveillance and stage are recalled, unretrieved [X].

## 5. Subtypes that behave differently

| Subtype | Behaviour | Source |
|---|---|---|
| Cirrhotic HCC | more alcohol-related; age over 60 and male sex associated | PMID:36940070 |
| Non-cirrhotic HCC | more NAFLD and diabetes-related (diabetes 50.5 % vs 35.2 %) | PMID:36940070 |
| Molecular groups (TERT, CTNNB1, TP53 related) | correlate with morphology; no agreed classification | PMID:35978866 |

## 6. Mapping to layer-1 parameters

| Parameter | Proposed reading for liver | What is assumption |
|---|---|---|
| r (initiation) | rate per hepatocyte of acquiring a driver state (TERT promoter, CTNNB1, TP53); raised by inflammatory turnover | that turnover scales r linearly; no retrieved estimate |
| g (net growth) | net expansion of dysplastic nodules; strongly modulated by fibrosis stage and by metabolic state | the whole mapping of cirrhosis to g, and that cirrhosis acts on g rather than on the number of at-risk cells |
| rho (conversion) | dysplastic nodule to carcinoma | single-rate conversion [X] |
| clearance | immune surveillance, antiviral suppression of inflammation | antiviral treatment lowers risk (PMID:39834076) but whether through r, g or clearance is untested |
| lag | nodule to clinical diagnosis; shortened by surveillance | lag is set by surveillance programme, not by biology alone [X] |

The model needs a state variable for fibrosis stage; the layer-1 core does not have one. This is the main structural gap for liver and is a request to layer 1 (slot l1_microenvironment_ageing).

## 7. Repository material

- No liver fit. program/CLAIMS.psv holds pan-cancer blood-marker results (C-056 on gamma-glutamyl transferase and later cancer death, C-058 on a 32-marker panel); they are all-cancer outcomes, not HCC, and are not used here.
- cellmodel/tissues.json has no liver entry. docs/MODELE-BIOLOGIQUE.md gives the reference model.

## 8. Data that would fill the slot

1. Registry incidence by age and sex, split by etiology where recorded.
2. Cohorts of cirrhosis with repeated fibrosis staging and incident HCC.
3. Population attributable fractions for HBV, HCV, alcohol and metabolic disease by country.
4. Sequencing of dysplastic nodules and HCC for the order of driver events.

## 9. What would refute the mapping

- Age-incidence in cirrhosis cohorts that is flat or falls with age (a rising clonal-expansion curve would not fit).
- Antiviral-treated HBV cohorts whose risk falls immediately rather than gradually, which would point to clearance or to a reversible promoter rather than to r.
- Non-cirrhotic NAFLD HCC fitting the same g as cirrhotic HCC (then fibrosis is not the main driver of g).

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 36940070 | 10.1007/s12072-023-10498-w | Indian etiologic series; abstract only | L |
| 35978866 | 10.3748/wjg.v28.i25.2854 | molecular review; abstract only | L |
| 39834076 | 10.1080/07853890.2025.2455539 | umbrella review; abstract only | L |
| 35319165 | 10.1111/liv.15251 | Asia epidemiology review; abstract only | L |
