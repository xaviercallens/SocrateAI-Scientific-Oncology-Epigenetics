# Loop D179 Facts — Fresh Unique Human `TCGA-KIRP` (`kirp_tcga_pan_can_atlas_2018`, `n = 207` Patients, `0` Prior `ext_d*` Mentions) 3-Layer OOS Multi-Modal Ablation (`mRNA` vs `HM450` vs `log2CNA` Predicting `4` Disjoint `RPPA` Targets) and Pre-Declared Chr 7 / Chr 17 Trisomy Forman–Ricci Curvature Test (`ext/D179`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d179_fresh_kirp_epigenetic_cna_rppa_topology_summary.psv` holds `8366` rows with lowercase boolean `is_control` (`true`/`false`): `766` primary rows (`is_control == false`, covering all observed Part A pooled/per-target models & contrasts plus ALL `699` Part B gene rows) and `7600` random same-size null control rows (`is_control == true`: `1400` pooled model nulls + `1200` pooled contrast nulls + `4800` per-target contrast nulls + `200` Part B topology nulls; `0` duplicate key rows per `24-1`); filter `is_control == false` before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-05 (carried forward by REV-2026-12-07-06 / `06-1`; both feedback memos were read from their off-main feedback branches and are intentionally omitted from `## Files opened` because they are not yet on `origin/main @ 06983b0`) — changed: **`05-2`**: pre-declared the exact directional tail BEFORE execution for Part B's Chr 7 / Chr 17 trisomy Forman–Ricci curvature test (`one-sided upper: Delta_kappa_F2(CNA - mRNA) > 0, P(null >= obs)`), recorded in both JSON `pre_declared_tail_05_2` and this report, explicitly labeling any opposite-tail signal as `exploratory (opposite tail of declared direction)`; **`05-4`**: explicitly stated in the freshness line below that `kirp_tcga_pan_can_atlas_2018` has `0` prior mentions across all `539` `ext_d*` files on `origin/main @ 06983b0` AND is unique to this package in this round; not changed: **`05-1`** (requires instantiating a Lean 4 theorem at a reported value or labeling it as an algebraic lemma; `D179` is an empirical Python multi-omics and graph-topology package with zero `.lean` files, so `05-1` does not apply here), **`05-3`** (requires a written close of the 5-cohort CPTAC stoichiometric buffering and OOS-ablation family; `D179` analyzes a fresh `TCGA-KIRP` renal papillary cohort with zero CPTAC cohorts, so `05-3` is outside this package's scope).

## Rule commit seen

Rule commit seen: `06983b0b66da381de1787b559b961937525c2335`

## Files opened

- `results/ext_d174_ccle_power_close_and_fresh_thca_epigenetic_ablation_facts.md`
- `results/ext_d175_fresh_3cohort_cptac_cna_buffering_and_topology_facts.md`
- `results/ext_d176_fresh_cptac_phosphoproteome_multimodal_ablation_facts.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Part A Executive Headline — `03-4` Random-Gene Null FIRST, Strongest Single Modality (`18-1`) & Reverse Ablations (`02-1`) on Fresh Unique `kirp_tcga_pan_can_atlas_2018` (`n = 207`)

- **Freshness & Round-Uniqueness Line (`05-4`):** `kirp_tcga_pan_can_atlas_2018` — 0 prior mentions across all 539 ext_d* files on origin/main @ 06983b0; cohort is unique to this package in this round (not shared with any other round package).
- **HEADLINE (`03-4` / `LL-16` Named `32`-Gene Renal/MET/mTOR/Hypoxia Panel vs `B = 200` Random Same-Size `32`-Gene 3-Layer Sets FIRST):** On fresh unique `TCGA-KIRP` (`n = 207` complete 4-way patients, `4` strictly disjoint RPPA targets), the curated `32`-gene panel's reverse ablation `+mRNA over HM450` (`C1 = M3_Iso - M1_Meth`: `mean Δρ = +0.16454`, `median = +0.17393`, `SD = 0.03586`, wins `4/4`) does not beat the B=200 random same-size 3-layer gene-set null at alpha=0.05 (random `32`-gene 3-layer null `mean = +0.12477`, `SD = 0.03594`, p = 0.14925 (rank #30/201), `q_6 = 0.29851`), and its reverse ablation `+mRNA over log2CNA` (`C2 = M4_Iso - M0_CNA`: `mean Δρ = +0.20169`, wins `4/4`) does not beat the B=200 random same-size 3-layer gene-set null at alpha=0.05 (random `32`-gene null `mean = +0.16429`, `SD = 0.03918`, p = 0.14428 (rank #29/201), `q_6 = 0.29851`); forward ablations over mRNA (`C3 +HM450 over mRNA`: `-0.03034` vs random null `+0.01784`, p = 0.98010 (rank #197/201), `q_6 = 0.98010`; `C4 +log2CNA over mRNA`: `-0.01822` vs random null `+0.00541`, p = 0.90050 (rank #181/201), `q_6 = 0.98010`; `C6 All3 Dual-Alpha over mRNA`: `-0.01981` vs random null `+0.01065`, p = 0.92040 (rank #185/201), `q_6 = 0.98010`) likewise separate global modality behavior from named-panel specificity.
- **Declared Primary Metric (`30-1`):** `5`-fold patient-level out-of-fold CV Spearman **`Δρ`** across `4` strictly disjoint RPPA protein targets (`CCNB1, CLDN7, FN1, EIF4EBP1`) via ONE shared top-level leak-free `fit_predict_single_fold(...)` standardizing ALL `X` blocks and `Y_raw` strictly inside `tr_idx` (secondary metric: out-of-fold `R²`).
- **Strongest Single-Modality Comparator (`18-1`, named FIRST):** **`M2_RNA32_Only`** achieves pooled `4`-target out-of-fold Spearman **`mean ρ = +0.5941`** (`median = +0.6152`, `SD = 0.0656`, secondary `mean R² = +0.3005`; vs `B = 200` random `32`-gene sets: null `mean ρ = +0.5156` `± 0.0319`, p <= 1/201 (0.00498, floor set by B=200)).

#### Table 1 — All `7` Models Pooled (`4` RPPA Targets, Strongest Single Modality `M2_RNA32_Only` FIRST per `18-1`, vs `B = 200` Random `32`-Gene 3-Layer Nulls from `650` Complete Background Genes)

| Model | Obs `mean ρ` | Obs `median ρ` | Obs `SD` | Obs `mean R²` | Random `32`-Gene Null `mean ρ` (`SD`) | Empirical `p` (`B = 200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `M2_RNA32_Only` **(strongest single)** | `+0.5941` | `+0.6152` | `0.0656` | `+0.3005` | `+0.5156` (`SD=0.0319`) | p <= 1/201 (0.00498, floor set by B=200) |
| `M1_Meth32_Only` | `+0.3992` | `+0.4040` | `0.0186` | `+0.1145` | `+0.4087` (`SD=0.0442`) | p = 0.59701 (rank #120/201) |
| `M0_CNA32_Only` | `+0.3742` | `+0.3717` | `0.0526` | `+0.0960` | `+0.3567` (`SD=0.0372`) | p = 0.37811 (rank #76/201) |
| `M3_Iso_RNA_Plus_Meth` | `+0.5638` | `+0.5837` | `0.0506` | `+0.2693` | `+0.5334` (`SD=0.0261`) | p = 0.09453 (rank #19/201) |
| `M3b_Dual_RNA_Plus_Meth` | `+0.5729` | `+0.6035` | `0.0722` | `+0.2737` | `+0.5256` (`SD=0.0275`) | p = 0.04478 (rank #9/201) |
| `M4_Iso_RNA_Plus_CNA` | `+0.5759` | `+0.5933` | `0.0548` | `+0.2787` | `+0.5210` (`SD=0.0259`) | p = 0.00995 (rank #2/201) |
| `M5b_Dual_All3` | `+0.5743` | `+0.5920` | `0.0678` | `+0.2575` | `+0.5262` (`SD=0.0267`) | p = 0.01990 (rank #4/201) |

#### Table 2 — Pooled `6`-Contrast Ablation Summary (`m = 6` BH-FDR Family `q_6`; Reverse Ablations FIRST per `02-1`)

| Contrast (`6`-test BH-FDR family) | Obs `mean Δρ` | Obs `median Δρ` | Obs `SD` | Wins (`>0`) | Random `32`-Gene Null `mean Δρ` (`SD`, `max`) | Empirical `p` (`B = 200`) | `q_BH` (`m = 6`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| `C1_Rev_RNA_over_Meth` (+mRNA over HM450 (reverse)) | `+0.16454` | `+0.17393` | `0.03586` | `4/4` | `+0.12477` (`SD=0.03594`, max `+0.25428`) | p = 0.14925 (rank #30/201) | `0.29851` |
| `C2_Rev_RNA_over_CNA` (+mRNA over log2CNA (reverse)) | `+0.20169` | `+0.20550` | `0.04195` | `4/4` | `+0.16429` (`SD=0.03918`, max `+0.31270`) | p = 0.14428 (rank #29/201) | `0.29851` |
| `C3_Fwd_Meth_over_RNA` (+HM450 over mRNA (forward)) | `-0.03034` | `-0.02913` | `0.02595` | `0/4` | `+0.01784` (`SD=0.02106`, max `+0.08831`) | p = 0.98010 (rank #197/201) | `0.98010` |
| `C4_Fwd_CNA_over_RNA` (+log2CNA over mRNA (forward)) | `-0.01822` | `-0.01673` | `0.01467` | `0/4` | `+0.00541` (`SD=0.01889`, max `+0.05148`) | p = 0.90050 (rank #181/201) | `0.98010` |
| `C5_Dual_over_Iso_RM` (Dual-Alpha over Iso (RNA+Meth)) | `+0.00913` | `+0.01766` | `0.02239` | `3/4` | `-0.00782` (`SD=0.01084`, max `+0.03413`) | p = 0.05970 (rank #12/201) | `0.29851` |
| `C6_All3_Dual_over_RNA` (+HM450+log2CNA Dual-Alpha over mRNA) | `-0.01981` | `-0.03192` | `0.03868` | `1/4` | `+0.01065` (`SD=0.02204`, max `+0.07999`) | p = 0.92040 (rank #185/201) | `0.98010` |

#### Table 3 — Per-Target `5`-Fold Patient CV Breakdown (`4` Targets × `6` Contrasts = `24`-Test BH-FDR Family `q_24`; `M2_RNA32_Only` & Reverse `C1`/`C2` First)

| RPPA Target (`n = 207`) | `M2_RNA32_Only` | `M1_Meth32_Only` | `M0_CNA32_Only` | `M3_Iso` | `M3b_Dual` | `M4_Iso` | `M5b_All3` | `C1 Rev` (`p`, `q_24`) | `C2 Rev` (`p`, `q_24`) | `C3 Fwd` (`p`, `q_24`) | `C6 All3` (`p`, `q_24`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- |
| `CCNB1` (`CellCycle_CCNB1_Protein`) | `+0.6460` | `+0.4081` | `+0.3907` | `+0.5982` | `+0.6131` | `+0.6209` | `+0.6038` | `+0.1901` (`0.4378`, `q=0.9769`) | `+0.2302` (`0.5721`, `q=0.9900`) | `-0.0479` (`0.9851`, `q=0.9900`) | `-0.0422` (`0.9453`, `q=0.9900`) |
| `CLDN7` (`Epithelial_CLDN7_Protein`) | `+0.5997` | `+0.4000` | `+0.4382` | `+0.5937` | `+0.6188` | `+0.5913` | `+0.6349` | `+0.1938` (`0.0547`, `q=0.3582`) | `+0.1532` (`0.5572`, `q=0.9900`) | `-0.0059` (`0.9055`, `q=0.9900`) | `+0.0353` (`0.4478`, `q=0.9769`) |
| `FN1` (`ECM_Fibronectin_FN1_Protein`) | `+0.5000` | `+0.3731` | `+0.3153` | `+0.4896` | `+0.4658` | `+0.4961` | `+0.4784` | `+0.1165` (`0.1393`, `q=0.4776`) | `+0.1808` (`0.0746`, `q=0.3582`) | `-0.0104` (`0.6318`, `q=0.9900`) | `-0.0217` (`0.7015`, `q=0.9900`) |
| `EIF4EBP1` (`mTOR_4EBP1_Protein`) | `+0.6308` | `+0.4158` | `+0.3527` | `+0.5736` | `+0.5940` | `+0.5953` | `+0.5801` | `+0.1578` (`0.2935`, `q=0.8806`) | `+0.2426` (`0.0348`, `q=0.3582`) | `-0.0572` (`0.9900`, `q=0.9900`) | `-0.0507` (`0.9502`, `q=0.9900`) |

### 2. Part B (`05-2` Pre-Declared Directional Topology Test) — Chr 7 / Chr 17 Papillary-RCC Trisomy Forman–Ricci Curvature Shift (`Δκ_F2 = κ_F2(CNA) - κ_F2(mRNA)`)

- **HEADLINE (`03-4` Random-Gene Null FIRST & `05-2` Pre-Declared Upper Tail `one-sided upper: Delta_kappa_F2(CNA - mRNA) > 0, P(null >= obs)`):** On exact matched-density `5%` positive-Spearman gene graphs (`|V| = 699` complete 3-layer genes, `|E(G_CNA)| == |E(G_mRNA)| == 12198`), the **`49` verified GRCh38 Chr 7 (`23`) + Chr 17 (`26`) papillary-RCC trisomy hallmark genes** achieve **`mean Δκ_F2(CNA - mRNA) = +73.6089`** (`median = +74.4934`, `SD = 18.8923`, `49/49` = `100.0%` positive; `mean κ_F2(CNA) = +51.9124`, `mean κ_F2(mRNA) = -21.6964`) against **`mean +44.1602` (`SD = 3.4716`, max `+53.6059`)** for **`B = 200` random same-size `49`-gene sets** drawn from the `650`-gene genome-wide background (declared upper-tail **p <= 1/201 (0.00498, floor set by B=200)**; two-sided MWU vs `650` background genes [mean `+44.0723`]: `p = 5.834e-15`; classification: **`supports declared upper tail (empirical p < 0.05)`**).
- **Opposite-Tail Disclosure (`05-2`) & Exploratory Sub-Chromosome Breakdown:** Opposite (lower) tail empirical `p = 1.00000 (rank #201/201)` (explicitly exploratory only). Within-set induced `Δκ_F2 = +79.2904`, induced density shift `Δd = +0.3810`, local clustering shift `ΔC = +0.4337`. Secondary exploratory split: `Chr 7` alone (`n = 23`): `mean Δκ_F2 = +73.5880` (MWU `p = 1.436e-07`); `Chr 17` alone (`n = 26`): `mean Δκ_F2 = +73.6274` (MWU `p = 2.500e-09`).

### 3. Live cBioPortal Provenance (`15-3`, `26-3`) & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Live `kirp_tcga_pan_can_atlas_2018` Provenance (`User-Agent: Python-urllib/3.11`, `seed = 179202612`):** `clinicalDataType = PATIENT` returned `10901` rows across `2` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = SAMPLE` returned `5060` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`). 4-way sample intersection (`mRNA = 283`, `HM450 = 268`, `CNA = 283`, `RPPA = 209`): `207` samples -> **`207` unique patients (`1:1`, `cv_fold_overlap = 0`)**. Promoter catalog: `22601` probes queried live on `kirp_tcga_pan_can_atlas_2018_methylation_hm450`. Complete 3-layer disjoint background pool: **`650` genes**.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | kirp_tcga_pan_can_atlas_2018 has 0 prior ext_d* mentions on origin/main, live paginated clinical-data (PATIENT & SAMPLE, truncated=False, 15-3), 1:1 unique patients, and 0 CV fold overlap | `PASS` |
| `F2` | Falsifiable (`counted`) | Strict target disjointness (4 complete RPPA targets disjoint from 32-gene panel, Chr 7/17 genes, and >= 500 complete 3-layer background genes) | `PASS` |
| `F3` | Falsifiable (`counted`) | Exact matched-density Part B graph invariants (|E(G_CNA)| == |E(G_mRNA)|, symmetric, 0 diagonal, |V| >= 600) AND pure-Python Forman-Ricci brute-force parity (max |diff| == 0.0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real test-fold perturbation leakage sentinel (+1000-sigma on ALL X_te blocks and Y_te_raw through shared fit_predict_single_fold gives max_train_param_diff == 0.0 across all 7 models) | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between SVD LOO-GCV Ridge and sklearn.linear_model.RidgeCV across all 100 isotropic fits (max |diff| < 1e-13, 100% alpha match) plus Dual-Alpha LOO <= Iso subgrid LOO (20/20 fits) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent PSV-to-JSON disk recomputation across ALL Part A pooled + per-target null draws and ALL Part B gene rows + 200 topology null draws (max |delta| < 1e-8, 0 rank mismatches, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths or identity tokens in embedded script, valid 64-hex SHA-256 self-digest, and byte-for-byte render_facts_md parity | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | 3-block Ridge penalty a1*w1^2 + a2*w2^2 + a3*w3^2 equals isotropic penalty on gamma^(-1/2)-rescaled blocks | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Centered Ridge LOO leverage residual 1 - h equals (1 - 1/n)*a/(s^2 + a) | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | Reverse minus forward ablation satisfies (M3 - M1_Meth) - (M3 - M2_RNA) == M2_RNA - M1_Meth | `PASS` |
| `S4` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) at B=200 satisfies 1/201 <= p <= 1 for all 1 <= r <= 201 | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjusted q_i = min(1, p_i*m/rank) satisfies p_i <= q_i <= 1 | `PASS` |
| `S6` | SymPy (`counted_in_falsifiable_tally=False`) | Augmented Forman-Ricci kappa_F2 = 4 - deg(u) - deg(v) + 3*tri(u,v) on K_m equals m | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Triangle bound tri(u,v) <= min(deg(u)-1, deg(v)-1) implies kappa_F2(u,v) <= min(deg(u), deg(v)) + 1 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Discrete two-sided signed-rank Wilcoxon floor at N=4 targets is 2/2^4 = 0.125 > 0.05 | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Test-fold perturbation leakage sentinel (`F4`, perturbing ALL `X_te` blocks and `Y_te_raw` by `+1000-sigma` across all `7` models): `max_train_param_diff = 0.00e+00`, `max_test_pred_shift = 688.8484`. `sklearn.linear_model.RidgeCV` parity (`F5`): `max |diff| = 6.22e-15`, `100/100` identical alphas, `dual2_loo <= iso_subgrid_loo` on `20/20` fits. Pure-Python Forman–Ricci brute-force parity: `max |diff| = 0.00e+00`. Full PSV-to-JSON disk recomputation (`F7`): `max |delta| = 4.49e-10`, `rank_mismatches = 0`. Embedded script SHA-256: `8a4f1daf2aec7beb404e391bb03a4d8a80582a256412a8f2c925b17636c31bc9`.

## Opposite findings

1. **Part A Modality Lift vs Named `32`-Gene Panel Specificity & Small `N = 4` Target Floor (`03-4`):** Across `4` disjoint RPPA targets, two-sided signed-rank Wilcoxon tests have discrete floor `2/2^4 = 0.125 > 0.05`, so inference relies on the `B = 200` random `32`-gene 3-layer null (`floor = 1/201 = 0.00498`). Compare observed reverse lifts (`C1 = +0.16454` vs null `+0.12477`, `q_6 = 0.29851`; `C2 = +0.20169` vs null `+0.16429`, `q_6 = 0.29851`) and forward lifts (`C3 = -0.03034` vs null `+0.01784`, `q_6 = 0.98010`; `C4 = -0.01822` vs null `+0.00541`, `q_6 = 0.98010`): adding `mRNA` over `HM450` or `log2CNA` is primarily a global modality effect shared by random `32`-gene sets, and Dual-Alpha (`C5`) shifts `RNA+Meth` by `+0.00913` (`wins = 3/4`, null `-0.00782`).
2. **Part B Whole-Chromosome CNA Collinearity & Background Composition (`05-2`):** High Forman–Ricci 2-simplex curvature in `G_CNA` for Chr 7 / Chr 17 genes (`mean κ_F2(CNA) = +51.9124` vs `mean κ_F2(mRNA) = -21.6964`, `Δκ_F2 = +73.6089` vs null `+44.1602`) reflects physical genomic co-segregation from arm-level / whole-chromosome trisomy in papillary RCC rather than trans-regulatory pathway wiring; additionally, the genome-wide background pool (`650` genes) spans all human chromosomes including some Chr 7/17 loci, making the random-gene null conservative against non-Chr7/17 loci.
3. **Single-Probe Promoter Methylation & Papillary Subtype Heterogeneity:** Mapping each gene to one deterministic promoter CpG probe (`TSS200`/`TSS1500`/`1stExon`/`5'UTR` priority) does not capture distal enhancers, and bulk `TCGA-KIRP` (`n = 207`) pools Type 1 (`MET`/Chr 7/17 trisomy-enriched) and Type 2 papillary renal tumors.

## Exploratory

- **Scope & Research-Only Notice:** `D179` is a `not human-checked`, strictly exploratory computational research package evaluating live fresh unique `TCGA-KIRP` (`kirp_tcga_pan_can_atlas_2018`, `n = 207`) 3-layer multi-modal ablation and pre-declared Chr 7 / Chr 17 trisomy graph curvature (`05-2`, `05-4`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `63.34s`.

## Corrections after review

*Round REV-2026-12-07-07, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** `kirp_tcga_pan_can_atlas_2018` has `283` samples with CNA and mRNA, `268` with HM450, `209` with RPPA, and `207` in the four-way intersection on cBioPortal; no earlier `ext_d*` file mentions it; the six pooled contrasts recompute from the PSV (`C1 +0.16454`, `C2 +0.20169`, `C3 -0.03034`, `C4 -0.01822`, `C6 -0.01981`; wins `4/4`, `4/4`, `0/4`, `0/4`, `1/4`) with the null means and ranks stated.
- **Part A is a null:** the named panel adds as much as random `32`-gene sets in both reverse ablations (`p = 0.15`, `0.14`); forward ablations are below random.
- **Part B is expected by construction.** Genes on chromosomes `7` and `17` gain or lose copies together on a whole arm, so their copy-number graph is dense and strongly curved; the null draws `49` genes from the whole genome, not from one chromosome. The upper-tail pass shows that same-arm genes co-vary in copy number. A chromosome-matched null would be needed to say more. The membership of the `49` genes on chromosomes `7` and `17` was not rechecked.
- **Not re-run:** the ridge fits and the graphs from the raw matrices.
