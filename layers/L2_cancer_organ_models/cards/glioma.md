Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: glioma (adult diffuse gliomas, with the wider brain-tumour registry for context)

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository for glioma. Tiers: [L] cited and retrieved in this run, [X] unverified or recalled and unretrieved, [C] computed. Every figure below was read from a PubMed abstract, never from a full text.

## 1. Cell of origin and organ
- Gliomas are tumours of the glial lineage of the brain; the 2021 WHO classification of central nervous system tumours makes molecular diagnostics central and adds types defined by DNA methylome profiling [L, PMID:34185076, abstract only].
- Adult diffuse gliomas in the 2021 scheme, as listed in a prospective study: IDH-mutant astrocytoma, IDH-mutant oligodendroglioma, IDH-wildtype glioblastoma [L, PMID:39978637, abstract only].
- The exact glial cell of origin for each type (neural stem cell, oligodendrocyte precursor, astrocyte): recalled, unretrieved [X]; not used in the mapping below.

## 2. Drivers and epigenetic programmes (generic)
- A single gene, IDH1, when mutated, establishes the glioma CpG island methylator phenotype (G-CIMP) by remodelling the methylome; mutant IDH1 in human astrocytes alters histone marks and induces genome-wide DNA hypermethylation; G-CIMP-positive gliomas are linked to improved survival [L, PMID:22343889, abstract only].
- Genes screened in a glioma CSF study: IDH1, IDH2, ATRX, TP53, PTEN, PIK3CA, EGFR, BRAF; in cerebrospinal fluid ctDNA, EGFR (42%), PTEN (37%), TP53 (32%), IDH1 (26%), PIK3CA (21%) were the most frequently mutated genes among 19 positive samples [L, PMID:39978637, abstract only].
- 1p/19q codeletion, TERT promoter, CDKN2A/B, MGMT promoter methylation: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Ionising radiation | listed as an established aetiological factor, no size given | [L] PMID:35029050 (background sentence of an abstract); size recalled, unretrieved [X] |
| Asthma and allergy | listed as an inverse relationship, no size given | [L] PMID:35029050 (same sentence) |
| Germline variants | genome-wide polygenic scores explain a few percent of variance (R2 2.82% for glioblastoma in the best score) | [L] PMID:38916140, abstract only |
| Long-term mobile phone use (10 years or more) | OR 1.44 (95% CI 1.08-1.91), 11 studies, authors call evidence poor in quality and quantity | [L] PMID:28472042, abstract only |
| Mobile phone use, ever or regular, versus none | mRR 1.01 (95% CI 0.89-1.13) for glioma in a GRADE-based systematic review of 63 articles | [L] PMID:39241333, abstract only |
| Pre-diagnostic plasma proteins | sTNFR2 OR 1.72 (1.01-2.93), sIL-2Ra 1.48 (1.01-2.16), sIL-6R 1.90 (1.14-3.17); 133 cases, nested case-control, Northern Sweden | [L] PMID:35029050, abstract only |

No population attributable fraction for glioma was retrieved. The two mobile-phone sources disagree; the second is the more recent and graded, and neither is a basis for an attributable fraction.

## 4. Age and sex pattern, stage structure
- United States, 2017-2021: all primary malignant and non-malignant brain and CNS tumours 25.34 per 100,000 (malignant 6.89, non-malignant 18.46); higher in females overall (28.77 vs 21.78) because of meningioma; gliomas 22.9% of all tumours; glioblastoma 13.9% of all tumours and 51.5% of malignant ones; glioblastoma more common in males; ages 0-19: 6.02 per 100,000; 5-year relative survival 35.7% for malignant tumours; average 17,411 deaths per year [L, PMID:39371035, abstract only].
- The 2016-2020 edition reports the same structure with malignant rate 6.94 [L, PMID:37793125, abstract only].
- Age-specific rates by single year of age and by molecular type: not retrieved. This is the data request below.
- Gliomas are graded and typed molecularly rather than staged by TNM; the WHO grading rules were not read in this run [X].

## 5. Subtypes that behave differently
IDH-mutant (G-CIMP, better survival) versus IDH-wildtype glioblastoma [L, PMID:22343889, PMID:39978637]. Polygenic scores predict glioblastoma and non-glioblastoma gliomas with different strengths, and IDH-wildtype tumours differ in absolute lifetime risk from all glioma in the published scenario [L, PMID:38916140]. A single fitted curve for "glioma" would mix populations; the model must be fitted per molecular type.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate at which a glial progenitor acquires the founding alteration (IDH1 mutation in IDH-mutant lines) | ASSUMPTION [X]; no age-incidence fit exists |
| g (net growth) | net growth of the initiated glial clone before it is clinically visible | ASSUMPTION [X]; no direct clone-growth measurement for glioma |
| rho (conversion) | progression from lower-grade to higher-grade disease, notably IDH-mutant to secondary high-grade | ASSUMPTION [X]; recalled, unretrieved |
| clearance | immune clearance; the brain is a restricted immune site; immune proteins before diagnosis differ in cases [L, PMID:35029050] | ASSUMPTION; see l1_immune_layer |
| lag | time from initiation to diagnosis | ASSUMPTION [X]; the 2-stage model tolerates a lag parameter but none is fitted |

Rare tumour (malignant rate about 7 per 100,000): any fit has wide intervals and needs registry data pooled over years.

## 7. Repository material
- No glioma fit, test or doc. The generic core is `cellmodel/clonal_expansion.py` and `program/MODEL.md`; the tissue table `cellmodel/tissues.json` has no glioma entry.
- Immune reading: `docs/IMMUNITE-FACTEURS.md`. Epigenetic layer: `docs/MODELE-BIOLOGIQUE.md`.

## 8. What would fill the slot
Registry counts by single year of age, sex and molecular type (IDH status at least); molecular typing since 2021 is recent, so older series are mixed. A pre-registered fit of r and g per type with the same tolerance rule as the colorectal slot.

## 9. What would refute the mapping
- Separate parameter sets for IDH-mutant and IDH-wildtype curves fit no better than one shared set on held-out ages: the molecular split adds nothing at the level of incidence.
- The age curve of glioblastoma is not reproduced by any (r, g) with the lag in a plausible range: the two-stage reading fails for this organ.
- A strong inverse allergy effect that cannot be carried by the clearance term without contradicting the growth reading: needs the l1_immune_layer separability test.

## 10. Open requests
`next_data_request`: age-, sex- and molecular-type-specific glioma incidence; cohorts with pre-diagnostic blood and later glioma.
