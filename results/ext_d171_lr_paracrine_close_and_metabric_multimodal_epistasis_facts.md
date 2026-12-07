# Loop D171 Facts — Formal Written Closure & Exact Noncentral-`t` Power Analysis of the 100-µm Spatial Paracrine LR Family (`D167`, `02-3`) and Live `METABRIC` Multi-Modal Breast Tumor Benchmark (`brca_metabric`: Somatic Mutation + Discrete CNA + `40`-Gene mRNA Reverse & Forward Ablation, Isotropic vs Dual-Alpha Ridge, `B = 200` Matched DNA Nulls) (`ext/D171`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d171_lr_paracrine_close_and_metabric_multimodal_epistasis_summary.psv` holds `1033` rows with lowercase boolean `is_control` (`true`/`false`): `33` primary rows (`is_control == false`: `1` `spatial_lr_closure_02_3`, `4` `spatial_lr_power_02_3`, `5` `metabric_pooled_contrast`, `3` `metabric_pooled_dna_null_summary`, `4` `metabric_target_model_scores`, `4` `metabric_target_contrasts`, `12` `metabric_driver_freq`) and `1000` frequency-matched random `12`-gene `(Mut12 + CNA12)` null control rows (`is_control == true`: `200` `metabric_pooled_dna_null_draw` + `800` `metabric_per_target_dna_null_draw`; `0` duplicate key rows per `24-1`); filter `is_control == false` before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-02 — changed: **`02-3`**: computed exact paired noncentral-`t` 80%-power `MDE_80` and `N_req` for `Δρ = +0.02` and `+0.05` directly from `origin/main` (`D167` PSV & JSON, `N = 5` patients / `N = 8` triplets) and formally **CLOSED IN WRITING** (writer-side close, not an owner decision) the 100-µm legacy ST spot-level paracrine LR family; **`02-2`**: performed ZERO further `GSE203612` patient-identity audits (zero `GSE203612` data in `D171`); **`02-1`**: named the reverse ablation FIRST (`M2_Iso - M1_DNA24` and `M2b_DualAlpha - M1_DNA24`: does `40`-gene mRNA add over `Mutation + CNA`?) on our genuinely new live `METABRIC` (`brca_metabric`) human breast tumor benchmark (`1866` patients across `4` clinical/biological phenotypes) alongside forward ablation (`M2 - M0_RNA40`) and dual-alpha `(α_rna, α_dna)` Ridge; not changed: **`02-4`** (asks to name the exact `origin/main` file paths for `D113` and `D117` without touching `lean/`; `D171` is a Python spatial/METABRIC package with no Lean files).

## Rule commit seen

Rule commit seen: `0977010320e022574a0fd2405f733cecfd8b3233`

## Files opened

- `results/ext_d167_fresh_pdac_gse111672_spatial_lr_hypergraph_summary.psv`
- `results/ext_d167_fresh_pdac_gse111672_spatial_lr_hypergraph.json`
- `results/ext_d168_ccle_somatic_mutation_perturbation_oos.json`
- `results/ext_d166_gse203612_patient_audit_sheaf_transport_close_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Part A (`02-3` & `02-2`) — Formal Written Closure & Exact Noncentral-`t` Power Table for the 100-µm Spatial Paracrine LR Family (`D167`, `GSE111672`)

- **Formal Written Closure (`02-3`; Writer-Side Methodological Close, Not an Owner Decision):** Recomputing directly from `origin/main` (`D167` PSV, max parity diff vs `D167` JSON = `1.23e-07`), the 100-µm legacy ST spot-level paracrine ligand–receptor family is **FORMALLY CLOSED IN WRITING** (zero new 100-µm ST paracrine LR runs planned):
  1. On `N = 5` independent PDAC patients (`PDAC-A/PDAC-B/PDAC-D/PDAC-E/PDAC-G`), cognate paracrine `M2_CognateLR` (`+0.16747`) **loses** to the strongest non-null comparator `M1_NbrReceptor` (`+0.18296`) on **`5/5` patients** (`mean Δρ = -0.01550`, `median -0.01613`, paired `SD = 0.00852`, matched spatial null `p = 0.31343 (rank #63/201)`), with exact two-sided paired noncentral-`t` 80%-power **`MDE_80 = ±0.01434`** (`N_req(+0.02) = 4` patients, `N_req(+0.05) = 3` patients) and against `M0_Autocrine` (`+0.16480`, `mean Δρ = +0.00266`, `paired SD = 0.01330`) **`MDE_80 = ±0.02238`** (`N_req(+0.02) = 6` patients, `N_req(+0.05) = 3` patients).
  2. At `N = 5` patients, the two-sided signed-rank Wilcoxon test has discrete minimum attainable `p = 2/2^5 = 0.0625 > 0.05`, giving **0% nonparametric power** at `α = 0.05` regardless of effect size. Across `N = 8` triplets, `MDE_80` inflates to **`±0.05760`** (`M2 - M1`, `N_req(+0.02) = 51`) and **`±0.03659`** (`M2 - M0`, `N_req(+0.02) = 22`). Combined with 100-µm multicellular spot mixing (where sender and receiver cells coexist inside a single spot), further 100-µm ST paracrine LR iterations are closed.
  3. **`02-2` Acknowledgment:** Zero further `GSE203612` patient-identity audits are conducted here (`0` `GSE203612` files or slides in `D171`).

| Contrast ID (`D167` `origin/main`) | Scope (`N`) | Contrast | Mean `Δρ` (`Med`) | Paired `SD` | Wins | Wilcoxon `p` (`q_BH`, `m=4`) | Exact `MDE_80` (`α=0.05`) | `N_req(+0.02)` (`Pwr@N`) | `N_req(+0.05)` (`Pwr@N`) |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| `M2_vs_M1_N5_patients` | `N=5 patients (PDAC-A/B/D/E/G)` | `M2_CognateLR - M1_NbrReceptor` | `-0.01550` (`-0.01613`) | `0.00852` | `0/5` | `0.06250` (`q=0.25000`) | **`±0.01434`** | `4` (`pwr=96.9%`) | `3` (`pwr=100.0%`) |
| `M2_vs_M0_N5_patients` | `N=5 patients (PDAC-A/B/D/E/G)` | `M2_CognateLR - M0_Autocrine` | `+0.00266` (`+0.00709`) | `0.01330` | `3/5` | `0.62500` (`q=0.83333`) | **`±0.02238`** | `6` (`pwr=71.3%`) | `3` (`pwr=100.0%`) |
| `M2_vs_M1_N8_triplets` | `N=8 canonical PDAC triplets` | `M2_CognateLR - M1_NbrReceptor` | `-0.01550` (`-0.02349`) | `0.04983` | `3/8` | `0.38281` (`q=0.76562`) | **`±0.05760`** | `51` (`pwr=16.6%`) | `10` (`pwr=68.4%`) |
| `M2_vs_M0_N8_triplets` | `N=8 canonical PDAC triplets` | `M2_CognateLR - M0_Autocrine` | `+0.00266` (`+0.00557`) | `0.03165` | `5/8` | `0.84375` (`q=0.84375`) | **`±0.03659`** | `22` (`pwr=34.0%`) | `6` (`pwr=96.7%`) |

### 2. Part B Executive Headline — Live `METABRIC` (`brca_metabric`, `1866` Breast Tumors): Reverse Ablation FIRST (`02-1`), Forward Ablation vs `B = 200` Matched DNA Nulls, and Dual-Alpha Ridge

- **Declared Primary Metric (`30-1`):** `5`-fold patient `KFold` (`0` patient overlap across folds) held-out Spearman **`Δρ`** across `4` disjoint breast tumor phenotype targets (`NPI`, `TUMOR_SIZE`, `LYMPH_NODES_EXAMINED_POSITIVE`, `ER_STATUS`), strictly leak-free via one shared top-level `fit_predict_single_fold(...)` exercised identically by CV, `B = 200` nulls, and the real test-perturbation leakage sentinel `F4` (`max_train_param_diff = 0.00e+00`). Secondary metrics: held-out `R²` and `ER_STATUS` `AUROC`.
- **Strongest Non-Null Single-Modality Baseline (`18-1`, named FIRST):** **`M0_RNA40_Only`** (`40` canonical signaling mRNA genes) achieves pooled `4`-target **`mean ρ = +0.3568` (`median +0.2992`**; secondary `mean R² = +0.1941`; `ER_STATUS` `AUROC = 0.9573`), clearly above **`M1_DNA24_Mut12_CNA12_Only`** (`12` binary driver mutations + `12` discrete GISTIC CNAs: `mean ρ = +0.2705`, `median +0.2196`, `mean R² = +0.1288`, `ER_STATUS` `AUROC = 0.8924`; sub-ablations: `M1a_DriverMut12_Only` `mean ρ = +0.2192`, `M1b_DriverCNA12_Only` `mean ρ = +0.2414`).
- **HEADLINE 1 — Reverse Ablation FIRST (`02-1`: Does `40`-gene mRNA add over `12` Driver Mutations + `12` Driver CNAs?):**
  - **`M2_Iso - M1_DNA24`:** Adding `40`-gene signaling mRNA onto `M1_DNA24` lifts pooled `4`-target held-out `ρ` from `mean +0.2705` to **`mean +0.3574` (`median +0.3012`)**, for **`mean Δρ(M2_Iso - M1_DNA24) = +0.08692`** (`median +0.08876`, paired `SD = 0.01734`, wins **`4/4`** targets, exact two-sided Wilcoxon `p = 0.12500` [discrete `N = 4` floor `0.125`], `q_BH = 0.31250` across `m = 5` contrasts).
  - **`M2b_DualAlpha - M1_DNA24`:** With independent `(α_rna, α_dna)` block shrinkage (`273` pairs via exact LOO-GCV), `M2b_DualAlpha` reaches **`mean ρ = +0.3580` (`median +0.2968`)** (`ER_STATUS` `AUROC = 0.9639`), for **`mean Δρ(M2b_Dual - M1_DNA24) = +0.08753`** (`median +0.08438`, paired `SD = 0.01318`, wins **`4/4`** targets, Wilcoxon `p = 0.12500`, `q_BH = 0.31250`).
- **HEADLINE 2 — Forward Ablation (`M2 - M0_RNA40` & `M2b - M0_RNA40`: Does `Mutation + CNA` add over `40`-gene mRNA? Audited Against `B = 200` Matched DNA Nulls):**
  - **`M2_Iso - M0_RNA40`:** Adding `12` driver mutations + `12` driver CNAs onto `M0_RNA40_Only` yields pooled **`mean Δρ(M2_Iso - M0_RNA40) = +0.00056`** (`median +0.00192`, paired `SD = 0.00808`, wins **`2/4`** targets, Wilcoxon `p = 1.00000`, `q_BH = 1.00000`). Against **`B = 200` mutation-frequency-matched random `12`-gene `(Mut12 + CNA12)` sets from `METABRIC_173`** (null pooled `mean Δρ = -0.00051`, `SD = 0.00392`, max `+0.00916`), observed `M2_Iso - M0_RNA40` attains **`p = 0.39303 (rank #79/201)`** (`q_BH = 0.39303` across `m = 3` pooled null tests; per-target `q_BH < 0.05`: `0/4` across `m = 4`, `0/4` on the `1/201` floor).
  - **`M2b_DualAlpha - M0_RNA40`:** With dual-alpha `(α_rna, α_dna)` block shrinkage, pooled **`mean Δρ(M2b_Dual - M0_RNA40) = +0.00118`** (`median +0.00134`, paired `SD = 0.00711`, wins **`3/4`** targets, Wilcoxon `p = 0.62500`, `q_BH = 1.00000`). Against the `B = 200` matched DNA null (null pooled `mean Δρ = +0.00079`, `SD = 0.00228`, max `+0.00801`), observed `M2b_Dual - M0_RNA40` attains **`p = 0.38806 (rank #78/201)`** (`q_BH = 0.39303`; per-target `q_BH < 0.05`: `0/4`, `0/4` on the `1/201` floor).
  - **DNA-Only Driver Specificity (`M1_DNA24_Only` vs `B = 200` Matched DNA Null):** Observed pooled `M1_DNA24` (`mean ρ = +0.27050`) vs matched random `12`-gene `(Mut12 + CNA12)` null (`mean ρ = +0.19343`, `SD = 0.02720`, max `+0.25917`): **`p <= 1/201 (0.00498, floor set by B=200)`** (`q_BH = 0.01493`). Per-target `M1_DNA24` vs matched null (`m = 4` BH-FDR: `2/4` at `q_BH < 0.05`, `2/4` on the `1/201` floor): `NPI`: `ρ = +0.3568` vs null `+0.2264` (`p <= 1/201 (0.00498, floor set by B=200)`, `q_BH = 0.0100`); `TUMOR_SIZE`: `ρ = +0.0680` vs null `+0.0812` (`p = 0.70149 (rank #141/201)`, `q_BH = 0.7015`); `LYMPH_NODES_EXAMINED_POSITIVE`: `ρ = +0.0824` vs null `+0.0524` (`p = 0.12438 (rank #25/201)`, `q_BH = 0.1658`); `ER_STATUS`: `ρ = +0.5748` vs null `+0.4137` (`p <= 1/201 (0.00498, floor set by B=200)`, `q_BH = 0.0100`).
- **HEADLINE 3 — Dual-Alpha vs Isotropic Multi-Modal Ridge (`M2b_Dual - M2_Iso`):** Giving DNA and RNA independent regularization shifts pooled `4`-target `ρ` by **`mean Δρ(M2b_Dual - M2_Iso) = +0.00061`** (`median -0.00019`, paired `SD = 0.00736`, wins **`2/4`**, exact Wilcoxon `p = 1.00000`, `q_BH = 1.00000`).

### 3. Live `METABRIC` Provenance (`15-3`) & Per-Target `5`-Fold Patient CV Results

- **Live cBioPortal (`brca_metabric`, `User-Agent: Python-urllib/3.11`, `seed = 202612071`):** Paginated clinical-data (`pageSize = 10000`): `clinicalDataType = SAMPLE` returned `27868` rows across `3` pages (`truncated = False`); `clinicalDataType = PATIENT` returned `51528` rows across `6` pages (`truncated = False`). Sample list `brca_metabric_3way_complete` holds **`1866` samples = `1866` unique patients** (1:1 mapping; `0` patient overlap across all `5`-fold CV splits).
- **Sequencing Panel & Matched Null Pool:** `METABRIC_173` (`173` targeted genes); `12` breast/pan-cancer drivers have mean mutation frequency `11.71%` (median `6.73%`; top drivers `PIK3CA` `795/1866` `42.6%`, `TP53` `659/1866` `35.3%`). Disjoint non-driver, non-`INTERACTOME_40` background pool with `100%` complete CNA: **`157` genes** (mean matched-null mutation frequency across `B = 200` draws = `4.69% ± 0.59%`).

| Target (`Kind`) | `n` | `ρ(M1 DNA24)` (`Mut / CNA`) | `ρ(M0 RNA40)` | `ρ(M2 Iso)` | `ρ(M2b Dual)` | `Δρ(M2-M1)` (Rev) | `Δρ(M2b-M1)` (Rev) | `Δρ(M2-M0)` (Fwd, Null `p, q_BH m=4`) | `Δρ(M2b-M0)` (Fwd, Null `p, q_BH m=4`) | `Δρ(M2b-M2)` |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| `NPI` (`continuous`) | `1866` | `+0.3568` (`Mut +0.294` / `CNA +0.317`) | `+0.4318` | `+0.4358` | `+0.4344` | `+0.0790` | `+0.0776` | `+0.0040` (`0.0697` (`#14/201`, `q=0.1393`)) | `+0.0027` (`0.0896` (`#18/201`, `q=0.1791`)) | `-0.0013` |
| `TUMOR_SIZE` (`continuous`) | `1846` | `+0.0680` (`Mut +0.038` / `CNA +0.072`) | `+0.1667` | `+0.1666` | `+0.1591` | `+0.0986` | `+0.0911` | `-0.0001` (`0.6816` (`#137/201`, `q=0.6915`)) | `-0.0076` (`0.8308` (`#167/201`, `q=0.8308`)) | `-0.0074` |
| `LYMPH_NODES_EXAMINED_POSITIVE` (`continuous`) | `1866` | `+0.0824` (`Mut +0.041` / `CNA +0.066`) | `+0.1590` | `+0.1488` | `+0.1591` | `+0.0664` | `+0.0767` | `-0.0103` (`0.6915` (`#139/201`, `q=0.6915`)) | `+0.0000` (`0.5323` (`#107/201`, `q=0.7098`)) | `+0.0103` |
| `ER_STATUS` (`binary`) | `1866` | `+0.5748` (`Mut +0.503` / `CNA +0.511`) | `+0.6699` | `+0.6785` | `+0.6795` | `+0.1037` | `+0.1047` | `+0.0087` (`0.0547` (`#11/201`, `q=0.1393`)) | `+0.0096` (`0.0299` (`#6/201`, `q=0.1194`)) | `+0.0009` |
| **POOLED (`4` targets)** | `1866` | **`+0.2705`** (`+0.219` / `+0.241`) | **`+0.3568`** | **`+0.3574`** | **`+0.3580`** | **`+0.0869`** | **`+0.0875`** | **`+0.0006`** (`p = 0.39303 (rank #79/201)`) | **`+0.0012`** (`p = 0.38806 (rank #78/201)`) | **`+0.0006`** |

### 4. Falsifiable Verification Checks (`8/8`) & Independent SymPy/Z3 Algebraic Specs (`8/8`, Separate Tally)

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Live METABRIC paginated clinical-data (SAMPLE & PATIENT, truncated=False, 15-3), 1866 1:1 patients, and 0 fold patient overlap | `PASS` |
| `F2` | Falsifiable (`counted`) | Part A exact D167 origin/main PSV recomputation parity (< 1e-5) across N=5 patients & N=8 triplets for 02-3 noncentral-t power & closure | `PASS` |
| `F3` | Falsifiable (`counted`) | Disjoint METABRIC_173 non-driver Mut+CNA background pool >= 120 complete genes (0 overlap with 12 drivers & 40 mRNA genes) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real test-fold perturbation leakage sentinel on NPI fold 0 exercising shared fit_predict_single_fold (max train-param diff == 0.0) | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between Gram-eigh isotropic/dual-alpha LOO-GCV Ridge and sklearn RidgeCV (max |diff| < 1e-10, 120/120 alpha matches, LOO(M2b) <= LOO(M2_Iso)) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | PSV-to-JSON independent disk recomputation parity (all 200 pooled null draws present, max |delta| < 1e-5, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths in embedded script and valid 64-hex SHA-256 self-digest | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Paired noncentral-t NCP = delta*sqrt(N)/sd doubles exactly when sample size quadruples (4N) | `PASS` |
| `S2` | Z3 (`counted_in_falsifiable_tally=False`) | Discrete two-sided signed-rank Wilcoxon floor at N=5 is 2/2^5 = 0.0625 > 0.05 (0% power at alpha=0.05) | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | Dual-alpha block penalty a_r*w_r^2 + a_d*w_d^2 matches isotropic penalty on gamma^(-1/2)-rescaled DNA block | `PASS` |
| `S4` | Z3 (`counted_in_falsifiable_tally=False`) | Reverse-vs-forward ablation identity: Delta(M2-M1_DNA) - Delta(M2-M0_RNA) == rho(M0_RNA) - rho(M1_DNA) | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Dual-alpha telescoping identity: Delta(M2b-M0) == Delta(M2_Iso-M0) + Delta(M2b-M2_Iso) | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | Exact empirical p = r/(B+1) satisfies 1/(B+1) <= p <= 1 for 1 <= r <= B+1 | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjusted q_i = min(1, p_i * m / i) satisfies p_i <= q_i <= 1 | `PASS` |
| `S8` | SymPy (`counted_in_falsifiable_tally=False`) | Discrete GISTIC CNA bound identity: (2 - c)*(2 + c) == 4 - c^2 >= 0 for c in [-2, +2] | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. `sklearn.linear_model.RidgeCV` vs Gram-eigh LOO-GCV parity (`F5`): `max |diff| = 1.51e-14`, `120/120` identical alphas, `all_dual_loo_le_iso_loo = True`. Leakage sentinel `F4` (`NPI` fold 0): `max_train_param_diff = 0.00e+00`, `max_heldout_pred_shift = 1252.29`. PSV-to-JSON disk recomputation (`F7`): `max |delta| = 1.35e-07`. Embedded script SHA-256: `3949e6a66b29c6a37a2bc15d969d78f225ec7790941ffcf8ac0051699be50fda`.

## Opposite findings

1. **Small Target-Family Nonparametric Power (`N = 4` Targets) & Low Absolute Predictability of Tumor Size / Nodal Burden:** Although `METABRIC` has large patient sample size (`N = 1866` patients), our phenotype family spans `4` targets (`NPI`, `TUMOR_SIZE`, `LYMPH_NODES_EXAMINED_POSITIVE`, `ER_STATUS`), where a two-sided signed-rank Wilcoxon test across `N = 4` targets has discrete floor `2/2^4 = 0.125 > 0.05`. Moreover, anatomical staging variables (`TUMOR_SIZE` and `LYMPH_NODES_EXAMINED_POSITIVE`) reflect diagnosis timing as much as tumor-intrinsic genomics, yielding far lower held-out `ρ` than receptor biology (`ER_STATUS`) or composite `NPI`.
2. **Asymmetry Between Reverse and Forward Multi-Modal Lift on Bulk Human Tumors:** Unlike `D168`'s `8`-drug targeted kinase-inhibitor cell-line panel (where somatic `BRAF`/`TP53`/`RB1` mutations added `+0.07928` over `40`-gene RNA on `origin/main`), on primary human breast tumors (`METABRIC`) `40`-gene signaling mRNA (`M0_RNA40_Only`, `mean ρ = +0.3568`) already absorbs most of the proliferative/luminal-basal transcriptional signal downstream of `TP53`/`PIK3CA`/`GATA3`/`ERBB2` alterations — so reverse ablation (`M2 - M1_DNA24 = +0.08692`, `M2b - M1_DNA24 = +0.08753`) is large while forward DNA lift over `40`-gene mRNA (`M2 - M0_RNA40 = +0.00056`, `M2b - M0_RNA40 = +0.00118`) is modest.
3. **`METABRIC_173` Targeted-Panel Mutation-Frequency Ceiling for Matched Nulls:** Because `PIK3CA` (`42.6%`) and `TP53` (`35.3%`) exceed the mutation frequency of every non-driver gene in the targeted `METABRIC_173` panel, the `B = 200` frequency-matched random `12`-gene `(Mut12 + CNA12)` sets have mean mutation frequency `4.69%` versus `11.71%` for the `12` canonical drivers (a structural bound of targeted breast-cancer sequencing panels, transparently reported).

## Exploratory

- **Scope & Research-Only Notice:** `D171` is a `not human-checked`, strictly exploratory computational research package providing a writer-side power/closure analysis of `D167` (`GSE111672`, `02-3`) and a live multi-modal human breast tumor benchmark (`brca_metabric`). Zero clinical, diagnostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `97.92s`.

## Corrections after review

*Round REV-2026-12-07-03, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** the four `MDE_80` values (`±0.01434`, `±0.02238`, `±0.05760`, `±0.03659`) recompute from the noncentral t (last digit within `1e-5`); the per-patient `D167` deltas on `main` give mean `-0.0155`, SD `0.00852`; live `brca_metabric` sample list `brca_metabric_3way_complete` has `1866` samples; `PIK3CA` `795` and `TP53` `659` mutated samples match; the pooled contrasts and null summaries in the PSV match the text (`M2 - M1_DNA24 = +0.08692`, `M2 - M0 = +0.00056`, null rank `79/201`).
- **`02-3` closed by the writer:** a written close with power for the `100`-µm spatial paracrine family. That is the writer's close, not an owner decision.
- **Reading:** mRNA adds `+0.087` over mutation and copy number (`4/4` targets, but `N = 4` caps the Wilcoxon at `p = 0.125`); mutation and copy number add nothing over mRNA (`+0.0006`, null `-0.0005`). `NPI` and `ER_STATUS` carry the `M1` specificity; `TUMOR_SIZE` and lymph nodes do not.
- **Not re-run:** the ridge fits from the raw matrices.
