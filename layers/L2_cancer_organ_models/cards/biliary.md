Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: biliary tract cancer (gallbladder and cholangiocarcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Biliary tract cancers include intrahepatic, perihilar and distal cholangiocarcinoma and gallbladder cancer; they differ in epidemiology, presentation, natural history, treatment response and prognosis [L, PMID:33516341, 38902180, abstracts only].

## 2. Drivers and epigenetic programmes (generic)
- Distinct molecular subgroups exist: IDH1 mutations and FGFR2 fusions in intrahepatic cholangiocarcinoma [L, PMID:33516341, abstract only]. In a small ctDNA series the commonest mutated genes were ARID1A, PBRM1, MTOR and FGFR3 (30% each, 10 samples) [L, PMID:34070951, abstract only; tiny sample]. Epigenetic programmes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Excess body weight | listed among 13 cancer sites with convincing evidence, including gallbladder cancer; global population attributable fraction of obesity-related cancers 11.9% in men and 13.1% in women (all sites together) | [L] PMID:30445141 (review abstract only) |
| Other causes (liver flukes, gallstones, primary sclerosing cholangitis, chronic biliary inflammation) | the Lancet seminar covers causes but the abstract gives none; recalled, unretrieved | [X] |
| Attributable fractions for biliary cancer alone | none retrieved | none |

## 4. Age and sex pattern, stage structure
- Low incidence in most high-income countries, a major health problem in endemic areas; intrahepatic cholangiocarcinoma incidence is rising globally; most patients present with locally advanced or metastatic disease [L, PMID:33516341, abstract only]. Age and sex curves: not retrieved.

## 5. Subtypes that behave differently
Intrahepatic, perihilar and distal cholangiocarcinoma and gallbladder cancer have distinct profiles; trials have pooled them out of necessity [L, PMID:33516341, 38902180].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of initiation in biliary epithelium under chronic inflammation or irritation | ASSUMPTION; the inflammatory mechanism is [X], not retrieved |
| g (net growth) | net growth of an initiated clone; not identifiable without incidence by site | ASSUMPTION |
| rho (conversion) | clone to clinical diagnosis; symptoms are vague and late, so rho is dominated by late presentation | ASSUMPTION; late diagnosis is [L, PMID:42522832] |
| clearance | not sourced | see l1_immune_layer |
| lag | years of chronic inflammation to cancer; not sourced | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by anatomical subsite, age, sex and region; exposure prevalence (flukes, gallstones, cholangitis); stage at diagnosis.

## 8. What would refute the mapping
- If incidence by subsite shows no relationship to regional exposure prevalence, an exposure-driven r is refuted.
- If rising intrahepatic incidence is explained by coding changes (reclassification from liver or unknown primary), an increase in r is not needed; subsite coding must be audited first.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:33516341, 38902180, 42522832, 34070951, 30445141. All abstract-only reading. 
