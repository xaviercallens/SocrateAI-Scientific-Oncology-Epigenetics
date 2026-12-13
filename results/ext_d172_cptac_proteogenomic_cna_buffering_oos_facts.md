# Loop D172 Facts — `OrgaSim-Topo` Pillar 1/2 Multi-Scale Proteogenomic Bridge (DNA CNA → mRNA → Mass-Spec Protein) on Live Human `CPTAC-LUAD` (`luad_cptac_2020`, `n = 110` / `109`) and `CPTAC-PAAD` (`paad_cptac_2021`, `n = 140`): Forward & Reverse `mRNA vs Protein` Held-Out OOS `Δρ` Ablation + Stoichiometric CNA Buffering vs `B = 200` Expression-Matched Nulls (`ext/D172`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d172_cptac_proteogenomic_cna_buffering_oos_summary.psv` holds `3866` rows with lowercase boolean `is_control` (`true`/`false`): `665` observed rows (`is_control == false`: `12` `partA_task_observed`, `3` `partA_pooled_observed`, `79` `partB_complex_gene_observed`, `566` `partB_background_gene` [per-gene non-complex observations enabling direct Mann-Whitney U recomputation from PSV], `4` `partB_family_summary`, `1` `partB_pooled_observed`) and `3201` matched-null / summary control rows (`is_control == true`: `600` `partA_pooled_null_draw` [`200` draws × `3` contrasts], `2400` `partA_task_null_draw` [`4` tasks × `200` draws × `3` contrasts], `1` `partB_background_summary`, `200` `partB_buffering_null_draw`; `0` duplicate key rows per `24-1`); filter `is_control == false` (and `record_type` by table) before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-02 — changed: **`02-1`** (adapted to the multi-modal proteogenomic bridge by reporting BOTH the reverse ablation `M2 - M1` [`+mRNA` over `Protein`] AND forward ablation `M2 - M0` [`+Protein` over `mRNA`] plus dual-alpha block-Ridge `M2b - M2` up front in Section 1, naming the strongest single-modality comparator first per `18-1` and ordering Table 2 with `M1`/`M2-M1` first; explicit `26-3` provenance: `luad_cptac_2020` and `paad_cptac_2021` are reused human cohorts whose MS protein profiles were queried in `D64` and mRNA/CNA profiles across `D51`–`D164`, whereas the `32`-gene dual-modality ablation panel `INPUT_SIGNALING_32`, disjoint `CellCycle_MS_6p` and `ECM_Stroma_MS_6p` targets with fold-internal target z-scoring, and the `79`-subunit obligate-complex DNA CNA buffering panel are newly tested here), **`30-1`** (declared ONE primary metric per part up front before computation: `5`-fold held-out patient CV Spearman `Δρ` in Part A and `buffering_index = ρ(CNA, mRNA) - ρ(CNA, Protein)` in Part B, keeping `R²` secondary), **`28-1`/`24-3`/`30-4`** (zero new conformal arms, zero flat 5-gene curated axes, zero sheaf/FGW/Mobius operators); not changed: **`02-2`** (no `GSE203612` Visium spatial slides in `D172`), **`02-3`** (no spatial ligand-receptor hypergraph evaluated in `D172`), **`02-4`** (no `.lean` files in `D172`; the `D113`/`D117` owner patch reference belongs to the Lean 4 track).

## Rule commit seen

Rule commit seen: `0977010320e022574a0fd2405f733cecfd8b3233`

## Files opened

- `results/ext_d168_ccle_somatic_mutation_perturbation_oos_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Executive Headline — Part A Held-Out OOS `mRNA vs Mass-Spec Protein` Ablation First (`28-5`, `02-1`, `30-1`, `18-1`, `19-3`)

- **Declared Primary Metric (`30-1`):** `5`-fold patient CV held-out Spearman **`Δρ`** across **`4` proteogenomic tasks** (`luad_cptac_2020` `n = 110` and `paad_cptac_2021` `n = 140` × strictly disjoint `CellCycle_MS_6p` and `ECM_Stroma_MS_6p` targets, with BOTH input features and multi-gene targets standardized strictly on `tr_idx` inside ONE shared top-level leak-free `fit_predict_single_fold(...)`; secondary metric: held-out `R²`).
- **Strongest Single-Modality Comparator (`18-1`, named FIRST):** **`M1_Protein_Only`** achieves pooled `4`-task held-out Spearman `mean ρ = +0.6495` (`M1_Protein_Only` `mean ρ = +0.6495`, secondary `mean R² = +0.4811`; `M0_mRNA_Only` `mean ρ = +0.6489`, secondary `mean R² = +0.4361`).
- **Reverse Ablation (`02-1`, `+mRNA` over `Protein`: `M2_mRNA_Plus_Protein_Iso - M1_Protein_Only`):** Adding the `32` genes' mRNA onto `M1_Protein_Only` shifts pooled `4`-task Spearman `ρ` from `+0.6495` to **`+0.7071`**, for **`mean Δρ(M2 - M1) = +0.05767`** (`median Δρ = +0.04758`, `SD = 0.04117`, `M2 > M1` on **`4/4`** tasks; against `B = 200` expression-matched random `32`-gene sets [null `mean = +0.03342`, `SD = 0.02096`, max = `+0.09691`]: **`p = 0.13930 (#28/201)`**, `q_BH = 0.41791` across the `3`-contrast pooled BH-FDR family).
- **Forward Ablation (`+Protein` over `mRNA`: `M2_mRNA_Plus_Protein_Iso - M0_mRNA_Only`):** Adding the `32` genes' MS protein abundance onto `M0_mRNA_Only` shifts pooled `4`-task Spearman `ρ` from `+0.6489` to **`+0.7071`**, for **`mean Δρ(M2 - M0) = +0.05823`** (`median Δρ = +0.06305`, `SD = 0.01496`, `M2 > M0` on **`4/4`** tasks; against `B = 200` expression-matched random `32`-gene sets [null `mean = +0.07494`, `SD = 0.02364`, max = `+0.15357`]: **`p = 0.76617 (#154/201)`**, `q_BH = 0.97512` across the `3`-contrast pooled BH-FDR family).
- **Dual-Alpha Block-Ridge Check (`M2b_mRNA_Plus_Protein_DualAlpha - M2_mRNA_Plus_Protein_Iso`):** Allowing independent L2 penalties `(α_mrna, α_prot)` per modality shifts pooled `4`-task Spearman `ρ` from `+0.7071` to **`+0.6910`**, for **`mean Δρ(M2b - M2) = -0.01611`** (`median Δρ = -0.01564`, `SD = 0.00760`, `M2b > M2` on **`0/4`** tasks; against `B = 200` matched nulls [null `mean = -0.00330`, `SD = 0.00711`]: **`p = 0.97512 (#196/201)`**, `q_BH = 0.97512`).
- **Signaling-Panel Specificity vs `B = 200` Expression-Matched Random `32`-Gene Sets (Absolute Held-Out `ρ`):** `M1_Protein_Only` observed `+0.6495` vs null `+0.7254` (p = 0.93035 (#187/201)); `M0_mRNA_Only` observed `+0.6489` vs null `+0.6839` (p = 0.80100 (#161/201)); `M2_Iso` observed `+0.7071` vs null `+0.7588` (p = 0.90050 (#181/201)); `M2b_DualAlpha` observed `+0.6910` vs null `+0.7555` (p = 0.92537 (#186/201)).

### 2. Per-Task Part A Table (`4` Tasks × `3` Contrasts = `12`-Test BH-FDR Family; Strongest Baseline `M1` & Reverse `M2-M1` First per `18-1` / `02-1`)

| Cohort (`n`) | Target | `ρ(M1 Prot)` | `ρ(M0 mRNA)` | `ρ(M2 Iso)` | `ρ(M2b Dual)` | `Δρ(M2-M1)` (`p`, `q_12`) | `Δρ(M2-M0)` (`p`, `q_12`) | `Δρ(M2b-M2)` (`p`, `q_12`) |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| `luad_cptac_2020` (`110`) | `CellCycle_MS_6p` | `+0.7799` | `+0.7800` | `+0.8166` | `+0.8059` | `+0.0367` (`0.5572`, `q=0.9403`) | `+0.0366` (`0.6269`, `q=0.9403`) | `-0.0107` (`0.7861`, `q=0.9433`) |
| `luad_cptac_2020` (`110`) | `ECM_Stroma_MS_6p` | `+0.5620` | `+0.5224` | `+0.5826` | `+0.5620` | `+0.0206` (`0.4726`, `q=0.9403`) | `+0.0602` (`0.7114`, `q=0.9433`) | `-0.0206` (`0.9154`, `q=0.9950`) |
| `paad_cptac_2021` (`140`) | `CellCycle_MS_6p` | `+0.5080` | `+0.5571` | `+0.6229` | `+0.6142` | `+0.1149` (`0.0597`, `q=0.7164`) | `+0.0659` (`0.5672`, `q=0.9403`) | `-0.0087` (`0.5572`, `q=0.9403`) |
| `paad_cptac_2021` (`140`) | `ECM_Stroma_MS_6p` | `+0.7479` | `+0.7362` | `+0.8064` | `+0.7819` | `+0.0585` (`0.1194`, `q=0.7164`) | `+0.0702` (`0.5622`, `q=0.9403`) | `-0.0245` (`0.9950`, `q=0.9950`) |
| **POOLED MEAN (`250`)** | **All `4` tasks** | **`+0.6495`** | **`+0.6489`** | **`+0.7071`** | **`+0.6910`** | **`+0.0577`** (`q_3=0.4179`) | **`+0.0582`** (`q_3=0.9751`) | **`-0.0161`** (`q_3=0.9751`) |

### 3. Part B — Post-Transcriptional Stoichiometric Protein Buffering of DNA Copy-Number Alterations (`luad_cptac_2020`, `n = 109` 3-Way Complete Tumors)

- **Headline Stoichiometric Buffering Result (Goncalves et al. 2017, *Cell Systems* 5(4):386-398):** Across **`79` complete obligate multi-subunit protein-complex subunits** (`Ribosome 60S RPL + Ribosome 40S RPS + 26S Proteasome PSM + Chaperonin CCT`, 100% complete CNA + mRNA + MS Protein with non-zero CNA variance across `n = 109` `luad_cptac_2020` tumors; `1` sample `C3L-01890` absent from GISTIC CNA), DNA copy-number drives mRNA abundance strongly (`mean ρ(CNA, mRNA) = +0.4119`) but is sharply attenuated at mass-spec protein abundance (`mean ρ(CNA, Protein) = +0.0398`, `mean ρ(mRNA, Protein) = +0.1859`), yielding **`mean buffering_index = +0.3721`** (`median = +0.3563`, `79/79` = `100.0%` positive).
- **Expression-Matched Non-Complex Null & Background Comparator:** Across `566` complete non-complex protein-coding background genes, `mean ρ(CNA, mRNA) = +0.3030`, `mean ρ(CNA, Protein) = +0.1858`, `mean ρ(mRNA, Protein) = +0.5705`, and **`mean buffering_index = +0.1172`** (`median = +0.0972`), giving excess buffering **`Δbuffering = +0.2549`** (two-sided Mann-Whitney U `p = 1.699e-29`). Against **`B = 200` expression-matched random `79`-gene non-complex draws** (null `mean buffering_index = +0.1431`, `SD = 0.0138`, max = `+0.1802`), obligate multi-subunit complexes attain **`p <= 1/201 (0.00498, floor set by B=200)`**.

| Complex Family | `n` Genes | `mean ρ(CNA, mRNA)` | `mean ρ(CNA, Protein)` | `mean ρ(mRNA, Protein)` | `mean Buffering` | `median Buffering` | `% Positive` | Two-Sided MWU `p` (`q_BH`, `4`-family) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `Ribosome_60S_RPL` | `38` | `+0.4223` | `+0.0313` | `+0.1724` | `+0.3910` | `+0.3805` | `100.0%` | `4.136e-17` (`q=1.654e-16`) |
| `Ribosome_40S_RPS` | `29` | `+0.3505` | `+0.0186` | `+0.1601` | `+0.3318` | `+0.3161` | `100.0%` | `1.104e-10` (`q=2.208e-10`) |
| `Proteasome_26S_PSM` | `10` | `+0.5561` | `+0.1400` | `+0.2651` | `+0.4161` | `+0.3845` | `100.0%` | `3.208e-06` (`q=4.277e-06`) |
| `Chaperonin_CCT` | `2` | `+0.3843` | `+0.0067` | `+0.4189` | `+0.3776` | `+0.3776` | `100.0%` | `2.191e-02` (`q=2.191e-02`) |
| **`All_Obligate_Complexes`** | **`79`** | **`+0.4119`** | **`+0.0398`** | **`+0.1859`** | **`+0.3721`** | **`+0.3563`** | **`100.0%`** | **`1.699e-29`** (matched null: **`p <= 1/201 (0.00498, floor set by B=200)`**) |
| `NonComplex_Background` (`partB_background_gene` in PSV) | `566` | `+0.3030` | `+0.1858` | `+0.5705` | `+0.1172` | `+0.0972` | `77.6%` | comparator |

### 4. Live cBioPortal Provenance (`15-3`, `26-3`) & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Live cBioPortal (`User-Agent: Python-urllib/3.11`, `pageSize = 10000`, `truncated = False`, `seed = 172202612`):** `luad_cptac_2020`: `clinicalDataType = PATIENT` returned `1746` rows across `1` page (`truncated = False`), `clinicalDataType = SAMPLE` returned `4686` rows across `1` page (`truncated = False`), `mRNA ∩ Protein = 110` tumors, `CNA ∩ mRNA ∩ Protein = 109` tumors (excluding `C3L-01890` with `0` GISTIC records); `paad_cptac_2021`: `clinicalDataType = PATIENT` returned `2309` rows across `1` page (`truncated = False`), `clinicalDataType = SAMPLE` returned `3480` rows across `1` page (`truncated = False`), `mRNA ∩ Protein = 140` tumors.
- **Background Pools (Live `/api/genes?pageSize=1500&pageNumber=0`, protein-coding, strictly disjoint from inputs/targets/complex prefixes):** Part A dual-cohort paired background = **`466` genes**; Part B LUAD 3-way CNA+mRNA+Protein non-complex background = **`566` genes**.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Live cBioPortal paginated clinical-data (PATIENT & SAMPLE, truncated=False, 15-3) and paired sample intersections (LUAD n=110/109 CNA-complete, PAAD n=140) | `PASS` |
| `F2` | Falsifiable (`counted`) | Strict gene-set disjointness (input 32, target 12, complex panel, and background pools >= 350 genes each) | `PASS` |
| `F3` | Falsifiable (`counted`) | Expression-matching sanity: Part A matched null mean mRNA within 0.5 log-units of observed signaling panel AND Part B high-expression-stratified null shifted > +0.5 log-units above overall non-complex background | `PASS` |
| `F4` | Falsifiable (`counted`) | Real test-fold perturbation leakage sentinel (+1000-sigma test perturbation through shared fit_predict_single_fold gives 0.0 train-param diff across M0/M1/M2/M2b) | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between SVD LOO-GCV Ridge and sklearn.linear_model.RidgeCV across all 60 fold fits (max |diff| < 1e-10, 100% alpha match) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | PSV-to-JSON independent recomputation parity across ALL 3 pooled Part A nulls, ALL 12 per-task Part A nulls + q_12 BH-FDR, Part B buffering null, AND Part B pooled + 4-family MWU p/q (max |delta| < 1e-5, 0 rank mismatches, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths in embedded script and valid 64-hex SHA-256 self-digest | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Buffering index rho(CNA,mRNA) - rho(CNA,Protein) is exact anti-symmetric difference | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Dual-alpha block Ridge normal matrix determinant (g1+a1)*(g2+a2) > 0 for positive penalties | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) with B=200 and 1 <= r <= 201 satisfies 1/201 <= p <= 1 | `PASS` |
| `S4` | Z3 (`counted_in_falsifiable_tally=False`) | Forward and reverse ablation contrasts satisfy (M2 - M0) - (M2 - M1) == M1 - M0 | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Dual-alpha incremental contrast telescopes: (M2b - M0) == (M2 - M0) + (M2b - M2) | `PASS` |
| `S6` | SymPy (`counted_in_falsifiable_tally=False`) | Centered Ridge LOO leverage residual satisfies 1 - ((1-1/n)*s^2/(s^2+a) + 1/n) == (1-1/n)*a/(s^2+a) | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Bounded Spearman correlations in [-1, 1] guarantee buffering_index in [-2, 2] | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjustment satisfies p_i <= min(1, p_i * m / rank) <= 1 for 1 <= rank <= m | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Real test-fold perturbation leakage sentinel (`F4`, perturbing both `X_te` and `Y_te_raw`): `max_train_param_diff = 0.00e+00`. `sklearn.linear_model.RidgeCV` vs SVD LOO-GCV parity (`F5`): `max |diff| = 1.03e-14`, `60/60` identical alphas. Full PSV-to-JSON recomputation parity (`F7`, including all `2400` per-task null draws and `566` Part B background genes): `max |delta| = 2.54e-12`, `rank_mismatches = 0`. Embedded script SHA-256: `fed50e3755de1101217669fe1186538cbb8c282b792fcab92c8e132611196eaa`.

## Opposite findings

1. **Part A Cross-Modality Complementarity Is Genome-Wide Rather Than Signaling-Panel-Specific (`B = 200` Matched Nulls):** Although combining mRNA and MS protein (`M2_mRNA_Plus_Protein_Iso`, `mean ρ = +0.7071`) lifts `M0_mRNA_Only` (`+0.6489`) by `mean Δρ(M2 - M0) = +0.0582` (`4/4` tasks) AND lifts `M1_Protein_Only` (`+0.6495`) by reverse `mean Δρ(M2 - M1) = +0.0577` (`4/4` tasks), expression-matched random `32`-gene sets achieve equal or higher held-out performance (null `M2` `mean ρ = +0.7588`, rank `181/201`; null `Δρ(M2 - M0) = +0.0749`, rank `154/201`, `p = 0.7662`; null `Δρ(M2 - M1) = +0.0334`, rank `28/201`, `p = 0.1393`). Thus, in bulk CPTAC tumors, mRNA + MS protein complementarity is a genuine genome-wide property rather than an effect specific to the `32` canonical signaling genes, and because both targets (`CellCycle_MS_6p`, `ECM_Stroma_MS_6p`) are MS-protein pathway scores, `M1_Protein_Only` also shares the LC-MS measurement platform with the target.
2. **Dual-Alpha Block-Ridge (`M2b`) Underperforms Isotropic Ridge (`M2`) at `n = 110..140`:** Selecting two independent block penalties `(α_mrna, α_prot)` over a `49`-point grid lowers pooled held-out Spearman `ρ` from `+0.7071` to `+0.6910` (`mean Δρ(M2b - M2) = -0.01611`, `0/4` tasks positive, p = 0.97512 (#196/201)), reflecting extra tuning variance at moderate tumor sample sizes.
3. **Part B Single-Cohort GISTIC Scope, Ribosomal Expression-Ceiling Bound & `CCT` Coverage:** Discrete GISTIC CNA (`luad_cptac_2020_gistic`) is available on `luad_cptac_2020` (`n = 109` 3-way complete; `1` tumor `C3L-01890` lacks GISTIC calls) but not as a discrete GISTIC profile on `paad_cptac_2021`, so Part B is a single-cohort human LUAD test. Because cytosolic ribosomal subunits (`RPL*`/`RPS*`) are among the most abundantly transcribed human mRNAs (`complex mean log2-mRNA = 7.58`, max `10.34`), even top-quantile expression-matched non-complex draws (`mean log2-mRNA = 6.45` vs overall non-complex background `4.02`) sit below the ribosomal transcription ceiling — though higher expression in non-complex genes shifts null buffering only slightly (from `+0.1172` overall to `+0.1431`, max `+0.1802` vs observed `+0.3721`). Finally, only `2/8` `Chaperonin_CCT` subunits (`CCT3, CCT8`) and `10/31` `Proteasome_26S_PSM` subunits have `109/109` complete MS protein values in `luad_cptac_2020_protein_quantification` (limiting single-family power for `Chaperonin_CCT` alone, whereas `Ribosome_60S_RPL` [`n = 38`], `Ribosome_40S_RPS` [`n = 29`], and `Proteasome_26S_PSM` [`n = 10`] drive the pooled `n = 79` complex result).

## Exploratory

- **Scope & Research-Only Notice:** `D172` is a `not human-checked`, strictly exploratory computational research package analyzing live public human `CPTAC-LUAD` (`luad_cptac_2020`) and `CPTAC-PAAD` (`paad_cptac_2021`) multi-omics profiles. Zero clinical, diagnostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `336.20s`.

## Corrections after review

*Round REV-2026-12-07-03, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** `luad_cptac_2020` has `110` samples and `paad_cptac_2021` `140` on cBioPortal; for `RPL3` the copy-number to mRNA Spearman is `0.3975` on the `109` complete tumours, as in the PSV; Part B recomputes from the `79` gene rows to `buffering_index` mean `+0.3721` (median `+0.3563`, `79/79` positive), `ρ(CNA, mRNA) = +0.4119`, `ρ(CNA, Protein) = +0.0398`, `ρ(mRNA, Protein) = +0.1859`; Part A pooled `Δρ` and empirical `p` values match the text.
- **Reading:** Part A is a null (`M2 - M1`, `p = 0.139`; random `32`-gene panels do better than the signalling panel, `p` up to `0.93`). Part B reproduces a known result (protein buffering of copy-number changes in obligate complexes); it is a recovery of a published association on a reused cohort, not a new finding.
- **Reuse (`26-3`):** both cohorts were used in earlier packages (disclosed by the writer).
- **Not re-run:** the Part A ridge fits and the `200` Part B null draws from the raw matrices.
