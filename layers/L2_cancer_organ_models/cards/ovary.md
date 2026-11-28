Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: ovary (epithelial ovarian, tubal and peritoneal carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository. Tiers: [L] cited and retrieved, [X] unverified, [C] computed.

## 1. Cell of origin and organ
- Most high-grade serous ovarian carcinomas are now recognised to originate in the fimbrial end of the fallopian tube; this changed how cancers are coded (more coded as tubal), which probably explains part of the apparent decline of ovarian incidence in high-income countries [L, PMID:38548868, abstract only].
- Epithelial ovarian cancer has five clinically and genetically distinct histotypes that share several reproductive and hormonal risk factors, with differences [L, PMID:38548868, abstract only].
- The most common serous subtype carries TP53 mutations and spreads through the peritoneal cavity; survival is described as about 10% at 5 years at stage III/IV and above 90% at stage I [L, PMID:29490504, review abstract only].

## 2. Drivers and epigenetic programmes (generic)
- TP53 mutation in high-grade serous disease [L, PMID:29490504]. Homologous-recombination deficiency, BRCA1/2 and promoter methylation programmes are recalled, unretrieved [X]; no source retrieved for them in this run.

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Asbestos (ecological, Lombardy 2000-2018) | AF 5.5% of ovarian cancer deaths (95% CrI 3.7-7.8) | [L] PMID:38981677, abstract only; ecological, model based |
| Tubal ligation, oral contraceptive use, pregnancy, BMI (North Carolina case-control) | AFs computed by race; tubal ligation, OC use and obesity AFs "markedly higher" in African American women; small sample | [L] PMID:19605513, abstract only |
| Excess body weight, all sites | PAF 11.9% men, 13.1% women worldwide; ovarian listed among sites | [L] PMID:30445141, review abstract only |
| Overweight and obesity, ovarian | increased incidence in an umbrella review | [L] PMID:37139871 (title and abstract; endometrial and ovarian listed) |

## 4. Age and sex pattern, stage structure
- Female only; low-prevalence postmenopausal cancer [L, PMID:29490504]. Incidence falling in northern Europe and North America, rising in parts of eastern Europe and Asia [L, PMID:38548868].
- Over 50% diagnosed at advanced stage [L, PMID:37183782]. In UKCTOCS the multimodal arm had 39.2% higher stage I/II incidence and 10.2% lower stage III/IV incidence (CI -21.3 to 2.4) than no screening, without a significant mortality reduction [L, PMID:33991479].
- Age-specific rates for this repository: not retrieved. Data request below.

## 5. Subtypes that behave differently
High-grade serous (tubal origin, TP53) versus the other four histotypes: differences in risk factors and behaviour exist [L, PMID:38548868]. The model must be fitted per histotype or it mixes populations.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of transformation of fimbrial epithelium; possibly scaled by cumulative ovulatory or hormonal exposure | ASSUMPTION [X]; the ovulation-count link is recalled, unretrieved |
| g (net growth) | growth of a serous tubal intraepithelial clone before peritoneal spread | ASSUMPTION [X] |
| rho (conversion) | tubal precursor to invasive carcinoma | ASSUMPTION [X] |
| clearance | immune clearance of initiated clones | see l1_immune_layer; no ovary-specific data |
| lag | time from clone to clinical stage III/IV | ASSUMPTION; no data retrieved |
| Removal of the organ at risk | opportunistic salpingectomy, bilateral oophorectomy: a competing removal, not a rate change | structural; see L6 card |

Part of the mapping that rests on a source: tubal origin of most serous cases [L]. Everything numeric is assumption.

## 7. Data that would fill the slot
Registry incidence by age, histotype and stage (tubal and ovarian coded together); histotype-specific attributable fractions; STIC prevalence in surgical specimens by age; the UKCTOCS bioresource for pre-diagnostic markers (named in PMID:37183782).

## 8. What would refute the mapping
- If histotype-specific age-incidence curves share one shape after separating tubal-origin cases, a single-clone origin per histotype is not needed.
- If incidence after widespread salpingectomy falls much less than the roughly 80% risk reduction reported in the systematic review [L, PMID:37672283, abstract only], the fimbrial-origin reading is incomplete.
- If stage shift in a screened cohort does not appear while a fitted lag is short, the lag estimate is wrong.

## 9. Repository links
No fit or doc for ovary. Related general material: docs/MODELE-BIOLOGIQUE.md, layers/L1_general_biology/manifest.json. Colorectal reference fit: C-085 (tier C), not transferable.

## 10. Sources retrieved in this run
PMID:38548868, 29490504, 33991479, 37183782, 38981677, 19605513, 30445141, 37139871, 37672283. All abstract-only reading.
