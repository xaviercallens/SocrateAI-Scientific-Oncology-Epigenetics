Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: non-melanoma skin cancer (basal cell and squamous cell carcinoma)

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Keratinocyte carcinomas: basal cell carcinoma (BCC) and cutaneous squamous cell carcinoma (cSCC) of the epidermis, caused principally by ultraviolet (UV) radiation [L, PMID:26488693, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- UV-induced DNA damage and its repair are central; a UK Biobank analysis (BCC n=17,221; cSCC n=2,331; controls n=448,164) found 11 SNPs in DNA repair genes associated with BCC and 201 SNP-environment interactions across 90 genes (FDR q<0.05), with FANCA variants interacting with sunlamp use and childhood sunburn [L, PMID:37642678, abstract only; association study]. Epigenetic programmes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Ultraviolet radiation | principal cause | [L] PMID:26488693 (abstract only) |
| Sunlamp use, childhood sunburn | exposures interacting with FANCA alleles | [L] PMID:37642678 |
| Skin and hair colour | darker skin (RR 0.01-0.65) and hair (RR 0.27-0.63) protective | [L] PMID:37642678 |
| Immunosuppression (organ transplant) | higher incidence of and mortality from skin cancer | [L] PMID:36856616 |
| Attributable fraction | not retrieved | none |

## 4. Age and sex pattern, stage structure
- Large fraction of cases in older age; BCC cases far outnumber cSCC in the UK Biobank cohort (17,221 vs 2,331) [L, PMID:37642678]. Registry capture of keratinocyte carcinoma is incomplete in many registries; the repository slot already notes this. Stage structure: not retrieved.

## 5. Subtypes that behave differently
BCC versus cSCC (cSCC carries more metastatic potential, recalled, unretrieved [X]); transplant recipients as a distinct high-risk stratum [L, PMID:36856616].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation proportional to cumulative UV dose and repair capacity (genotype-dependent) | ASSUMPTION; dose-response shape not retrieved |
| g (net growth) | net growth; tumours grow slowly and are removed when found, so detected incidence is conditional on surveillance | ASSUMPTION |
| rho (conversion) | clone to clinically detected tumour; detection depends on skin examination | ASSUMPTION |
| clearance | immune surveillance; transplant recipients have raised rates, consistent with a clearance term | see l1_immune_layer |
| lag | years to decades from UV exposure; recalled, unretrieved [X] | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Complete registry or health-system counts of first and subsequent tumours by type, age, sex and skin type; UV dose proxies.

## 8. What would refute the mapping
- If tumour counts in transplant recipients under strong immunosuppression do not exceed those of matched immunocompetent people, a clearance term is not needed.
- A model based on first tumours alone is refuted if multiple tumours per person dominate burden; counting rules must be set first.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:37642678, 26488693, 36856616. All abstract-only reading. 
