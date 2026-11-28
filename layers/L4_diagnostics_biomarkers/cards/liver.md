Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Liver (HCC): diagnostics and biomarkers card, layer 4

Slot: l4_liver. Entry format follows l4_ontology.

## 1. Setting

Surveillance applies to people with cirrhosis (and some with chronic hepatitis B). The retrieved evidence concerns patients with cirrhosis [L, PMID:29425931, PMID:35945907].

## 2. Modalities and markers

| Entry | Method | Intended use | Retrieved performance | Limits | Tier |
|---|---|---|---|---|---|
| Ultrasound alone | abdominal ultrasound | surveillance in cirrhosis | sensitivity 84 % (76-92) for any-stage HCC but 47 % (33-61) for early-stage; network meta-analysis: early-stage 51.6 % (43.3-60.5) | operator and body-habitus dependent [X]; low early sensitivity | L, PMID:29425931, PMID:35945907 |
| Ultrasound plus AFP | ultrasound with serum alpha-fetoprotein | surveillance | early-stage sensitivity 63 % (48-75) vs 45 % (30-62) without AFP; network meta-analysis 74.1 % (62.6-82.4); specificity falls (87.9 % to 83.9 %) | more false positives; RR for specificity 1.08 favouring ultrasound alone | L, PMID:29425931, PMID:35945907 |
| CT or MRI | cross-sectional imaging | surveillance | sensitivity 84 % (70-92) in only 4 studies | few studies; radiation, cost, contrast [X] | L, PMID:29425931 |
| Multitarget HCC blood test (mt-HBT) | blood panel | surveillance alternative | at 90 % specificity, higher early-stage sensitivity than ultrasound alone (difference 18.2 %, interval 0.2 to 37.7 %), similar to ultrasound plus AFP (-3.3 %, -22.3 to 17.4) | performance taken from one clinical validation study and placed into a network model; authors include employees of the test's developer | L, PMID:35945907 |
| Tumour molecular testing | sequencing of TERT, CTNNB1, TP53 | research stratification | most frequently altered genes in HCC; no univocal classification | not a detection test | L, PMID:35978866 |

## 3. False positives and harms

- Adding AFP to ultrasound raised early-stage sensitivity and lowered specificity, so more people are recalled for further imaging [L, PMID:29425931, PMID:35945907].
- Harms of recall (extra imaging, biopsy, anxiety) and overdiagnosis of indolent nodules are not quantified in the retrieved abstracts.

## 4. Emerging liquid-biopsy approaches

Blood panels that combine markers (mt-HBT above) have a clinical validation and a network comparison, not a randomised outcome trial in the retrieved abstracts. cfDNA methylation and fragmentomics for HCC: recalled, unretrieved [X]. Slot l4_liquid_biopsy_cfdna stays EMPTY.

## 5. Data needed

Prospective surveillance cohorts in cirrhosis and in chronic hepatitis B with banked serial blood, paired imaging, and pathology; stage at detection and mortality as endpoints; separation of HBV, HCV, alcohol and metabolic etiologies.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 29425931 | 10.1053/j.gastro.2018.01.064 | surveillance meta-analysis; abstract only | L |
| 35945907 | 10.1002/hep4.2045 | network meta-analysis with blood test; abstract only | L |
| 35978866 | 10.3748/wjg.v28.i25.2854 | molecular review; abstract only | L |
