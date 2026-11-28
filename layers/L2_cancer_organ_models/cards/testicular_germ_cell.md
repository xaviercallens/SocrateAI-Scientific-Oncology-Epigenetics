Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: testicular germ cell tumour

Status target: PRIOR (sources retrieved, abstract-only). No repository fit exists for this entity; the layer 1 core is described in layers/L1_general_biology/ONTOLOGY.md and docs/MODELE-BIOLOGIQUE.md. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## 1. Cell of origin and organ
- Germ cell tumours (GCTs) are 90-95% of testicular cancers and are classed as seminoma or non-seminomatous GCT (NSGCT) by embryonic origin and differentiation path [L, PMID:39899286, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- miRNA-371a-3p, an embryonic stem-cell associated microRNA, is specifically expressed in TGCTs and detectable in blood [L, PMID:39576421, review abstract only]. Mutation and methylation programmes: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Statement | Tier and source |
|---|---|---|
| Cryptorchidism, family history, gonadal dysgenesis, infertility, Klinefelter syndrome | listed risk factors | [L] PMID:39899286 |
| Cannabis use | current use OR 1.62 (95% CI 1.13-2.31, two studies); use for 10 years or more OR 1.68 (1.19-2.36, three studies); NSGCT OR 1.71 (1.12-2.60, two studies); 5 studies in total, 3 case-control and 2 cohort | [L] PMID:41188200 (meta-analysis abstract only; observational, confounding possible) |
| Attributable fractions | none retrieved | none |

## 4. Age and sex pattern, stage structure
- Most common solid malignancy in US males aged 15 to 40 years, about 10,000 cases per year; mean age at diagnosis 33 years [L, PMID:39899286]. Stage at diagnosis: stage I 70-75%, stage II 20%, stage III 10%; 5-year survival 99%, 92% and 85% [L, PMID:39899286, abstract only].

## 5. Subtypes that behave differently
Seminoma versus NSGCT; treatment and risk classification follow histology and stage [L, PMID:39899286].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | initiation in primordial germ cells in utero or early life, then a long latent phase to puberty-onset growth | ASSUMPTION; the in-utero origin is recalled, unretrieved [X] |
| g (net growth) | net growth of the initiated clone after puberty; incidence peaks at 15-40 years so the age curve is not a late-life two-stage shape | ASSUMPTION; a model fitted to adult SEER age 30-85 does not cover this range |
| rho (conversion) | clone to palpable mass; mass is the common presenting symptom [L, PMID:39899286] | ASSUMPTION |
| clearance | not sourced | see l1_immune_layer |
| lag | long: from early-life exposure or malformation to young-adult cancer | ASSUMPTION unless stated |

Every row marked ASSUMPTION is a hypothesis for the owner to test, not a result.

## 7. Data that would fill the slot
Registry incidence by single year of age 10-60, histology and birth cohort; cryptorchidism and family history linkage.

## 8. What would refute the mapping
- If a two-stage model with adult-onset parameters reproduces the 15-40 age peak without an early-life initiation term, the early-life reading is not required.
- If cannabis OR falls to 1 after adjustment in larger cohorts, an exposure-modified r is refuted.

## 9. Repository links
No fit or document for this entity in the repository (checked: program/CLAIMS.psv holds no row for it). General: docs/MODELE-BIOLOGIQUE.md, program/MODEL.md, layers/L1_general_biology/ONTOLOGY.md.

## 10. Sources retrieved in this run
PMID:39899286, 41188200, 39576421. All abstract-only reading. 
