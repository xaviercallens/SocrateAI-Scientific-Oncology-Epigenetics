Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: leukaemia (acute and chronic, myeloid and lymphoid)

Status target: PRIOR (sources retrieved, abstract-only). The repository holds a measurement of blood-clone growth (test E22) that is linked below; it is not a fit of any leukaemia incidence curve. Tiers: [L] retrieved in this run, [X] recalled and unretrieved, [C] computed in the repository. Figures come from abstracts only.

## 1. Cell of origin and organ
- Leukaemias arise in blood-forming tissue (bone marrow) from haematopoietic stem and progenitor cells (myeloid disease) or from lymphoid precursors and mature B cells (ALL, CLL). The International Consensus Classification of 2022 defines entities by integrating morphology, clinical and genomic data [L, PMID:35767897, abstract only].
- Clonal haematopoiesis is a premalignant state: expanded stem-cell clones carry the initiating mutations of blood cancers and predict their development [L, PMID:37931207, abstract only].
- Childhood acute lymphoblastic leukaemia: a natural history that is almost entirely clinically silent and already advanced at diagnosis, backtracked through identical twins and archived neonatal blood spots (t(12;21) ETV6-RUNX1 is the commonest translocation); cumulative risk about 1 in 2000 up to age 15 [L, PMID:28299660, abstract only].
- Chronic lymphocytic leukaemia is preceded in some cases by monoclonal B-cell lymphocytosis; the overall prevalence of this state is at least 100 times that of CLL, so it is not necessarily preleukaemic [L, PMID:21755252, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Roughly 80% of people with clonal haematopoiesis carry mutations in epigenetic regulators (DNMT3A, TET2, ASXL1), DNA-damage genes (PPM1D, TP53), JAK2 or spliceosome genes (SF3B1, SRSF2) [L, PMID:34298011, review abstract].
- The majority of variants in a 17,182-person exome study were in DNMT3A, TET2 and ASXL1 [L, PMID:25426837, abstract only]. This ties leukaemia directly to the epigenetic layer (`l1_epigenetic_state`).
- Therapy-related and germline predisposition drivers: recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Cigarette smoking, AML in adults | current smokers RR 1.40 (1.22-1.60), ever smokers RR 1.25 (1.15-1.36); 23 studies, 7,746 cases; dose trend RR 1.27, 1.36, 1.55, 1.77 for under 10, 10-20, 20-30, over 30 cigarettes per day | [L] PMID:24753145, abstract only |
| Benzene, chronic myeloid leukaemia | mRR 1.23 (0.93-1.63) overall; rises with study quality in the authors' analysis | [L] PMID:22729623, abstract only |
| Benzene, AML | classified as carcinogenic to humans on evidence from AML; quoted in an abstract on lung cancer | [L] PMID:39630531 (background sentence only) |
| Natural background radiation, childhood acute leukaemia | no association: IRR 0.99 (0.94-1.05) per 50 nSv/h gamma at birth, 6,059 cases in France | [L] PMID:33895630; also PMID:27483500 (9,056 cases) |
| Parental smoking, childhood ALL | paternal OR 1.15 (1.038-1.275); maternal smoking no association (OR 1.004) | [L] PMID:31305478, abstract only |
| Family history of haematological malignancy, adult ALL | OR 2.6 (1.22-5.54); 152 cases, exploratory | [L] PMID:25174033, abstract only |
| Clonal haematopoiesis | hazard ratio for haematological cancer 11.1 (3.9-32.6) | [L] PMID:25426837, abstract only |

No population attributable fraction for leukaemia was retrieved; one would need exposure prevalence per population.

## 4. Age and sex pattern, stage structure
- Clonal mutations in blood: 9.5% at ages 70-79, 11.7% at 80-89, 18.4% at 90-108, rare below 40 [L, PMID:25426837]. Risk of leukaemia 0.5-1.0% per year in clonal haematopoiesis [L, PMID:34298011].
- Global burden analyses show case numbers increasing for haematological malignancies while age-standardised death rates are stable or falling, with acute lymphoblastic leukaemia deaths falling markedly; trends differ by sex and age [L, PMID:40676693, abstract only]. Males have higher incidence and mortality in the 2022 analysis of haematological cancers [L, PMID:41672942, abstract only].
- Leukaemias are not staged by tumour size. Risk is assigned by genetics and response: ELN 2022 gives a genetic risk classification and response criteria for AML [L, PMID:35797463]; in T-lineage ALL age, CNS involvement and measurable residual disease response are validated prognostic factors [L, PMID:39357057].

## 5. Subtypes that behave differently
AML, ALL (B and T), CLL and CML are different diseases with different age profiles: ALL peaks in childhood, AML and CLL in later life [X, recalled; the abstracts retrieved do not give the age curves]. One fit for "leukaemia" would be invalid; at minimum separate AML, ALL, CLL and CML.

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of acquiring a founding mutation (DNMT3A, TET2, ASXL1 and others) in a stem cell; prevalence of clonal haematopoiesis by age is a direct observable of r times growth | partly measurable; mapping ASSUMPTION |
| g (net growth) | net growth of the mutated clone; measured in the repository: median 0.069 per year (0.060-0.076) in one table and 0.040 (0.033-0.048) in another; by gene 0.04 to 0.10 per year | measured for visible clones [C], see below; relation to leukaemia incidence is ASSUMPTION |
| rho (conversion) | conversion of a clonal state to overt leukaemia: 0.5-1.0% per year in clonal haematopoiesis [L, PMID:34298011]; 1-2% per year for high-count monoclonal B-cell lymphocytosis to CLL needing therapy [L, PMID:30268574] | a per-year rate read from abstracts; constant-rate assumption [X] |
| clearance | immune control of clones; not measured for leukaemia | ASSUMPTION; see l1_immune_layer |
| lag | prenatal initiation for childhood ALL [L, PMID:28299660]; decades for adult clonal states | ASSUMPTION |

## 7. Repository material (keep its tier)
- Blood-clone growth: test E22, ledger C-042 [C], `results/clone_growth_measured_log.txt`, `sim/clone_growth_measured.py`, tissue entries `blood_clones_sardinia` and `blood_clones_biobank` in `cellmodel/tissues.json`. Caveat recorded there: growth of visible clones, not the model g; clones that died out are not seen; no r or rho.
- Core model: `cellmodel/clonal_expansion.py`, `program/MODEL.md`; epigenetic reading `docs/MODELE-BIOLOGIQUE.md`.
- No leukaemia incidence fit exists.

## 8. What would fill the slot
Registry age-incidence by leukaemia type and sex; serial sequencing of blood with later registry-linked leukaemia to give r and rho (prevalence by age, growth by gene, conversion by gene and variant allele fraction).

## 9. What would refute the mapping
- Gene-specific growth rates measured in blood do not order the gene-specific leukaemia hazards (for example the fastest-growing clones are not the ones converting most).
- Clonal-haematopoiesis prevalence by age combined with a constant conversion rate cannot reproduce the AML age curve within tolerance.
- Childhood ALL requires a prenatal initiation term that a single two-stage adult model cannot supply: then the model needs a separate developmental module.
