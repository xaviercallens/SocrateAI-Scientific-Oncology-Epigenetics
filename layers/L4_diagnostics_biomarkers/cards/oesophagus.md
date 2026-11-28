Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Oesophagus: diagnostics and biomarkers card, layer 4

Slot: l4_oesophagus. Entry format follows l4_ontology.

## 1. Modalities and markers

| Entry | Method | Intended use | Retrieved performance | Limits | Tier |
|---|---|---|---|---|---|
| Upper endoscopy with biopsy | direct visualisation, histology | diagnosis of Barrett's oesophagus, dysplasia, superficial squamous cancer | not a single accuracy figure; see AI-assisted trial below | operator dependent; lesions with subtle features may be missed | L, PMID:37952555 |
| AI-assisted endoscopy for squamous lesions | AI system on white-light and non-magnified narrow-band imaging; tandem randomised trial, 12 hospitals in China, 11,715 analysed patients | reduce missed superficial ESCC and precancerous lesions | per-lesion miss rate 1.7 % (2 of 118) with AI first vs 6.7 % (6 of 90) routine first, RR 0.25 (0.06-1.08), p = 0.079; per patient 1.9 % vs 5.1 %, RR 0.37 (0.08-1.71), p = 0.40; bleeding after biopsy 0.2 % in both arms | primary outcome not statistically significant; authors state the effect ranged from substantial benefit to neutral or small harm | L, PMID:37952555 |
| Cytosponge with TFF3 | swallowed sponge, trefoil factor 3 staining of cells | detection of BE in primary care patients with long-term acid suppression | randomised cluster trial (BEST3) designed: about 120 practices, age 50 or over, at least 6 months of acid suppressants; primary outcome histologically confirmed BE within 12 months; earlier studies called it safe, accurate and acceptable | only the protocol was retrieved; no result figures here | L (design), X (results), PMID:30075763 |
| Dysplasia grading in Barrett's oesophagus | histology on surveillance biopsies | risk stratification | indefinite dysplasia progresses at about the rate of low-grade dysplasia | inter-observer variability [X] | L, PMID:31421077 |

## 2. Where the targets are

More than 90 % of EAC patients lack a previous BE diagnosis, so detection of BE by reflux-symptom enrichment misses most cancers [L, PMID:40040340]. Weekly reflux symptoms carry OR 3.56 for BE, which supports using symptoms to enrich a test population but not as a detection tool.

## 3. False positives, overdiagnosis and harms

- Surveillance finds BE and low-risk dysplasia that rarely progress (EAC 0.6 per 100 person-years in BE-IND), so overdiagnosis and repeated endoscopy are real trade-offs; not quantified in the retrieved abstracts [L, PMID:31421077].
- Endoscopic biopsy bleeding was 0.2 % in both arms of the AI trial [L, PMID:37952555].
- A positive Cytosponge result leads to endoscopy; the false-positive burden is not in the retrieved protocol.

## 4. Emerging liquid-biopsy approaches

None retrieved for oesophageal cancer. Methylation markers on cell-collection devices and blood cfDNA are recalled, unretrieved [X]. Slot l4_liquid_biopsy_cfdna stays EMPTY.

## 5. Data needed

BEST3 results and longer follow-up; randomised or registry trials of endoscopic screening for ESCC in high-incidence regions with mortality outcome; paired non-endoscopic sample and endoscopy in a screening population.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 37952555 | 10.1016/S2468-1253(23)00276-5 | tandem randomised AI trial; abstract only | L |
| 30075763 | 10.1186/s12885-018-4664-3 | BEST3 protocol; abstract only | L |
| 31421077 | 10.1016/j.gie.2019.07.037 | BE-IND progression; abstract only | L |
| 40040340 | 10.1002/cnr2.70168 | risk factors meta-analysis; abstract only | L |
