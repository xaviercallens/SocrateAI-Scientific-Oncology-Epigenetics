Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Stomach: diagnostics and biomarkers card, layer 4

Slot: l4_stomach. Entry format follows l4_ontology.

## 1. Established position

- No randomised trial has compared endoscopic screening with no screening on an intention-to-screen basis; population evidence is incomplete [L, PMID:37731836].
- The American College of Gastroenterology finds insufficient evidence to recommend upper endoscopic screening in US populations deemed high risk. Its wording, reported here as source text and not as an effect size, covers surveillance endoscopy for individuals it classes as at high risk of progression of premalignant conditions (an interval of typically about 3 years, individualised intervals possible), high-quality and image-enhanced endoscopy, and H. pylori testing with confirmation of eradication in individuals with premalignant conditions. It is a consensus guideline; the abstract gives no trial or patient count and calls the US evidence limited [L, abstract only, PMID:40072510].

## 2. Modalities and markers

| Entry | Method | Intended use | Retrieved performance | Limits | Tier |
|---|---|---|---|---|---|
| Upper endoscopy with biopsy | direct visualisation, histology | screening or surveillance, diagnosis | pooled RR 0.58 for gastric cancer death with endoscopy screening vs none (rapid review of observational data); number needed to screen to prevent one death 2,522 to 91,575 across 184 countries at 20 % screened | observational basis, selection bias; effect depends on baseline mortality | L, PMID:37731836 |
| Image-enhanced endoscopy | enhanced imaging at endoscopy | diagnosis and surveillance of premalignant lesions | quality emphasised by guideline; no accuracy figure read | operator dependent | L, PMID:40072510 |
| H. pylori testing | non-invasive tests or biopsy | identify infection for eradication | no accuracy figure retrieved | | L (role), X (accuracy), PMID:40072510 |
| Histology of premalignant conditions | atrophy, metaplasia, dysplasia reporting | risk stratification for surveillance | criteria standardised in the guideline | inter-observer variation [X] | L, PMID:40072510 |
| Tumour molecular testing | EBV status, microsatellite instability, HER2 and others | subtype assignment for research and therapy choice | four molecular subtypes defined on 295 tumours | not a detection test | L, PMID:25079317 |
| Multimodal recurrence model (clinical, radiomic, pathomic) | post-operative, 1,580 patients, six Chinese centres | prognosis after surgery, not detection | AUC 0.884 to 0.889 in external validations | different task; retrospective plus a prospective validation per abstract | L, PMID:40944934 |

## 3. False positives, overdiagnosis and harms

- Population endoscopy has high numbers needed to screen where baseline mortality is low [L, PMID:37731836].
- Bleeding after endoscopic submucosal dissection for early gastric cancer is a measurable harm: in a Japanese derivation cohort of 8,291 patients, post-procedure bleeding rates were 2.8 %, 6.1 %, 11.4 % and 29.7 % in the low, intermediate, high and very high score groups, with external c-statistic 0.70 and calibration slope 1.01 [L, PMID:32499390; retrospective].
- Overdiagnosis of early cancers and low-grade lesions: not quantified in the retrieved abstracts.

## 4. Emerging liquid-biopsy approaches

None retrieved for gastric cancer detection. Circulating tumour DNA and methylation panels are recalled, unretrieved [X]. No slot claims a status above EMPTY for them.

## 5. Data needed

Cohorts with H. pylori status, serology (pepsinogen) and endoscopic grade at baseline and incident cancer; randomised or cluster-randomised screening trials; paired biopsy and blood samples.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 37731836 | 10.1002/deo2.296 | population effectiveness of endoscopy screening; abstract only | L |
| 40072510 | 10.14309/ajg.0000000000003350 | ACG guideline; abstract only | L |
| 25079317 | 10.1038/nature13480 | TCGA; abstract only | L |
| 40944934 | 10.1002/advs.202508190 | recurrence multimodal model; abstract only | L |
| 32499390 | 10.1136/gutjnl-2019-319926 | BEST-J bleeding score; abstract only | L |
