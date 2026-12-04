# Loop D88 Facts — Truncating-Only DDR & Circadian Clock Unified Global-FDR CCLE Scan (`2128` Tests), MS Proteomics & External `METABRIC`/`CPTAC` Audit (`ext/D88`)

> **Status:** `not human-checked` — pure descriptive lineage-demeaned retrieval across `8` markers x `266` real CCLE drugs (**`2128` tests under ONE single unified global BH-FDR family**), real CCLE MS proteomics for `ATM`/`CHEK2`/`BRCA1`/`BRCA2`, and external non-TCGA circadian-clock replication (`METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 55f7e2c2aba453c1d113a2ff5e9abd7f58aaac10`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019`, `brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`
- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — ONE Unified Global BH-FDR Matrix (`2128` total tests across `8` markers x `266` drugs; `33` global hits at `q_global < 0.05`):**
  - **`ATM_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `SB216763` (`AUROC_sens=0.35097`, `RESISTANT`, `p=0.0028959`, `q_global=0.091977`, `n=738`).
  - **`BRCA2_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `BMS-536924-2` (`AUROC_sens=0.35784`, `RESISTANT`, `p=0.0020702`, `q_global=0.084719`, `n=918`).
  - **`HRD_4g_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `Temsirolimus` (`AUROC_sens=0.38796`, `RESISTANT`, `p=0.0025075`, `q_global=0.086706`, `n=826`).
  - **`HRD_4g_all_mut` (`1/266` hits at unified `q < 0.05`):** `#1` `Temsirolimus` (`AUROC_sens=0.41751`, `RESISTANT`, `p=0.00056573`, `q_global=0.041513`, `n=826`).
  - **`TP53_WT_pos_ctrl` (`9/266` hits at unified `q < 0.05`):** `#1` `Nutlin-3a-` (`AUROC_sens=0.78671`, `SENSITIVE`, `p=3.5982e-40`, `q_global=7.657e-37`, `n=831`).
  - **`PARP1_mRNA` (`18/266` hits at unified `q < 0.05`):** `#1` `Daporinad` (`rho=-0.24361`, `SENSITIVE`, `p=2.3785e-09`, `q_global=2.5307e-06`, `n=585`).
  - **`Circadian_Clock_3g` (`0/266` hits at unified `q < 0.05`):** `#1` `SB590885` (`rho=-0.11231`, `SENSITIVE`, `p=0.0095937`, `q_global=0.1973`, `n=531`).
  - **`TBP_mRNA_neg_ctrl` (`5/266` hits at unified `q < 0.05`):** `#1` `Etoposide` (`rho=-0.16261`, `SENSITIVE`, `p=6.1211e-05`, `q_global=0.01002`, `n=602`).
- **Part B — Real CCLE MS Proteomics Audit for DDR Truncating vs Missense Protein Loss (`WT > mut AUROC`):**
  - **`ATM` MS protein (`n=373`):** truncating `WT>mut AUROC=0.73341` (`p=0.00034986`, `n_trunc=21`), missense-only `AUROC=0.55151` (`n_miss=52`).
  - **`CHEK2` MS protein (`n=373`):** truncating `WT>mut AUROC=0.82751` (`p=0.020051`, `n_trunc=4`), missense-only `AUROC=0.62329` (`n_miss=11`).
  - **`BRCA1` MS protein (`n=373`):** truncating `WT>mut AUROC=0.73542` (`p=0.015963`, `n_trunc=9`), missense-only `AUROC=0.49133` (`n_miss=23`).
  - **`BRCA2` MS protein (`n=302`):** truncating `WT>mut AUROC=0.53955` (`p=0.58585`, `n_trunc=17`), missense-only `AUROC=0.49641` (`n_miss=24`).
- **Part C — External Non-TCGA Human Circadian Clock (`ARNTL + PER2 + CRY1`) vs `EZH2` & Proliferation (`MKI67`):**
  - **`METABRIC_Breast` (`n=1980`):** `Clock ~ EZH2 rho=-0.3417` (`p=2.4561e-55`), `Clock ~ MKI67 rho=-0.28263`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.22218` (`p=1.4409e-23`)**, `Clock ~ NQO1=0.05131`, `TBP control=-0.06093`.
  - **`CPTAC_LUAD_mRNA` (`n=110`):** `Clock ~ EZH2 rho=-0.24524` (`p=0.0098136`), `Clock ~ MKI67 rho=-0.20317`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.1182` (`p=0.21875`)**, `Clock ~ NQO1=-0.05071`, `TBP control=0.17311`.
  - **`CPTAC_PAAD_mRNA` (`n=140`):** `Clock ~ EZH2 rho=-0.14075` (`p=0.09718`), `Clock ~ MKI67 rho=-0.03923`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.13043` (`p=0.12453`)**, `Clock ~ NQO1=-0.11398`, `TBP control=0.09257`.
- **Reproducibility:** Standalone Python script (`run_d88_truncating_ddr_circadian_unified_fdr.py`, `sha256 = 3305693302b47f3f9a64c336941c8b9289960f5849f6ef92ba35a8cf6dd70f8d`) embedded verbatim in JSON.

## Opposite findings

- **Even when restricting strictly to TRUNCATING loss-of-function mutations (`ATM_trunc`, `BRCA2_trunc`, `HRD_4g_trunc`), 2D pan-CCLE drug screens yield `0` / `0` / `0` unified global-FDR hits:** Despite real MS protein collapse for `ATM` truncating lines (`AUROC=0.73341`), heterozygous/reverted HRD mutations and short 72-hour 2D CCLE viability assays fail to capture canonical PARP/Platinum sensitivity reliably!
- **In `METABRIC` Breast (`n = 1980`), controlling for proliferation (`MKI67`) sharply attenuates `Clock ~ EZH2` (`-0.3417` -> partial `-0.22218`):** While an independent proliferation-adjusted component remains (`p = 1.4409e-23`), part of the bulk circadian–`EZH2` inverse correlation tracks general cell-cycle proliferation, and static biopsies lack collection time-of-day metadata.
- **`PARP1` mRNA expression yields `18` unified global-FDR hits** (outperforming static HRD mutation calls on DNA-damaging agents in 2D CCLE, though still requiring biological caution against general proliferation confounding).

## Exploratory

- All outputs in `results/ext_d88_*` are `not human-checked` pure descriptive cell-line, proteomics, and external cohort retrieval outputs; none are verdicts or clinical guidance.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent live recomputation from public cBioPortal reproduced every printed number: 2,128 unified tests and 33 global hits, all eight top-ranked scan rows with their effect size, p, q and n, the five genotype counts, the four truncating protein AUROCs with their missense counterparts, and all three cohorts of Part C. The script sha256 recomputes; the family of 2,128 is exactly 8 markers by 266 drugs with no drug dropped from any scan, so it is the set of tests actually run in Part A; and the truncating definition (nonsense, frameshift insertion and deletion, splice site, translation start site, nonstop) correctly excludes in-frame indels and missense. One p-value moves: the CHEK2 figure is 0.0201 by the exact test the script calls against 0.0244 asymptotically, because the truncating group holds 4 lines.
- 'Replication' is withdrawn from the status line. Only METABRIC supports the circadian-EZH2 relation. In CPTAC-LUAD the proliferation-adjusted partial is -0.118 (p 0.22) and in CPTAC-PAAD the unadjusted correlation is already -0.141 (p 0.097) with partial -0.130, so two of the three external cohorts do not reproduce it, as the body's own numbers show and its heading contradicts.
- The circadian score is one gene. In METABRIC, PER2 alone gives -0.346 with EZH2 against -0.3417 for the three-gene mean, while ARNTL gives -0.077 and CRY1 -0.099; the three genes correlate with their own mean at only 0.33, 0.60 and 0.60, so 'core circadian clock' is not a single axis here and the headline is a PER2-EZH2 correlation. In CPTAC-LUAD, CRY1 runs the other way (+0.171).
- Controlling one proliferation gene is not controlling proliferation, and the relation does not survive controlling it properly. Against a six-gene proliferation mean the METABRIC partial moves only to -0.201 (p 1.9e-19), but CPTAC-LUAD falls to -0.054 (p 0.57) and CPTAC-PAAD to -0.043 (p 0.62). EZH2 is itself proliferation-coupled, so the residual METABRIC term is not shown to be independent of the cell cycle. The script's partial agrees with a fully rank-based one to three decimals, so the method is not the issue.
- The METABRIC correlation is partly between-subtype. Stratified on the cohort's own intrinsic-subtype call it is -0.263 in luminal A (n=700), -0.491 in claudin-low (n=218), -0.124 in luminal B, and not significant in HER2-enriched (-0.124, p 0.065) or basal (-0.133, p 0.055); on the three-gene classifier it is -0.302 in the low-proliferation ER-positive HER2-negative group (n=640) and -0.039 (p 0.34) in the high-proliferation one (n=617). No stratified test is run, so the pooled -0.3417 is not a within-subtype estimate.
- The truncating scans compare truncating lines against everything else, not against wild type: 149 non-truncating ATM mutants, 119 BRCA2 and 205 of the 305 four-gene mutant lines remain inside the comparison group. Part B of this same file shows those lines keep near-wild-type protein, so the contamination is mild, but the contrast is not the one the title states. No zygosity, allele-fraction or germline filter is applied: the mutation-status field is missing on all 1,967 retrieved records, so the wild-type guard in the script never fires.
- The single all-mutation hit is a power artifact, not evidence that any-coding calls beat truncating ones. On temsirolimus the all-mutation arm gives 0.418 at p 5.7e-04 while the truncating arm gives the larger effect, 0.388, at p 2.5e-03, because the positive group holds 305 lines against 100; the drug is an mTOR inhibitor with no stated relation to homologous recombination.
- TBP is declared a negative control and is not null, exactly as in D83: 54 of its 266 tests reach p < 0.05 uncorrected, four times the null rate, and 5 survive the global correction, more than every DDR marker combined (1). The continuous arm as a class is miscalibrated (70 of 266 for PARP1 mRNA and 54 of 266 for TBP, against 11 to 21 of 266 for the four binary markers), so 'expression outperforming static mutation calls' compares a correlation over 550 to 600 lines with rank tests whose positive groups hold 39 to 100; the gap is a test-type and power difference before it is a biological one.
- Only Part A is inside the correction family. The 8 proteomics tests of Part B and the 18 correlations and partials of Part C are uncorrected, and the Part C claim rests on the one of three cohorts that reached significance. The CHEK2 figure of 0.828 rests on 4 lines and should not be read as a protein-loss estimate. The 'n=373' and 'n=302' printed beside the Part B AUROCs are total protein coverage; each AUROC uses wild type against truncating only, on 321, 362, 350 and 278 lines.
- The targeted PARP and platinum panel the script computes is missing from the body although it is the direct test of the claim under 'Opposite findings'. On the four-gene truncating group: olaparib 0.457 (p 0.25) and 0.479 (p 0.58), talazoparib 0.508, rucaparib 0.527, cisplatin 0.488, bleomycin 0.469 and 0.454, all null. The claim is supported, but the numbers should be printed rather than asserted.
- Checked and clean: the PSV fields are constant; the files named under 'Files opened' all exist on main; the rule commit is the D80 merge; no identity strings appear in the embedded script. Two statements in the docstring are inaccurate, as in D83: 55 cancer types exist and 40 reach the demeaning floor of five lines, not 24, and the total is 2,128, not about 2,100; the script is left unedited so its hash stays valid. This branch was cut before D83's corrections reached main, which is why it repeats D83's negative-control and uncorrected-arm findings.
