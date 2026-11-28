Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Oesophagus (adenocarcinoma and squamous cell carcinoma): cancer-organ card, layer 2

Slot: l2_oesophagus. Target status of this card: PRIOR. No fit exists in this repository for oesophageal cancer. Two histologies with different causes are treated as two sub-slots (EAC and ESCC); the evidence retrieved is much stronger for EAC.

## 1. Cell of origin and organ

- Oesophageal adenocarcinoma (EAC) arises from Barrett's oesophagus (BE), the most widely established precursor: columnar intestinal metaplasia replacing squamous epithelium, linked to chronic acid reflux. More than 90 % of EAC patients have no earlier BE diagnosis [L, PMID:40040340].
- Oesophageal squamous cell carcinoma (ESCC) arises from squamous epithelium through precancerous lesions that endoscopy can detect [L, PMID:37952555]. Cell-level detail was not retrieved [X].

## 2. Drivers and epigenetic programmes

No retrieved source in this run describes driver genes or epigenetic programmes of EAC or ESCC. TP53 as a common early event in both and the squamous-versus-adenocarcinoma genomic split are recalled, unretrieved [X]. This is a gap; the slot cannot describe drivers at tier L.

## 3. Established exposures

| Exposure | Retrieved effect | Source |
|---|---|---|
| Reflux symptoms at least weekly | OR 3.56 (2.03-6.25) for Barrett's oesophagus | PMID:40040340 |
| Tobacco smoking | OR 1.41 (1.30-1.51) for BE; OR 2.15 (1.85-2.43) for EAC | PMID:40040340 |
| Alcohol | OR 1.37 (1.10-1.71) for BE | PMID:40040340 |
| Male sex | OR 1.36 (1.19-1.57) for BE | PMID:40040340 |
| Obesity (BMI above 30) | OR 1.23 (1.09-1.39) for BE | PMID:40040340 |
| ESCC risk factors (tobacco, alcohol, hot drinks, diet, opium in some regions) | not retrieved; one secondary digest mentions opium and hookah linked to reflux symptoms in an Iranian cohort | weak source, PMID:25120902 |

Population attributable fractions: not retrieved.

## 4. Age, sex, stage and progression

- BE detection rate in Chinese studies was 1.0 % at a mean age of 49 years, with a male-to-female ratio of 1.78, and oesophageal cancer incidence of 1.4 per 1,000 person-years in 1,283 followed cases; these figures come from a secondary digest of a 2013 meta-analysis [L, weak source, PMID:25120902].
- Progression from BE with indefinite dysplasia: HGD or EAC 1.5 per 100 person-years (95 % CI 1.0-2.0); EAC alone 0.6 per 100 person-years (0.1-1.1) over 4,520 person-years; EAC incidence higher in European than North American studies (0.9 % vs 0.1 %); substantial heterogeneity [L, PMID:31421077].
- Stage structure at diagnosis: not retrieved.

## 5. Subtypes that behave differently

| Subtype | Behaviour | Source |
|---|---|---|
| EAC | reflux, obesity, male sex and smoking pathway through BE | PMID:40040340 |
| ESCC | detected through endoscopy of squamous precancerous lesions; causes differ | PMID:37952555 |
| BE by dysplasia grade | indefinite dysplasia has progression risk similar to low-grade dysplasia | PMID:31421077 |

## 6. Mapping to layer-1 parameters

| Parameter | Proposed reading | What is assumption |
|---|---|---|
| r (initiation) | rate of metaplastic conversion (squamous to Barrett) and of acquiring drivers in it | treating BE formation and the first driver as one event; they are separate states [X] |
| g (net growth) | expansion of a Barrett clone; the measured progression rates (0.6 per 100 person-years to EAC) give an observable | that progression rate maps to rho rather than g |
| rho (conversion) | dysplasia to invasive cancer; BE-IND data give a rate for EAC | a constant rate across the dysplasia grades |
| clearance | immune and epithelial turnover; acid suppression may act here or on r | entirely hypothetical; the proton-pump inhibitor association (OR 0.47 for progression to HGD or EAC, PMID:33575855) is observational |
| lag | BE to EAC, years; detection by endoscopy | lag unretrieved |

Because BE is a visible and measurable intermediate state, EAC is the best candidate in this unit for a three-state layer-1 extension (normal, BE, cancer), which would use the observable progression rate for calibration.

## 7. Repository material

- No oesophageal fit; cellmodel/tissues.json has no oesophagus entry. docs/MODELE-BIOLOGIQUE.md gives the reference model; layers/L1_general_biology/manifest.json defines the parameters.

## 8. Data that would fill the slot

1. Registry incidence by age, sex and histology (EAC and ESCC separately).
2. BE prevalence by age and sex in a population sample; progression rates with person-years.
3. Exposure data for the ESCC belt regions.
4. Stage distribution by histology.

## 9. What would refute the mapping

- EAC incidence by age that does not follow a BE-mediated two-stage shape (a late rise with a fixed BE reservoir).
- Progression rates in BE that are constant in time since BE diagnosis in long cohorts (would argue against a growing clone).
- Reflux or smoking effects on EAC that disappear after adjustment for BE presence (the exposures would act only on BE formation, r).

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 40040340 | 10.1002/cnr2.70168 | BE and EAC risk factor meta-analysis; abstract only | L |
| 31421077 | 10.1016/j.gie.2019.07.037 | progression in BE with indefinite dysplasia; abstract only | L |
| 37952555 | 10.1016/S2468-1253(23)00276-5 | AI-assisted endoscopy trial in ESCC; abstract only | L |
| 33575855 | 10.1007/s00432-021-03544-3 | PPI and progression meta-analysis; abstract only | L |
| 25120902 | not in record | secondary digest, low weight; abstract only | L |
