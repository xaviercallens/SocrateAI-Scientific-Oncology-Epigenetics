# Loop D191 Facts — `CellGemma v2` CPU Mechanistic Diagnosis (`N = 244` Merged K562 Knockdowns), Self-Tested T4 GPU Handoff Runner, and `XHillock`-Style Bipolar HDC/VSA vs Directional Pathway Transfer on Fresh `brca_mbcproject_2022` RNA-seq (`ext/D191`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **Cohort Freshness (`05-4`):** `brca_mbcproject_2022` (`379` samples, `157` RNA-seq samples, `120` unique RNA patients → `116` complete 1:1 patients across `N = 8` clinical targets) has **`0` prior mentions** on `origin/main @ c0370d3`. **PSV Filter (`21-3` & `24-2`):** `ext_d191_cellgemma_v2_cpu_hdc_vsa_and_t4_handoff_summary.psv` holds `2482` data rows with lowercase `is_control` (`true`/`false`): `82` primary rows (`is_control == false`) and `2400` expression- and variance-matched null control rows (`is_control == true`, `B = 200` draws across all `12` universe × model scopes; `0` duplicate key violations); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / BH-FDR multiple-testing correction): applied across the `m = 12` Part B matched-null tests (`q_12`); `1/12` empirical p-values sit on the `1/201 = 0.00498` floor. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-12 (answering `12-1`, `12-2`, `12-3`, `12-4` plus cumulative `10-1`, `10-2`, `11-2`; off-main feedback memos are omitted from `## Files opened` because they are not on `origin/main @ c0370d3`) — changed: **`10-1` & `12-1`**: put the `B = 200` expression- and variance-matched random non-curated gene-set null FIRST in the headline, stated explicitly in sentence 1 what structure it removes and what it cannot refute, and printed the exact paired Wilcoxon `p` right beside the empirical permutation `p`; **`10-2`**: evaluated TWO hypervector dimensions (`D = 1024` vs `D = 4096`) AND TWO panel sizes (`K = 32` vs `K = 64`) and reported all four universes and whether the `0.05` outcome flips in sentence 1; **`11-2`**: read merged `#142` K562 files directly from `origin/main @ c0370d3` and reported `CellGemma (3 decodes) − LOO Observed Mean` FIRST in Part A (`-0.00549`, Wilcoxon `p = 1.068e-03`); **`12-3`**: explicitly listed the exact complete-patient filter chain for `brca_mbcproject_2022` (`379` total → `157` RNA-seq → `120` unique RNA patients → `116` complete across all `8` targets) in JSON, PSV, and prose; **`12-4`**: answered `REV-2026-12-07-12` here; not changed: **`12-2`** (governs evaluating `OrgaGemma` anatomical priors at `λ = 0` externally; `D191` evaluates `CellGemma` K562 perturbation recall and `XHillock` HDC/VSA transcriptomic transfer with zero `OrgaGemma` vascular priors, so `12-2` does not apply here).

## Rule commit seen

Rule commit seen: `c0370d334c0f2d9972e9c4c2b78cafce3a99660d`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/t4_confirm_k562_20261207_result.json`
- `results/t4_replicate_k562_cell0_20261207_result.json`
- `results/cellgemma_signature_bank_v1_manifest.json`
- `sim/cellgemma_decodes_preflight.py`
- `results/ext_d186_cellgemma_loo_audit_and_fresh_beataml_transfer.json`

## Search record

### 1. Executive Headline (`10-1` Matched-Structure Null FIRST, `10-2` Two-Dimension & Two-Size Sensitivity FIRST, `11-2` `CellGemma − LOO` FIRST)

- **PART B HEADLINE (`10-1` + `10-2` — Expression- & Variance-Matched Null FIRST, `D ∈ {1024, 4096}` × `K ∈ {32, 64}`):** On fresh `brca_mbcproject_2022` RNA-seq (`0` prior mentions on `origin/main`, `n = 116` complete 1:1 unique patients across `N = 8` clinical targets, exact two-sided Wilcoxon floor `2/2^8 = 0.00781 < 0.05`), our `B = 200` expression-mean- and variance-matched non-curated random protein-coding gene-set null (`1088` complete background genes) **removes panel cardinality (`K = 32` or `64`), baseline `log2(RSEM + 1)` expression level, and gene-expression variance**, while it **cannot refute broad breast-cancer subtype co-expression axes (e.g., proliferation/luminal co-regulation) shared with correlated background genes**; across ALL FOUR `(D, K)` universes in strictly leak-free patient-disjoint 5-fold CV, gradient-free bipolar **`M2_XHillock_HDC_VSA`** (`gene_hv ⊗ level_hv` bundled prototype readout): (1) at **`D = 1024, K = 32`** achieves mean OOF `R² = -0.00565` vs matched-null `-0.00794 ± 0.00653` (`ΔR² = +0.00229`, exact paired Wilcoxon **`p = 1.00000`**, empirical **`p = 0.38806 (78/201)`**, `q_12 = 0.38806`); (2) at **`D = 4096, K = 32`** achieves `R² = +0.00091` vs null `-0.00822 ± 0.00578` (`ΔR² = +0.00913`, exact Wilcoxon **`p = 0.54688`**, empirical **`p = 0.07463 (15/201)`**, `q_12 = 0.17910`); (3) at **`D = 1024, K = 64`** achieves `R² = +0.00081` vs null `-0.00539 ± 0.00554` (`ΔR² = +0.00619`, exact Wilcoxon **`p = 0.84375`**, empirical **`p = 0.13433 (27/201)`**, `q_12 = 0.21642`); (4) at **`D = 4096, K = 64`** achieves `R² = +0.00366` vs null `-0.00570 ± 0.00543` (`ΔR² = +0.00936`, exact Wilcoxon **`p = 0.84375`**, empirical **`p = 0.04975 (10/201)`**, `q_12 = 0.17910`) — the `0.05` matched-null outcome **FLIPS** between `D = 1024` and `D = 4096` and **FLIPS** between `K = 32` and `K = 64`; directly against linear Ridge baselines at `D = 4096, K = 64`, `M2_XHillock_HDC_VSA` **trails** `M0_Scalar_TopK` (`ΔR² = -0.01107`, exact Wilcoxon `p = 0.54688`) and vs `M1_Directional_Pathway` (`ΔR² = +0.01393`, exact Wilcoxon `p = 0.25000`).
- **PART A HEADLINE (`11-2` — Merged `#142` `CellGemma` K562 Diagnosis & T4 GPU Handoff, `CellGemma − LOO` FIRST):** Across `Pooled_244` unique merged K562 knockdowns (`Confirm_180` + `Cell0_64`, `overlap = 0`), **`CellGemma (3 decodes) − LOO Observed Mean`** is negative in every stratum: **`-0.00549`** (`95% CI [-0.00949, -0.00148]`, wins `90/244`, Wilcoxon **`p = 1.068e-03`**; `Confirm_180`: `-0.00468`; `Cell0_64`: `-0.00776`), while `CellGemma − mean_shift = +0.01027` (Wilcoxon `p = 9.213e-10`). **Why averaging more decodes alone fails:** BOTH the exact **Spearman–Brown** fit (`1/r(k)^2 = 26.1329 + 3.6488/k` → `r_∞ = 0.195617`, `r_∞ − LOO = -0.003392`) AND the **`1/k` linear gain fit** (`r_∞ = 0.195147`, `r_∞ − LOO = -0.003862`) remain strictly below `LOO = 0.199009`, and multi-cell diversity adds zero gain (`3cells − 3seeds = -0.000057`, `n = 40`). Consequently, we deliver a standalone, live self-tested (`CELLGEMMA_V2_T4_HANDOFF_SELFTEST: PASS (n=60, raw_cg_minus_loo=-0.29959, blend_minus_loo=+0.01312, gated_minus_loo=+0.01312)`) T4 GPU script `cellgemma_v2_t4_blend_gating_probe.py` (SHA-256 `f04c8de2d042b9fb...`) plus exact `LL-15` `nct` `MDE_80` power tables for `T4-Exp 1` (shrinkage blend), `T4-Exp 2` (zero-label confidence gating), and `T4-Exp 3` (low-temperature + 1-pass hidden-state Ridge probe).

### 2. Part A — Merged `CellGemma` (`N = 244`) Mechanistic Diagnosis & T4 GPU Handoff Spec

#### Table A1 — Decode Attenuation Asymptotes (`Cell0_64`, `k = 1, 2, 3 → ∞`) & Multi-Cell Diversity

| Fit / Quantity | Observed / Fit Params | Predicted `r(k=5)` | Asymptote `r(∞)` | `r(∞) − LOO (0.199009)` | Exceeds `LOO`? |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `Observed r(k=1,2,3)` | `r1=0.183251, r2=0.189087, r3=0.191248` | NA | NA | `-0.007761` (at `k=3`) | `False` |
| `Spearman_Brown (1/r^2 = a + b/k)` | `a=26.13293, b=3.64878` | `0.192941` | **`0.195617`** | **`-0.003392`** | `False` |
| `Linear_1_over_k (gain = a - b/k)` | `a=0.01278, b=0.01192` | `0.192763` | **`0.195147`** | **`-0.003862`** | `False` |
| `3cells − 3seeds (n=40)` | `95% CI [-0.002584, +0.002370]` | NA | `-0.000057` | Zero diversity gain | `False` |

#### Table A2 — Quartile Heterogeneity Across `Pooled_244` (`n = 61` Knockdowns per Quartile)

> **Strict Methodological Caution:** `PostHoc_Spec (r_model − r_wrongKD)` correlates with `CellGemma − LOO` at **`r = +0.8381`** (`ρ = +0.8183`), but is **`post_hoc_diagnostic_only_not_operational_predictor`** because `r_model` uses the ground-truth observed delta; operational gating in `T4-Exp 2` uses strictly target-free `cos(d_1,d_2,d_3)` and `||CG(g) − CG_bar||_2`.

| Stratifier | Quartile (`n`) | Stratifier Range | Mean `CellGemma − LOO` | Wins (`%`) | Paired Wilcoxon `p` | Operational? |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `LOO_r` | `Q1` (`61`) | `[-0.1273, +0.0745]` | **`-0.010466`** | `9/61` (`14.8%`) | `1.085e-05` | Baseline screen-amplitude stratum |
| `LOO_r` | `Q2` (`61`) | `[+0.0774, +0.1853]` | **`-0.013043`** | `13/61` (`21.3%`) | `4.438e-05` | Baseline screen-amplitude stratum |
| `LOO_r` | `Q3` (`61`) | `[+0.1855, +0.3380]` | **`-0.004803`** | `27/61` (`44.3%`) | `2.207e-01` | Baseline screen-amplitude stratum |
| `LOO_r` | `Q4` (`61`) | `[+0.3445, +0.7714]` | **`+0.006362`** | `41/61` (`67.2%`) | `6.973e-02` | Baseline screen-amplitude stratum |
| `PostHoc_Spec_model_minus_wrongKD` | `Q1` (`61`) | `[-0.0145, +0.0008]` | **`-0.032583`** | `0/61` (`0.0%`) | `1.111e-11` | No (post-hoc diagnostic only) |
| `PostHoc_Spec_model_minus_wrongKD` | `Q2` (`61`) | `[+0.0009, +0.0128]` | **`-0.020373`** | `3/61` (`4.9%`) | `2.114e-11` | No (post-hoc diagnostic only) |
| `PostHoc_Spec_model_minus_wrongKD` | `Q3` (`61`) | `[+0.0130, +0.0388]` | **`-0.002838`** | `29/61` (`47.5%`) | `3.636e-01` | No (post-hoc diagnostic only) |
| `PostHoc_Spec_model_minus_wrongKD` | `Q4` (`61`) | `[+0.0389, +0.1078]` | **`+0.033844`** | `58/61` (`95.1%`) | `2.978e-11` | No (post-hoc diagnostic only) |

#### Table A3 — Exact `LL-15` Non-Central `t` (`scipy.stats.nct`) `MDE_80` & Power Tables for the 3 GPU T4 `CellGemma v2` Experiments

| GPU T4 Experiment | `n` | Empirical `SD` | `MDE_80` | `LL-15` Band `[0.5/k, 5.5/k]` | Power at Target `Δ` | In `LL-15` Band? |
| :--- | ---: | ---: | ---: | :--- | ---: | :--- |
| `T4_Exp1_Shrinkage_Residual_Blend` | `64` | `0.02274` | **`0.00809`** | `[0.00142, 0.01563]` | `0.7915` (at `Δ=0.008`) | `True` |
| `T4_Exp1_Shrinkage_Residual_Blend` | `120` | `0.02274` | **`0.00586`** | `[0.00104, 0.01142]` | `0.9688` (at `Δ=0.008`) | `True` |
| `T4_Exp1_Shrinkage_Residual_Blend` | `180` | `0.02274` | **`0.00477`** | `[0.00085, 0.00932]` | `0.9969` (at `Δ=0.008`) | `True` |
| `T4_Exp1_Shrinkage_Residual_Blend` | `240` | `0.02274` | **`0.00413`** | `[0.00073, 0.00807]` | `0.9997` (at `Δ=0.008`) | `True` |
| `T4_Exp2_ZeroLabel_Confidence_Gating` | `64` | `0.03212` | **`0.01142`** | `[0.00201, 0.02208]` | `0.6888` (at `Δ=0.010`) | `True` |
| `T4_Exp2_ZeroLabel_Confidence_Gating` | `120` | `0.03212` | **`0.00828`** | `[0.00147, 0.01613]` | `0.9226` (at `Δ=0.010`) | `True` |
| `T4_Exp2_ZeroLabel_Confidence_Gating` | `180` | `0.03212` | **`0.00674`** | `[0.00120, 0.01317]` | `0.9859` (at `Δ=0.010`) | `True` |
| `T4_Exp2_ZeroLabel_Confidence_Gating` | `240` | `0.03212` | **`0.00583`** | `[0.00104, 0.01140]` | `0.9978` (at `Δ=0.010`) | `True` |
| `T4_Exp3_LowTemp_HiddenState_RidgeProbe` | `64` | `0.02855` | **`0.01015`** | `[0.00178, 0.01963]` | `0.7879` (at `Δ=0.010`) | `True` |
| `T4_Exp3_LowTemp_HiddenState_RidgeProbe` | `120` | `0.02855` | **`0.00736`** | `[0.00130, 0.01433]` | `0.9675` (at `Δ=0.010`) | `True` |
| `T4_Exp3_LowTemp_HiddenState_RidgeProbe` | `180` | `0.02855` | **`0.00599`** | `[0.00106, 0.01170]` | `0.9967` (at `Δ=0.010`) | `True` |
| `T4_Exp3_LowTemp_HiddenState_RidgeProbe` | `240` | `0.02855` | **`0.00518`** | `[0.00092, 0.01014]` | `0.9997` (at `Δ=0.010`) | `True` |

- **Runnable T4 GPU Handoff Artifact:** Embedded verbatim in JSON under `t4_handoff_script_source` as `cellgemma_v2_t4_blend_gating_probe.py` (SHA-256 `f04c8de2d042b9fbfe0f41bbb73d9cd6bb156329685843134c76906c5eab250b`), ready to execute directly against `confirm_k562_v1.npz` (`620` rows, `180` knockdowns, `7631` scored genes). Live CPU `--selftest` executed during this build: **`CELLGEMMA_V2_T4_HANDOFF_SELFTEST: PASS (n=60, raw_cg_minus_loo=-0.29959, blend_minus_loo=+0.01312, gated_minus_loo=+0.01312)`** (`rc = 0`).

### 3. Part B — CPU Empirical Benchmark of `XHillock`-Style Bipolar HDC/VSA & Directional Pathway Signatures on Fresh `brca_mbcproject_2022` RNA-seq (`n = 116` Complete Patients, `N = 8` Clinical Targets)

- **Exact Complete-Patient Filter Chain (`12-3`):** Live fetch of `brca_mbcproject_2022` returned `379` total samples → `157` RNA-seq samples (`brca_mbcproject_2022_rna_seq_v2_mrna`) → `120` unique RNA-seq patients (1:1 first sorted RNA sample per patient) → **`116` complete 1:1 patients** with non-missing medical-record metastatic sites (`METS_SITES_AT_METS_ABST_BONE/LIVER/LUNG/BRAIN_CNS/DIST_LYMPH` in `{TRUE, FALSE}`), `CANCER_TYPE_DETAILED` (`ILC`), `FRACTION_GENOME_ALTERED`, and `TMB_NONSYNONYMOUS` (`0` patient overlap across `5` CV folds; `64/64` curated genes and `1088` background protein-coding genes 100% complete).

#### Table B (D1024_K32: `D = 1024`, `K = 32` Genes, `N = 8` Clinical Targets, Exact Wilcoxon Floor `0.00781`)

| Model (`Strongest First` by Mean OOF `R²`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Mean AUROC (`6` Binary) | Matched-Null Mean `R²` (`±SD`) | Exact Wilcoxon `p` vs Null | Empirical `p` (`B=200`, `q_12`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `M3b_Hybrid_Scalar_Plus_HDC` | **`+0.00821`** | `+0.00658` | `0.04363` | `0.4573` | NA | NA | NA |
| `M0_Scalar_TopK` | **`+0.00100`** | `+0.00030` | `0.05752` | `0.4819` | `-0.01025 ± 0.01080` | `0.38281` | p = 0.13930 (28/201) (`q=0.21642`) |
| `M3_Hybrid_Pathway_Plus_HDC` | **`-0.00315`** | `-0.01388` | `0.04320` | `0.4553` | NA | NA | NA |
| `M2_XHillock_HDC_VSA` | **`-0.00565`** | `-0.01180` | `0.02517` | `0.4386` | `-0.00794 ± 0.00653` | `1.00000` | p = 0.38806 (78/201) (`q=0.38806`) |
| `M1_Directional_Pathway` | **`-0.01389`** | `-0.02412` | `0.05317` | `0.4645` | `-0.02087 ± 0.00952` | `0.84375` | p = 0.21891 (44/201) (`q=0.23881`) |
| `NoModel_TrainMean` | **`-0.02169`** | `-0.02121` | `0.01126` | `0.3618` | NA | NA | NA |

- **Direct Paired Contrasts (D1024_K32):** `M2_HDC − M0_Scalar`: mean `ΔR² = -0.00665` (`wins 5/8`, exact Wilcoxon `p = 0.84375`); `M2_HDC − M1_Pathway`: mean `ΔR² = +0.00824` (`wins 5/8`, exact Wilcoxon `p = 0.46094`); `M3_Hybrid − M1_Pathway`: mean `ΔR² = +0.01074` (`wins 6/8`, exact Wilcoxon `p = 0.19531`, inner-CV mean `w = 0.603`). Matched-null expression calibration: panel mean `4.691` vs null `4.431`, panel SD `1.282` vs null `1.241`.

#### Table B (D4096_K32: `D = 4096`, `K = 32` Genes, `N = 8` Clinical Targets, Exact Wilcoxon Floor `0.00781`)

| Model (`Strongest First` by Mean OOF `R²`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Mean AUROC (`6` Binary) | Matched-Null Mean `R²` (`±SD`) | Exact Wilcoxon `p` vs Null | Empirical `p` (`B=200`, `q_12`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `M3b_Hybrid_Scalar_Plus_HDC` | **`+0.00682`** | `+0.00132` | `0.04674` | `0.4553` | NA | NA | NA |
| `M0_Scalar_TopK` | **`+0.00100`** | `+0.00030` | `0.05752` | `0.4819` | `-0.00922 ± 0.01056` | `0.31250` | p = 0.17413 (35/201) (`q=0.23217`) |
| `M2_XHillock_HDC_VSA` | **`+0.00091`** | `-0.01287` | `0.03378` | `0.4347` | `-0.00822 ± 0.00578` | `0.54688` | p = 0.07463 (15/201) (`q=0.17910`) |
| `M3_Hybrid_Pathway_Plus_HDC` | **`-0.00207`** | `-0.01414` | `0.04245` | `0.4569` | NA | NA | NA |
| `M1_Directional_Pathway` | **`-0.01389`** | `-0.02412` | `0.05317` | `0.4645` | `-0.02085 ± 0.01070` | `0.84375` | p = 0.20398 (41/201) (`q=0.23881`) |
| `NoModel_TrainMean` | **`-0.02169`** | `-0.02121` | `0.01126` | `0.3618` | NA | NA | NA |

- **Direct Paired Contrasts (D4096_K32):** `M2_HDC − M0_Scalar`: mean `ΔR² = -0.00009` (`wins 5/8`, exact Wilcoxon `p = 1.00000`); `M2_HDC − M1_Pathway`: mean `ΔR² = +0.01480` (`wins 6/8`, exact Wilcoxon `p = 0.25000`); `M3_Hybrid − M1_Pathway`: mean `ΔR² = +0.01182` (`wins 5/8`, exact Wilcoxon `p = 0.14844`, inner-CV mean `w = 0.653`). Matched-null expression calibration: panel mean `4.691` vs null `4.449`, panel SD `1.282` vs null `1.242`.

#### Table B (D1024_K64: `D = 1024`, `K = 64` Genes, `N = 8` Clinical Targets, Exact Wilcoxon Floor `0.00781`)

| Model (`Strongest First` by Mean OOF `R²`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Mean AUROC (`6` Binary) | Matched-Null Mean `R²` (`±SD`) | Exact Wilcoxon `p` vs Null | Empirical `p` (`B=200`, `q_12`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `M3b_Hybrid_Scalar_Plus_HDC` | **`+0.01493`** | `+0.01174` | `0.04784` | `0.4867` | NA | NA | NA |
| `M0_Scalar_TopK` | **`+0.01473`** | `+0.00897` | `0.06428` | `0.4945` | `-0.00933 ± 0.01138` | `0.05469` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.05970`) |
| `M3_Hybrid_Pathway_Plus_HDC` | **`+0.00345`** | `-0.00803` | `0.03535` | `0.4653` | NA | NA | NA |
| `M2_XHillock_HDC_VSA` | **`+0.00081`** | `-0.00969` | `0.03161` | `0.4520` | `-0.00539 ± 0.00554` | `0.84375` | p = 0.13433 (27/201) (`q=0.21642`) |
| `M1_Directional_Pathway` | **`-0.01027`** | `-0.02614` | `0.04660` | `0.4676` | `-0.02196 ± 0.01063` | `0.54688` | p = 0.14428 (29/201) (`q=0.21642`) |
| `NoModel_TrainMean` | **`-0.02169`** | `-0.02121` | `0.01126` | `0.3618` | NA | NA | NA |

- **Direct Paired Contrasts (D1024_K64):** `M2_HDC − M0_Scalar`: mean `ΔR² = -0.01392` (`wins 4/8`, exact Wilcoxon `p = 0.64062`); `M2_HDC − M1_Pathway`: mean `ΔR² = +0.01108` (`wins 5/8`, exact Wilcoxon `p = 0.38281`); `M3_Hybrid − M1_Pathway`: mean `ΔR² = +0.01372` (`wins 5/8`, exact Wilcoxon `p = 0.19531`, inner-CV mean `w = 0.673`). Matched-null expression calibration: panel mean `4.056` vs null `3.845`, panel SD `1.287` vs null `1.239`.

#### Table B (D4096_K64: `D = 4096`, `K = 64` Genes, `N = 8` Clinical Targets, Exact Wilcoxon Floor `0.00781`)

| Model (`Strongest First` by Mean OOF `R²`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Mean AUROC (`6` Binary) | Matched-Null Mean `R²` (`±SD`) | Exact Wilcoxon `p` vs Null | Empirical `p` (`B=200`, `q_12`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `M3b_Hybrid_Scalar_Plus_HDC` | **`+0.01702`** | `+0.01085` | `0.05008` | `0.4873` | NA | NA | NA |
| `M0_Scalar_TopK` | **`+0.01473`** | `+0.00897` | `0.06428` | `0.4945` | `-0.00978 ± 0.01285` | `0.05469` | p = 0.00995 (2/201) (`q=0.05970`) |
| `M2_XHillock_HDC_VSA` | **`+0.00366`** | `-0.01385` | `0.03842` | `0.4432` | `-0.00570 ± 0.00543` | `0.84375` | p = 0.04975 (10/201) (`q=0.17910`) |
| `M3_Hybrid_Pathway_Plus_HDC` | **`+0.00073`** | `-0.01157` | `0.04108` | `0.4634` | NA | NA | NA |
| `M1_Directional_Pathway` | **`-0.01027`** | `-0.02614` | `0.04660` | `0.4676` | `-0.02430 ± 0.00956` | `0.46094` | p = 0.06965 (14/201) (`q=0.17910`) |
| `NoModel_TrainMean` | **`-0.02169`** | `-0.02121` | `0.01126` | `0.3618` | NA | NA | NA |

- **Direct Paired Contrasts (D4096_K64):** `M2_HDC − M0_Scalar`: mean `ΔR² = -0.01107` (`wins 4/8`, exact Wilcoxon `p = 0.54688`); `M2_HDC − M1_Pathway`: mean `ΔR² = +0.01393` (`wins 5/8`, exact Wilcoxon `p = 0.25000`); `M3_Hybrid − M1_Pathway`: mean `ΔR² = +0.01100` (`wins 5/8`, exact Wilcoxon `p = 0.25000`, inner-CV mean `w = 0.703`). Matched-null expression calibration: panel mean `4.056` vs null `3.831`, panel SD `1.287` vs null `1.241`.

#### Table B5 — Per-Target OOF `R²` & Binary AUROC Breakdown (`D = 4096, K = 64`)

| Clinical Target (`n = 116`) | Type (`Positives`) | `M0_Scalar` `R²` | `M1_Pathway` `R²` | `M2_HDC_VSA` `R²` | `M3_Hybrid` `R²` | `M2_HDC` AUROC | `M0_Scalar` AUROC |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `BONE_met` | `binary (82/116)` | `+0.02685` | `+0.03798` | **`+0.06950`** | `+0.06556` | `0.6675` | `0.6567` |
| `LIVER_met` | `binary (45/116)` | `-0.02996` | `-0.03908` | **`-0.01572`** | `-0.01572` | `0.4044` | `0.3671` |
| `LUNG_met` | `binary (20/116)` | `-0.00891` | `-0.01702` | **`-0.01444`** | `-0.01444` | `0.3909` | `0.4401` |
| `BRAIN_met` | `binary (14/116)` | `-0.06511` | `-0.07349` | **`-0.02612`** | `-0.04755` | `0.3183` | `0.2927` |
| `DIST_LN_met` | `binary (20/116)` | `-0.04132` | `-0.03527` | **`-0.03795`** | `-0.04103` | `0.3398` | `0.4323` |
| `ILC_histology` | `binary (13/116)` | `+0.03458` | `-0.04333` | **`-0.01327`** | `-0.00871` | `0.5385` | `0.7782` |
| `FGA` | `continuous` | `+0.12806` | `+0.05800` | **`+0.05089`** | `+0.05320` | NA | NA |
| `log1p_TMB` | `continuous` | `+0.07364` | `+0.03002` | **`+0.01638`** | `+0.01453` | NA | NA |

### 4. Live Provenance (`15-3`, `26-3`) & Verification Checks (`F1`–`F8` Falsifiable + `S1`–`S8` SymPy/Z3 Separate)

- **Live Provenance (`User-Agent: Python-urllib/3.11`, `seed = 20261207`):** `brca_mbcproject_2022` fetched untruncated (`379/379` samples, `truncated = False`, `0` prior mentions on `origin/main`; `clinicalDataType=PATIENT`: `30901` rows / `4` pages; `clinicalDataType=SAMPLE`: `10522` rows / `2` pages; `brca_mbcproject_2022_rna_seq_v2_mrna`: `157` samples, `64` curated + `1088` background protein-coding genes).

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Part A disjointness (overlap=0, pooled=244), exact D186 parity (diff=0.00e+00), 12/12 LL-15 nct MDE_80 in band (ok=True), and live T4 handoff --selftest PASS | `PASS` |
| `F2` | Falsifiable (`counted`) | Part B freshness & completeness: 0 prior brca_mbcproject_2022 mentions on origin/main (obs=0), untruncated samples=379, complete_patients=116, curated=64, bg_genes=1088 >= 700 | `PASS` |
| `F3` | Falsifiable (`counted`) | Patient-disjoint 5-fold CV overlap == 0 (observed=0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real +1000-sigma fold-0 X_te & Y_te leakage sentinel: max_ridge_train_diff=0.00e+00, max_hdc_proto_slope_diff=0.00e+00 (both == 0.0), max_test_pred_shift=124.2473 > 100.0 | `PASS` |
| `F5` | Falsifiable (`counted`) | Brute-force HDC/VSA & sklearn RidgeCV parity < 1e-12 (hdc_diff=1.67e-16, ridge_diff=5.55e-16) | `PASS` |
| `F6` | Falsifiable (`counted`) | PSV schema & uniqueness: 0 duplicates, lowercase is_control, 2400 control rows covering B=200 draws x 12 scopes | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent disk PSV-to-JSON recomputation parity: max_abs_delta=4.77e-10 < 1e-7, rank_mismatches=0 | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero library warnings captured (obs=0) and matched-null expression/SD calibration within 0.35 log2-units across all 4 (D,K) universes (cal_ok=True) | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Spearman-Brown 1/r(k)^2 = a + b/k strictly decreases in k for b > 0 | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Bipolar VSA self-inverse binding identity g * g == 1 over {-1, +1} | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | Exact two-sided Wilcoxon floor at N=8 targets equals 2/2^8 = 0.0078125 < 0.05 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | OOF R^2 exact invariance under positive affine rescaling | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Merged CellGemma K562 disjoint union 180 + 64 - 0 == 244 | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical permutation p-value bounds 1/(B+1) <= (hits+1)/(B+1) <= 1 | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Shrinkage blend weight w in [0,1] keeps (1-w) and w non-negative summing to 1 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | LL-15 MDE_80 band 0.5/k < 5.5/k holds for all k > 0 | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Real `+1000-sigma` fold-0 leakage sentinel (`F4`, applied to BOTH `X_te` and `Y_te`): `max_train_param_diff = 0.00e+00`, `max_test_pred_shift = 124.2473`. Brute-force HDC/VSA & `RidgeCV` parity (`F5`): `max_hdc_diff = 1.67e-16`, `max_ridge_diff = 5.55e-16`. Independent disk PSV-to-JSON recomputation (`F7`): `max |delta| = 4.77e-10`, `rank_mismatches = 0`. Main script SHA-256: `f29963d6af7e5c6f1d13867885730e0991d5141ddaed1ca71c54ebeb2dc11f80`; T4 handoff script SHA-256: `f04c8de2d042b9fbfe0f41bbb73d9cd6bb156329685843134c76906c5eab250b`.

## Opposite findings

1. **Honest Assessment of `M2_XHillock_HDC_VSA` vs Linear Ridge & Directional Pathways (`10-1`, `10-2`):** Across `brca_mbcproject_2022`'s `8` clinical targets (`n = 116` complete patients), gradient-free LOO-calibrated bipolar `M2_XHillock_HDC_VSA` (`D = 4096, K = 64`: mean `R² = +0.00366`, matched-null `p = 0.04975 (10/201)`) does not exceed `M0_Scalar_TopK` (`ΔR² = -0.01107`) (`wins 4/8`, exact Wilcoxon `p = 0.54688`) and vs `M1_Directional_Pathway` gives `ΔR² = +0.01393` (`wins 5/8`, exact Wilcoxon `p = 0.25000`). Bipolar hypervector quantization trades continuous expression resolution for fast, gradient-free associative bundling and shows modest overall `R²` on small tabular clinical cohorts (`n = 116`).
2. **Averaging More `CellGemma` Decodes Cannot Reach `LOO` (`11-2`):** Both the Spearman–Brown asymptote (`r_∞ = 0.195617`, `-0.003392` below `LOO`) and the `1/k` asymptote (`r_∞ = 0.195147`, `-0.003862` below `LOO`) show that extra `T = 0.7` decode samples alone cannot close the gap to the constant screen-mean baseline; architectural or post-processing changes (`T4-Exp 1–3`) must be tested on GPU.
3. **Post-Hoc Specificity Stratification Is Not Operational & Complete-Cohort Retention (`12-3`):** Although post-hoc `r_model − r_wrongKD` correlates strongly (`r = +0.8381`) with `CellGemma − LOO`, it requires the ground-truth observed perturbation vector and therefore cannot be used at inference time. On `brca_mbcproject_2022`, requiring RNA-seq plus complete medical-record metastatic abstraction retains `116` of `379` total sequenced samples (`120` unique RNA patients), leaving modest sample size (`n = 116`) for rare sites such as `BRAIN_met` (`binary (14/116)`) and `ILC_histology` (`binary (13/116)`).

## Exploratory

- **Scope & Research-Only Notice:** `D191` is a `not human-checked`, strictly exploratory computational study diagnosing merged `#142` `CellGemma` K562 knockdowns (`N = 244`), preparing a self-tested T4 GPU handoff runner (`cellgemma_v2_t4_blend_gating_probe.py`), and benchmarking `XHillock`-style bipolar HDC/VSA (`D ∈ {1024, 4096}`, `K ∈ {32, 64}`) against directional pathway and scalar Ridge baselines on fresh `brca_mbcproject_2022` RNA-seq (`n = 116`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `50.16s`.

## Corrections after review

Round REV-2026-12-08-01 recomputed from the PSV: XHillock minus matched null at D x K: 1024/32 obs -0.00565, null -0.00794 (SD 0.00653), rank 78/201; 4096/32 obs +0.00091, null -0.00822, rank 15/201; 1024/64 obs +0.00081, null -0.00539, rank 27/201; 4096/64 obs +0.00366, null -0.00570, rank 10/201 (all match). BRCA cohort size at cBioPortal 379; 116 complete is the writer's subset. The embedded T4 script cellgemma_v2_t4_blend_gating_probe.py (198 lines, hash matches) was read for risky calls (it writes one output file) but NOT run; any GPU run of it needs the owner's gate and a registered rule first. Reading: R2 near zero everywhere; the 0.05 outcome flips with D and K, so there is no result. Part A (CellGemma below LOO, extrapolated r_inf 0.1956 below 0.1990) comes from the merged files and agrees with D186; the blend test it proposes (T4-Exp 1) overlaps the owner's pending CellGemma blend test.
