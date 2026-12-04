# Loop D79 Facts — Single-Profile Same-Patient Paired Attribution (`n = 279` Human Patients in `pancan_hcmi_2025`) (`ext/D79`)

> **Status:** `not human-checked` — pure descriptive same-patient paired RNA-seq TPM retrieval on `pancan_hcmi_2025` (`1` deterministic `Matched Tumor Aliquot` vs `1` deterministic `Cancer Model Aliquot` per unique `patientId`, `279` exact pairs on the exact same sequencing pipeline; global BH-FDR across `119` paired Wilcoxon signed-rank tests). Directly resolves the independent reviewer's `D72` aliquot-mixing finding. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 0c2f68cf21cec450682bf028904b31421574a8cc`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `pancan_hcmi_2025` (`pancan_hcmi_2025_mrna_seq_tpm`, `SAMPLE_ANNOTATION`, `CANCER_TYPE`)
- `results/ext_d72_nqo1_selectivity_facts.md` (already merged on `main`, noting `SAMPLE_ANNOTATION` split between `Matched Tumor Aliquot` and `Cancer Model Aliquot`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Exact Same-Patient Pan-Cohort Paired Contrast (`n = 279` pairs, `log2(TPM+1)`, ranked from strongest TME/extrinsic drop to strongest pure-tumor enrichment):**
  - **`COL1A1` (`n=279` pairs):** `med_Tumor=8.1044` vs `med_Model=1.7317`, `Δ(T-M)=+6.0242`, `P(T>M)=91.0%`, `fidelity_rho=0.1382`, `q_BH=7.4599e-42`.
  - **`SPP1` (`n=279` pairs):** `med_Tumor=8.3102` vs `med_Model=0.337`, `Δ(T-M)=+5.4858`, `P(T>M)=94.3%`, `fidelity_rho=0.432`, `q_BH=1.238e-42`.
  - **`CXCL9` (`n=279` pairs):** `med_Tumor=3.047` vs `med_Model=0.0298`, `Δ(T-M)=+2.9166`, `P(T>M)=97.5%`, `fidelity_rho=0.0144`, `q_BH=8.5691e-45`.
  - **`FAP` (`n=279` pairs):** `med_Tumor=2.6041` vs `med_Model=0.057`, `Δ(T-M)=+2.1133`, `P(T>M)=89.6%`, `fidelity_rho=0.1071`, `q_BH=9.4681e-36`.
  - **`LOXL2` (`n=279` pairs):** `med_Tumor=4.0194` vs `med_Model=1.3132`, `Δ(T-M)=+2.0327`, `P(T>M)=80.7%`, `fidelity_rho=0.1462`, `q_BH=2.9618e-26`.
  - **`CD8A` (`n=279` pairs):** `med_Tumor=2.0602` vs `med_Model=0.3277`, `Δ(T-M)=+1.4614`, `P(T>M)=95.3%`, `fidelity_rho=0.1139`, `q_BH=2.2493e-43`.
  - **`TIGIT` (`n=279` pairs):** `med_Tumor=1.3172` vs `med_Model=0.126`, `Δ(T-M)=+1.1331`, `P(T>M)=92.1%`, `fidelity_rho=0.0107`, `q_BH=6.9544e-41`.
  - **`GCLM` (`n=279` pairs):** `med_Tumor=3.7413` vs `med_Model=3.8463`, `Δ(T-M)=-0.0489`, `P(T>M)=48.4%`, `fidelity_rho=0.3727`, `q_BH=0.27172`.
  - **`CAT` (`n=279` pairs):** `med_Tumor=5.7778` vs `med_Model=5.8698`, `Δ(T-M)=-0.0823`, `P(T>M)=46.2%`, `fidelity_rho=0.2439`, `q_BH=0.19893`.
  - **`TBP` (`n=279` pairs):** `med_Tumor=4.0705` vs `med_Model=4.169`, `Δ(T-M)=-0.1102`, `P(T>M)=43.4%`, `fidelity_rho=0.4441`, `q_BH=0.013737`.
  - **`PARP1` (`n=279` pairs):** `med_Tumor=4.5906` vs `med_Model=4.9746`, `Δ(T-M)=-0.2146`, `P(T>M)=39.4%`, `fidelity_rho=0.3513`, `q_BH=9.2652e-06`.
  - **`MTHFD2` (`n=279` pairs):** `med_Tumor=3.7979` vs `med_Model=4.9728`, `Δ(T-M)=-1.1035`, `P(T>M)=14.7%`, `fidelity_rho=0.3975`, `q_BH=4.2415e-32`.
  - **`SLC7A11` (`n=279` pairs):** `med_Tumor=3.9159` vs `med_Model=5.2398`, `Δ(T-M)=-1.3175`, `P(T>M)=24.0%`, `fidelity_rho=0.1649`, `q_BH=1.3154e-19`.
  - **`NQO1` (`n=279` pairs):** `med_Tumor=6.2177` vs `med_Model=8.1706`, `Δ(T-M)=-1.8119`, `P(T>M)=9.0%`, `fidelity_rho=0.5795`, `q_BH=1.7668e-42`.
- **Exact Same-Patient Composite Index Shifts (`Tumor - Model`, so negative `Δ` = HIGHER inside pure derived cancer model!):**
  - **`NQO1 - CAT` (`n=279`):** `Tumor=0.3314` -> **`Model=2.1361`**, **`Δ(T-M)=-1.6252`** (`Model > Tumor` in **`92.1%`** of patients, `p=3.0317e-43`, `q_BH=7.2154e-42`).
  - **`Double-Lock (NQO1 + SLC7A11 - 2*CAT)` (`n=279`):** `Tumor=-1.6127` -> **`Model=1.3273`**, **`Δ(T-M)=-2.7431`** (`Model > Tumor` in **`85.7%`** of patients, `q_BH=6.6259e-35`).
  - **`CXCL9 - SPP1` (`n=279`):** `Tumor=-4.5653` -> `Model=-0.2616`, `Δ(T-M)=-1.9669` (`q_BH=4.9927e-14`).
- **Organ-stratified subsets of the same pairs (`6` cancer types with `n >= 10` exact pairs):**
  - **`Colorectal Cancer` (`n=69`):** `COL1A1 Δ=+7.34` (`P(T>M)=100%`), `CAT Δ=-0.58` (`22%`), `NQO1 Δ=-2.04` (`9%`), `NQO1-CAT Δ(T-M)=-1.29` (`q=1.2224e-10`).
  - **`Pancreatic Cancer` (`n=43`):** `COL1A1 Δ=+8.29` (`P(T>M)=100%`), `CAT Δ=+0.05` (`53%`), `NQO1 Δ=-1.60` (`7%`), `NQO1-CAT Δ(T-M)=-1.56` (`q=3.6256e-10`).
  - **`Glioma` (`n=40`):** `COL1A1 Δ=+1.30` (`P(T>M)=70%`), `CAT Δ=+0.55` (`78%`), `NQO1 Δ=-2.00` (`5%`), `NQO1-CAT Δ(T-M)=-2.49` (`q=4.3292e-11`).
  - **`Esophagogastric Cancer` (`n=29`):** `COL1A1 Δ=+4.41` (`P(T>M)=93%`), `CAT Δ=+0.06` (`52%`), `NQO1 Δ=-1.32` (`14%`), `NQO1-CAT Δ(T-M)=-1.21` (`q=1.9274e-08`).
  - **`Melanoma` (`n=19`):** `COL1A1 Δ=+3.54` (`P(T>M)=84%`), `CAT Δ=+0.01` (`53%`), `NQO1 Δ=-3.28` (`5%`), `NQO1-CAT Δ(T-M)=-2.82` (`q=7.6941e-06`).
  - **`Non-Small Cell Lung Cancer` (`n=10`):** `COL1A1 Δ=+6.12` (`P(T>M)=100%`), `CAT Δ=-0.16` (`40%`), `NQO1 Δ=-0.93` (`0%`), `NQO1-CAT Δ(T-M)=-1.98` (`q=0.005343`).
- **Reproducibility:** Standalone Python script (`run_d79_same_patient_paired_hcmi.py`, `sha256 = 5a552c75375079f4769524ab05d67bf77bcf8c23023ce0b63c5abdab58322df7`) embedded verbatim in JSON.

## Opposite findings

- **`CAT` is unchanged overall across all `279` same-patient TPM pairs (`Δ=-0.08`, `P(T>M)=46.2%`, `q_BH=0.19893`):** This directly corrects earlier cross-platform `TCGA RSEM vs CCLE RPKM` impressions of universal `CAT` loss in pure cancer cells (only `Glioma` shows a paired `CAT` drop `Δ=+0.55`, `78%`). Meanwhile, atmospheric oxygen & in-vitro culture media likely contribute to `NQO1` (`Δ=-1.81`) and `SLC7A11` (`Δ=-1.32`) upregulation in derived organoids; thus the magnitude of `Model > Tumor` elevation in `NQO1`/`SLC7A11` cannot be attributed solely to tumor purity!
- **`TBP` reference control shows a small non-zero paired shift (`Δ=-0.1102`, `q_BH=0.013737`):** Even housekeeping `TBP` shifts modestly toward dividing models (`56.6%`), whereas the `7` measured extrinsic immune/stromal genes (`COL1A1`, `SPP1`, `CXCL9`, `FAP`, `LOXL2`, `CD8A`, `TIGIT`) drop sharply in `80.7%–97.5%` of patients (`Δ = +1.13 to +6.02`).
- **Missingness in `pancan_hcmi_2025_mrna_seq_tpm`:** `4` queried genes (`EZH2`, `HAVCR2`, `TOX`, `LAG3`) have `n=0` records in this TPM profile (`14/18` queried genes had complete `n=279` coverage; exact `n_pairs` is reported in JSON).

## Exploratory

- All outputs in `results/ext_d79_*` are `not human-checked` pure descriptive same-patient retrieval outputs; none are verdicts or clinical recommendations.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent live recomputation from the public cBioPortal API: the pairing reproduces exactly. 279 pairs over 279 distinct patients, each one matched tumour tissue aliquot against one cancer model aliquot, so the aliquot-mixing problem found in D72 is genuinely fixed here. All 14 gene rows and 3 composites reproduce to every printed digit, as do the six organ counts, the 119-test BH family, the scale check and the four genes absent from the profile. Script sha256 recomputes. The served values were checked to be log-scale already, so the label is right. The exact signed-rank p-values in the small strata stand.
- 'Zero platform bias' and 'the exact same sequencing pipeline' are withdrawn as tested claims: both arms come from one molecular profile, which is all that was checked, and the study carries no batch, centre or library-prep attribute, so no offset was adjusted for or modelled.
- Tumour purity was available and unused, and it matters. The purity estimate exists for 256 of the 279 tumour aliquots (median 0.75 in tissue against 1.00 in the models), and the paired differences are strongly graded by it: Spearman -0.63 for CD8A, -0.51 for CXCL9, -0.48 for FAP, -0.36 for COL1A1, so the immune and stromal drop is largely a purity readout. Comparing low-purity with high-purity tissue, the SLC7A11 difference moves from -2.09 to -0.90 and NQO1 from -1.65 to -1.09, while the TBP shift reported as a non-zero control goes from -0.29 to +0.13, i.e. it is entirely purity-driven. The hedge that the shift cannot be attributed solely to purity is right in direction but was asserted without a test: on this measurement purity accounts for about half the SLC7A11 shift and a third of the NQO1 shift. The consensus-purity field cannot be used for this, being near-identical for both aliquots of a patient.
- 'Atmospheric oxygen and culture media likely contribute' is withdrawn: no oxygen or media variable was tested, and the culture-media and growth-pattern fields exist in this study and were never queried.
- The six organ strata are disjoint subsets of the same 279 pairs, nested in the same correction family, covering 210 of 279; they are not a replication. 'Directly resolves the reviewer's finding' is weakened to 'addresses': a retrieval package registers no verdict on a review.
- Deterministic pick disclosed: 10 patients had more than one tumour aliquot and 14 more than one model aliquot; the lexicographically first sample was kept and 27 aliquots discarded. The signed-rank test drops 3 zero-difference pairs for CXCL9 and 1 for FAP. One tumour aliquot is typed non-malignant and 6 pairs are colonic tubular adenomas.
- Standing limitation: a derived model contains no stroma and no immune cells, so the direction of the COL1A1, SPP1, CXCL9, CD8A, FAP, LOXL2 and TIGIT results is expected by construction; the paired design does not reduce the purity contrast between the arms, it maximises it.
