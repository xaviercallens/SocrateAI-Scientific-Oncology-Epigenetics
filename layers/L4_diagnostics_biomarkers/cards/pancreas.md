Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Pancreas: diagnostics and biomarkers card, layer 4

Slot: l4_pancreas. Entry format follows l4_ontology: analyte, matrix, method, performance, intended use, evidence tier.

## 1. Established position

The cited sources state that population screening for PDAC is not recommended and that surveillance of selected high-risk individuals (familial or germline predisposition, high-risk IPMN) belongs in a research setting with multidisciplinary teams; this is reported wording of a consensus statement, with no trial behind it [L, PMID:38959011 introduction, PMID:31672839, PMID:40187844].

## 2. Modalities and markers

| Entry | Matrix / method | Intended use | Reported performance (retrieved) | Limits | Tier |
|---|---|---|---|---|---|
| Endoscopic ultrasound and MRI/MRCP | imaging; the consensus text gives an annual interval when no concerning lesion is present (reported wording, consensus, not a trial result) | surveillance of high-risk individuals to find high-grade precursors and T1N0M0 cancer | no sensitivity figure in the retrieved abstract; modalities preferred by consensus, no agreement on how to alternate them | expertise-dependent; disagreement on hereditary pancreatitis and on indeterminate lesions | L, PMID:31672839 |
| CA19-9 alone | serum glycoprotein | adjunct for diagnosis | pooled sensitivity 72 % (71-73), specificity 86 % (85-86), AUC 0.847 (79 studies, 20,991 participants) | not an early-detection test; performance varies with the control group (best vs healthy controls); one review calls it inaccurate and poor against benign controls | L, PMID:35913776, PMID:36969742 |
| Multi-biomarker blood panels | serum or plasma, panels with or without CA19-9 | diagnosis research | pooled AUC 0.898 (0.88-0.91) for panels vs 0.803 (0.78-0.83) for single markers; TIMP-1, CEA and CA125 flagged as promising | mostly case-control designs with symptomatic or diagnosed cases (not stated in abstract, to be checked) [X]; high risk of spectrum bias | L, PMID:36969742 |
| Circulating tumour DNA, miRNA, exosomes | blood | early-stage detection research | review states improved diagnostic accuracy in early-stage disease; no figures read | no prospective screening validation retrieved | L (claim of review), X (performance), PMID:40722803 |
| AI on prediagnostic CT and on health records | imaging, EHR | risk enrichment | see the layer-5 card | not a diagnostic test | L, PMID:40722803 |

## 3. False positives, overdiagnosis, harms

- Surveillance finds precursor lesions whose natural history is uncertain. The CAPS consensus states that benefits, risks and costs need further evaluation [L, PMID:31672839].
- In the surveillance cohort, smaller and lower-stage tumours and longer survival were seen (5-year survival 50 % vs 9 % in matched registry controls, n = 26), with adjustment for lead time stated by the authors; the design is non-randomised [L, PMID:38959011]. Harms of surveillance (procedures, surgery for lesions that would not have progressed) are not in the retrieved abstract.
- A CA19-9 threshold applied to a general population would yield many false positives given a 3 % share of all cancers and a specificity of 86 % [arithmetic on retrieved figures; the 3 % is from PMID:40722803; prevalence in an asymptomatic population is far lower, so the positive predictive value would be very low; no figure computed here].

## 4. Emerging liquid-biopsy approaches

Evidence status: reviews only; no prospective cohort with outcome retrieved. Slot l4_liquid_biopsy_cfdna stays EMPTY (layers/L4_diagnostics_biomarkers/manifest.json).

## 5. Data needed

Prospective cohorts of high-risk individuals with banked blood before diagnosis; paired imaging and blood; negative controls with benign pancreatic disease; pre-specified thresholds.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 35913776 | 10.1097/MEG.0000000000002415 | CA19-9 meta-analysis; abstract only | L |
| 36969742 | 10.1158/2767-9764.CRC-22-0190 | blood biomarker meta-analysis; abstract only | L |
| 31672839 | 10.1136/gutjnl-2019-319352 | CAPS consensus; abstract only | L |
| 38959011 | 10.1001/jamaoncol.2024.1930 | surveillance cohort; abstract only | L |
| 40187844 | 10.1016/S0140-6736(25)00261-2 | Lancet seminar; abstract only | L |
| 40722803 | 10.3390/biomedicines13071733 | early detection review; abstract only | L |
