# Loop D190 Facts — `OrgaGemma v3` Strict Marginal- and Entropy-Matched Wrong-Drainage Nulls (`12-1`) and External Clinical & Biopsy `AnatPrior` (`λ = 0`) Transfer Across `brca_mbcproject_2022`, `Riihimäki 2018`, `MET500`+`POG570`, and Disjoint `MSK-CHORD 2024`-Only (`ext/D190`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **Cohort Freshness & Reuse (`05-4`):** `brca_mbcproject_2022` (`n = 379` samples, `301` unique patients) has **`0` prior mentions** on `origin/main @ c0370d3`; `msk_met_2021`, `Riihimäki 2018`, `MET500`, `POG570`, and disjoint `MSK-CHORD 2024`-only were previously used on `origin/main` (`0` overlapping patients between `MSK-MET` and all external cohorts verified in `F3`). **PSV Filter (`21-3` & `24-2`):** `ext_d190_orgagemma_v3_entropy_null_and_external_anatprior_summary.psv` holds `2532` data rows with lowercase `is_control` (`true`/`false`): `128` primary rows (`is_control == false`) and `2404` matched-null control rows (`is_control == true`, `B = 200` draws across `12` scopes + `4` exact finite-support `Canonical_5` draws; `0` duplicate key violations); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / BH-FDR multiple-testing correction): applied across the `m = 10` headline matched-null tests (`q_10`); `9/10` empirical p-values sit on the `1/201 = 0.00498` floor. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-12 (answering `12-1`, `12-2`, `12-3`, `12-4` plus cumulative `10-1`, `10-2`, `11-2`; off-main feedback memos are omitted from `## Files opened` because they are not on `origin/main @ c0370d3`) — changed: **`12-1` & `10-1`**: replaced `D187`'s weak coarse-block null (`-0.08727` gain) with TWO genuinely hard structure-matched nulls (`Null_1_MarginalEntropyWrongDrainage` via cavity-stratified Sinkhorn/IPF matching the exact empirical 6-site marginal [`max L1 = 3.34e-13`] and exact row entropy [`H = 2.24193` bits], achieving mean TV `0.24432` / gain `+0.01186` ABOVE `LOO`; and `Null_2_WithinCavityArchetypePerm` achieving mean TV `0.25248` / gain `+0.00369` ABOVE `LOO`), stated in the first sentence what `Null_1` removes and cannot refute, and printed exact paired Wilcoxon `p` beside empirical permutation `p`; **`12-2` & `10-2`**: explicitly tested `AnatPrior_Only (λ=0)` and `λ ∈ {0.0, 0.25, 0.50, 1.00}` externally across THREE independent benchmarks (`brca_mbcproject_2022` all-mapped vs pure `IDC`/`ILC`; Swedish `Riihimäki 2018` `Expanded_12` vs `Canonical_5`; `MET500+POG570` `min_n=8` vs `5` and `MSK-CHORD`-only `min_n=50` vs `20`), reporting two thresholds/universes in sentence 1; **`12-3`**: recorded the exact complete-patient filter chain for `brca_mbcproject_2022` (`379` samples → `301` patients → `166` mapped / `144` pure `IDC`/`ILC`) in JSON and PSV; **`12-4`**: answered `REV-2026-12-07-12` directly here; not changed: **`11-2`** (governs citing merged `#142` CellGemma K562 runs from `origin/main`; `D190` evaluates `OrgaGemma v3` human metastatic organotropism with zero CellGemma signatures, so `11-2` does not apply here).

## Rule commit seen

Rule commit seen: `c0370d334c0f2d9972e9c4c2b78cafce3a99660d`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d183_orgagemma_v3_ontology_met500_pog570.json`
- `results/ext_d184_orgagemma_v3_genomic_and_chord_transfer.json`
- `results/ext_d187_orgagemma_v3_anat_prior_and_seed_soil.json`
- `results/orgagemma_indep_sites_20261206.json`

## Search record

### 1. Executive Headline (`12-1` Strongest Marginal+Entropy-Matched Null FIRST, `10-2` Two-Universe Sensitivity FIRST, `12-2` External `AnatPrior (λ=0)` Audit)

- **PART A HEADLINE (`12-1` + `10-1` + `10-2` — Strict Marginal+Entropy-Matched Null FIRST):** On the `42` `MSK-MET` fine subtypes (`24` coarse organs), our headline **`Null_1_MarginalEntropyWrongDrainage`** (`B = 200` within-cavity permutation maps — not strict per-organ derangement, allowing partial same-archetype retention within cavities and therefore making `Null_1` a genuinely conservative/harder control — rescaled by Sinkhorn/IPF to match BOTH the exact empirical 6-site marginal [`max L1 = 3.34e-13`] and the exact `AnatPrior` mean row entropy [`H = 2.24193` vs `2.24193` bits]) **removes global 6-site site popularity, distribution sharpness/entropy, coarse-organ block clustering, and abdominal-vs-extra-abdominal cavity identity** (raising the null bar to **`mean TV = 0.24432`**, **`mean gain = +0.01186` ABOVE `LOO` `0.25618`**, replacing `D187`'s weak `-0.08727` null), while it **cannot refute sub-cavity non-vascular embryologic/microenvironment tropism shared within a drainage basin or `MSK-MET` clinical ascertainment bias**; against BOTH strict nulls (`10-2`), zero-parameter **`AnatPrior_Only`** (`mean TV = 0.20459`, `LOO − AnatPrior` gain = **`+0.05159`**, wins `31/42`, paired Wilcoxon **`p = 5.832e-03`**) still beats **`Null_1_MarginalEntropyWrongDrainage`** by **`+0.03973` TV** (paired Wilcoxon vs `Null_1` draw-mean **`p = 4.120e-04`**, empirical **`p <= 1/201 (0.00498, floor set by B=200)`**, `q_10 = 0.00553`) AND beats secondary **`Null_2_WithinCavityArchetypePerm`** (`mean TV = 0.25248`, `gain = +0.00369` above `LOO`, exact row-entropy multiset preserved) by **`+0.04790` TV** (paired Wilcoxon **`p = 1.560e-05`**, empirical **`p <= 1/201 (0.00498, floor set by B=200)`**, `q_10 = 0.00553`) — thus the `0.05` conclusion **does NOT flip** between `Null_1` and `Null_2`.
- **PART B HEADLINE (`12-2` + `10-2` — External `AnatPrior (λ=0)` Across THREE Independent External Benchmarks, All Key Thresholds & Caveats FIRST):** (1) **Fresh clinical cohort `brca_mbcproject_2022`** (`0` prior mentions on `origin/main`, zero external refit): across **`all_mapped_patients` (`ANYTIME_PRD`)** (`n = 166`, `376` events), **`AnatPrior_Only (λ=0)`** ranks `#2/8` with **`TV = 0.06436`** vs `LOO` **`0.27286`** (gain **`+0.20850`**, patient Wilcoxon **`p = 3.569e-22`**, Part A `Null_1` [`25.5%` Batson self-retention] mean TV `0.24975` **`p <= 1/201 (0.00498, floor set by B=200)`**, `q_10 = 0.00553`, strict non-Batson `Null_1_Deranged` [`0.0%` self-retention] mean TV `0.29846` **`p <= 1/201 (0.00498, floor set by B=200)`**), and across **`idc_ilc_pure_histology`** (`n = 144`: `128` `IDC` + `16` `ILC`), `AnatPrior_Only (λ=0)` ranks `#4/8` (`TV = 0.06444` vs `LOO` `0.26336`, gain **`+0.19893`**, patient Wilcoxon **`p = 2.476e-18`**, `Null_1` **`p <= 1/201 (0.00498, floor set by B=200)`**, `Null_1_Deranged` **`p <= 1/201 (0.00498, floor set by B=200)`** — the `0.05` empirical conclusion **does NOT flip** between all-mapped and pure `IDC`/`ILC`); **crucial `10-2` sensitivity caveats:** on medical-record abstracted **`ABST_MedR`** (`n = 242`, `460` events), `AnatPrior_Only (λ=0)` drops to **`#6/8`** (`TV = 0.15435`, `Null_1` `p = 0.25871 (52/201)`, `Null_1_Deranged` `p <= 1/201 (0.00498, floor set by B=200)`) while **`OrgaGemma_v3_Genomic`** ranks `#1` (`TV = 0.08069`), and on **`ANYTIME_PRD ILC_only`** (`n = 16`, `30` events), `AnatPrior_Only (λ=0)` drops to **`#7/8`** (`TV = 0.25000`, while `OrgaGemma_v3_Genomic` ranks `#1` at `0.17137`); (2) **Independent Swedish registry `Riihimäki 2018`** (zero refit): on the powered **`Expanded_12`** headline (`N = 12` solid primaries, disaggregating `Esophagus` vs `Stomach`, `184449` events), **`AnatPrior_Only (λ=0)`** beats `LOO` (`TV = 0.16783` vs `LOO` `0.33743`, gain **`+0.16960`**, wins `10/12`, exact paired Wilcoxon **`p = 0.00488`**, zero-external-fit Part A `Null_1` mean TV `0.27436` [`H_sd = 0.01388`], empirical **`p <= 1/201 (0.00498, floor set by B=200)`**, `q_10 = 0.00553`), whereas **`Canonical_5`** (`N = 5`, `80719` events, `4 PORTAL + 1 PULMONARY` → only `5` total distinct permutations) is **`underpowered_by_construction`** on BOTH tests (gain `+0.19997`, `wins 4/5`, exact Wilcoxon `p = 0.12500` [floor `0.06250`], **`exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000)`**, `q_10 = 0.20000`) — `0.05` significance **FLIPS (because N=5 has exact Wilcoxon floor 0.0625 > 0.05)**; (3) **External Biopsy Benchmarks (`λ = 0`, zero-external-fit Part A `Null_1`):** on disjoint **`MSK-CHORD 2024`-only**, `AnatPrior_Only (λ=0)` beats `LOO` at BOTH `min_n=50` (gain **`+0.17472`**, exact Wilcoxon **`p = 0.01562`**, `Null_1` **`p <= 1/201 (0.00498, floor set by B=200)`**) and `min_n=20` (gain **`+0.13158`**, exact Wilcoxon **`p = 0.01367`**, `Null_1` **`p <= 1/201 (0.00498, floor set by B=200)`**), whereas on mismatched-observable **`MET500 + POG570`**, `AnatPrior_Only (λ=0)` does **NOT** beat `LOO` (`min_n=8`: `+0.00218`, Wilcoxon `p = 0.80774`, `Null_1` `p <= 1/201 (0.00498, floor set by B=200)`; `min_n=5`: `-0.01790`, Wilcoxon `p = 0.77679`, `Null_1` `p <= 1/201 (0.00498, floor set by B=200)`) and trails empirical `v3_Biop_Fine` (`λ=1.00`).

### 2. Part A — Strict Marginal- and Entropy-Matched Wrong-Drainage Nulls on `MSK-MET` (`42` Fine Subtypes, `24` Coarse Organs)

| Null / Model (`Strongest First`) | Mean `TV` | Mean Gain vs `LOO` (`±SD`) | Max Marginal `L1` Diff | Mean Entropy `H` (bits) | Exact/Paired Wilcoxon `p` | Empirical `p` (`B=200`, `q_m`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| **`AnatPrior_Only (Observed)`** | **`0.20459`** | **`+0.05159`** (`±0.11284`) | `0.00e+00` (ref) | `2.24193` | `5.832e-03` (vs `LOO`) | Primary observed |
| **`Null_1_MarginalEntropyWrongDrainage` (HEADLINE)** | **`0.24432`** | **`+0.01186`** (`±0.01274`) | `3.34e-13` | `2.24193` | `4.120e-04` (Anat vs Null1) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |
| **`Null_2_WithinCavityArchetypePerm` (Sensitivity)** | **`0.25248`** | **`+0.00369`** (`±0.01272`) | `9.52e-02` | `2.24032` | `1.560e-05` (Anat vs Null2) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |
| `LOO_NoModel` (Global Empirical Marginal) | `0.25618` | `+0.00000` | `0.00e+00` | `2.49606` | Reference baseline | Reference baseline |
| `Null_3_UnstratifiedGlobalMarginalRef` (Diagnostic) | `0.33965` | `-0.08347` (`±0.02828`) | `3.48e-13` | `2.24193` | NA (diagnostic ref) | p <= 1/201 (0.00498, floor set by B=200) |
| `Superseded_D187_CoarseBlock_Ref` (Retired per `12-1`) | `0.34345` | `-0.08727` | NA | `2.24025` | NA (retired) | Retired weak null |

### 3. Part B1 — Brand-New External Clinical Cohort `brca_mbcproject_2022` (`0` Prior Mentions on `origin/main`, Zero External Refit)

- **Exact Complete-Patient Filter Chain (`12-3`):** `brca_mbcproject_2022` live fetch returned `379` samples across `301` unique patients (`169` submitted `ANYTIME_CANCER_LOC_*` survey → **`166`** mapped patients with >=1 canonical clinical site [`all_mapped_patients`], of whom **`144`** have pure `IDC` [`128`] or pure `ILC` [`16`] histology; independently, medical-record abstraction `METS_SITES_AT_METS_ABST_*` covers `247` complete → **`242`** mapped patients). `OrgaGemma_v3_Genomic` (`15` drivers + `FGA/TMB`) was fitted strictly on `1604` `MSK-MET` Breast patients (`RidgeCV alpha = 562.34`, zero external refit).

#### Table B1 — `brca_mbcproject_2022` All Mapped Patients (`ANYTIME_PRD`) (`n = 166` Patients, `376` Clinical Events)

| Model (`Strongest First` by Cohort-Aggregate `TV`) | Cohort-Agg `TV` | Cohort-Agg `JSD` (bits) | Patient Mean `TV` (`±SD`) | Patient Median `TV` |
| :--- | ---: | ---: | ---: | ---: |
| `PhysBlend_Biop_lam025` | **`0.04501`** | `0.00655` | `0.47525 ± 0.17774` | `0.44925` |
| `AnatPrior_Only_lam0` | **`0.06436`** | `0.01266` | `0.47811 ± 0.16943` | `0.46667` |
| `OrgaGemma_v3_Genomic` | **`0.06645`** | `0.01044` | `0.47890 ± 0.16752` | `0.46546` |
| `PhysBlend_Clin_lam025` | **`0.06732`** | `0.01179` | `0.48141 ± 0.17177` | `0.44991` |
| `PhysBlend_Clin_lam050` | **`0.07880`** | `0.01290` | `0.48818 ± 0.17217` | `0.45811` |
| `OrgaGemma_v3_Clin_lam100` | **`0.10447`** | `0.02015` | `0.50246 ± 0.17580` | `0.51623` |
| `OrgaGemma_v3_Biop_Mismatched` | **`0.16879`** | `0.03137` | `0.50619 ± 0.19247` | `0.45482` |
| `LOO_NoModel` | **`0.27286`** | `0.09677` | `0.59856 ± 0.18164` | `0.61794` |

- **Paired & Null Contrasts (All Mapped Patients (`ANYTIME_PRD`)):** `LOO − AnatPrior_Only (λ=0)` cohort-agg gain = **`+0.20850`** (rank `#2/8`, top-1 `PhysBlend_Biop_lam025` at `0.04501`), patient mean gain = `+0.12045` (`wins 147/166`, paired Wilcoxon **`p = 3.569e-22`**), Part A `Null_1` [`25.5%` Batson self-retention] mean TV = `0.24975 ± 0.08490` (empirical **`p <= 1/201 (0.00498, floor set by B=200)`**), strict non-Batson `Null_1_Deranged` [`0.0%` self-retention] mean TV = `0.29846 ± 0.02531` (empirical **`p <= 1/201 (0.00498, floor set by B=200)`**). `v3_Biop_Mismatched − AnatPrior_Only` patient mean gain = **`+0.02807`** (`wins 86/166`, Wilcoxon **`p = 4.805e-02`**).

#### Table B1 — `brca_mbcproject_2022` Pure `IDC`/`ILC` Histology (`ANYTIME_PRD`) (`n = 144` Patients, `329` Clinical Events)

| Model (`Strongest First` by Cohort-Aggregate `TV`) | Cohort-Agg `TV` | Cohort-Agg `JSD` (bits) | Patient Mean `TV` (`±SD`) | Patient Median `TV` |
| :--- | ---: | ---: | ---: | ---: |
| `PhysBlend_Biop_lam025` | **`0.03468`** | `0.00512` | `0.47702 ± 0.17582` | `0.44698` |
| `PhysBlend_Clin_lam025` | **`0.05479`** | `0.00977` | `0.48339 ± 0.17163` | `0.44687` |
| `OrgaGemma_v3_Genomic` | **`0.06266`** | `0.00857` | `0.48221 ± 0.16908` | `0.46546` |
| `AnatPrior_Only_lam0` | **`0.06444`** | `0.01103` | `0.48067 ± 0.16970` | `0.46667` |
| `PhysBlend_Clin_lam050` | **`0.06626`** | `0.01050` | `0.48958 ± 0.17186` | `0.45811` |
| `OrgaGemma_v3_Clin_lam100` | **`0.09505`** | `0.01708` | `0.50266 ± 0.17544` | `0.51623` |
| `OrgaGemma_v3_Biop_Mismatched` | **`0.16585`** | `0.03055` | `0.50620 ± 0.18607` | `0.45482` |
| `LOO_NoModel` | **`0.26336`** | `0.09053` | `0.59604 ± 0.18189` | `0.62414` |

- **Paired & Null Contrasts (Pure `IDC`/`ILC` Histology (`ANYTIME_PRD`)):** `LOO − AnatPrior_Only (λ=0)` cohort-agg gain = **`+0.19893`** (rank `#4/8`, top-1 `PhysBlend_Biop_lam025` at `0.03468`), patient mean gain = `+0.11537` (`wins 126/144`, paired Wilcoxon **`p = 2.476e-18`**), Part A `Null_1` [`25.5%` Batson self-retention] mean TV = `0.24102 ± 0.07877` (empirical **`p <= 1/201 (0.00498, floor set by B=200)`**), strict non-Batson `Null_1_Deranged` [`0.0%` self-retention] mean TV = `0.28599 ± 0.02536` (empirical **`p <= 1/201 (0.00498, floor set by B=200)`**). `v3_Biop_Mismatched − AnatPrior_Only` patient mean gain = **`+0.02553`** (`wins 75/144`, Wilcoxon **`p = 1.113e-01`**).

#### Table B1 — `brca_mbcproject_2022` Medical-Record Abstracted Sensitivity (`ABST_MedR`) (`n = 242` Patients, `460` Clinical Events)

| Model (`Strongest First` by Cohort-Aggregate `TV`) | Cohort-Agg `TV` | Cohort-Agg `JSD` (bits) | Patient Mean `TV` (`±SD`) | Patient Median `TV` |
| :--- | ---: | ---: | ---: | ---: |
| `OrgaGemma_v3_Genomic` | **`0.08069`** | `0.00696` | `0.54588 ± 0.17857` | `0.56067` |
| `PhysBlend_Biop_lam025` | **`0.13417`** | `0.01888` | `0.56082 ± 0.18831` | `0.63760` |
| `OrgaGemma_v3_Clin_lam100` | **`0.13959`** | `0.01873` | `0.57402 ± 0.18360` | `0.61485` |
| `PhysBlend_Clin_lam050` | **`0.14262`** | `0.01659` | `0.56546 ± 0.18159` | `0.60742` |
| `PhysBlend_Clin_lam025` | **`0.14414`** | `0.01806` | `0.56144 ± 0.18206` | `0.60371` |
| `AnatPrior_Only_lam0` | **`0.15435`** | `0.02152` | `0.55957 ± 0.18099` | `0.60000` |
| `OrgaGemma_v3_Biop_Mismatched` | **`0.25376`** | `0.05606` | `0.59290 ± 0.20335` | `0.60949` |
| `LOO_NoModel` | **`0.25526`** | `0.08163` | `0.66034 ± 0.18369` | `0.67978` |

- **Paired & Null Contrasts (Medical-Record Abstracted Sensitivity (`ABST_MedR`)):** `LOO − AnatPrior_Only (λ=0)` cohort-agg gain = **`+0.10091`** (rank `#6/8`, top-1 `OrgaGemma_v3_Genomic` at `0.08069`), patient mean gain = `+0.10077` (`wins 194/242`, paired Wilcoxon **`p = 4.183e-28`**), Part A `Null_1` [`25.5%` Batson self-retention] mean TV = `0.25497 ± 0.11037` (empirical **`p = 0.25871 (52/201)`**), strict non-Batson `Null_1_Deranged` [`0.0%` self-retention] mean TV = `0.31687 ± 0.04298` (empirical **`p <= 1/201 (0.00498, floor set by B=200)`**). `v3_Biop_Mismatched − AnatPrior_Only` patient mean gain = **`+0.03332`** (`wins 130/242`, Wilcoxon **`p = 2.067e-03`**).

- **`IDC` vs `ILC` Fine Histology Stratification (`ANYTIME_PRD`):** On `IDC` (`n = 128`, `299` events), `AnatPrior_Only (λ=0)` TV = `0.06538` vs `LOO` `0.25503` (gain `+0.18964`, patient Wilcoxon `p = 1.078e-15`); on `ILC` (`n = 16`, `30` events), `AnatPrior_Only (λ=0)` TV = `0.25000` vs `LOO` `0.40804` (gain `+0.15804`, patient Wilcoxon `p = 1.526e-04`).

### 4. Part B2 — Independent Swedish Registry `Riihimäki 2018` (`Expanded_12` vs `Canonical_5`, Zero External Refit)

#### Table B2 (Expanded_12, `N = 12` Primaries, `184449` Registry Events)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) |
| :--- | ---: | ---: | ---: | ---: |
| `PhysBlend_Biop_lam025` | **`0.12909`** | `0.10599` | `0.08950` | `0.02554` |
| `PhysBlend_Clin_lam050` | **`0.13665`** | `0.11196` | `0.06718` | `0.02633` |
| `PhysBlend_Clin_lam025` | **`0.14698`** | `0.12211` | `0.08245` | `0.02946` |
| `OrgaGemma_v3_Clin_Disagg` | **`0.15565`** | `0.15514` | `0.05903` | `0.03212` |
| `OrgaGemma_v2_Coarse_Clin` | **`0.15839`** | `0.15660` | `0.06333` | `0.03450` |
| `AnatPrior_Only_lam0` | **`0.16783`** | `0.13326` | `0.09159` | `0.03694` |
| `OrgaGemma_v3_Biop` | **`0.19844`** | `0.20590` | `0.06518` | `0.04143` |
| `LOO_NoModel` | **`0.33743`** | `0.34622` | `0.14257` | `0.12397` |

| Paired Contrast | Mean `TV` Gain | Wins | Exact Wilcoxon `p` (Floor) | `Null_1` Mean `TV` | `Null_1` Empirical `p` (`B=200`) |
| :--- | ---: | ---: | :--- | ---: | :--- |
| `LOO_minus_AnatPrior_Only` | **`+0.16960`** | `10/12` | `0.00488` (floor `0.00049`) | `0.27436` | p <= 1/201 (0.00498, floor set by B=200) |
| `LOO_minus_v3_Clin_Disagg` | **`+0.18178`** | `12/12` | `0.00049` (floor `0.00049`) | `0.27436` | p <= 1/201 (0.00498, floor set by B=200) |
| `LOO_minus_PhysBlend_Clin_025` | **`+0.19045`** | `12/12` | `0.00049` (floor `0.00049`) | `0.27436` | p <= 1/201 (0.00498, floor set by B=200) |
| `LOO_minus_v2_Coarse_Clin` | **`+0.17904`** | `11/12` | `0.00146` (floor `0.00049`) | `0.27436` | p <= 1/201 (0.00498, floor set by B=200) |
| `v2_Coarse_minus_v3_Clin_Disagg` | **`+0.00275`** | `2/12` | `0.75000` (floor `0.00049`) | `0.27436` | p = 0.98010 (197/201) |

#### Table B2 (Canonical_5, `N = 5` Primaries, `80719` Registry Events)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) |
| :--- | ---: | ---: | ---: | ---: |
| `PhysBlend_Biop_lam025` | **`0.12464`** | `0.12783` | `0.05452` | `0.02274` |
| `PhysBlend_Clin_lam050` | **`0.12998`** | `0.13128` | `0.04005` | `0.02498` |
| `PhysBlend_Clin_lam025` | **`0.13442`** | `0.13634` | `0.04691` | `0.02617` |
| `AnatPrior_Only_lam0` | **`0.14095`** | `0.13812` | `0.06151` | `0.03066` |
| `OrgaGemma_v3_Biop` | **`0.15339`** | `0.15047` | `0.04092` | `0.02663` |
| `OrgaGemma_v3_Clin_Disagg` | **`0.16293`** | `0.17659` | `0.05532` | `0.03238` |
| `OrgaGemma_v2_Coarse_Clin` | **`0.17953`** | `0.17659` | `0.07422` | `0.04144` |
| `LOO_NoModel` | **`0.34092`** | `0.35375` | `0.07588` | `0.11930` |

| Paired Contrast | Mean `TV` Gain | Wins | Exact Wilcoxon `p` (Floor) | `Null_1` Mean `TV` | `Null_1` Empirical `p` (`B=200`) |
| :--- | ---: | ---: | :--- | ---: | :--- |
| `LOO_minus_AnatPrior_Only` | **`+0.19997`** | `4/5` | `0.12500` (floor `0.06250`) (`underpowered_by_construction`) | `0.27949` | exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000) |
| `LOO_minus_v3_Clin_Disagg` | **`+0.17799`** | `5/5` | `0.06250` (floor `0.06250`) (`underpowered_by_construction`) | `0.27949` | exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000) |
| `LOO_minus_PhysBlend_Clin_025` | **`+0.20650`** | `5/5` | `0.06250` (floor `0.06250`) (`underpowered_by_construction`) | `0.27949` | exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000) |
| `LOO_minus_v2_Coarse_Clin` | **`+0.16139`** | `4/5` | `0.12500` (floor `0.06250`) (`underpowered_by_construction`) | `0.27949` | exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000) |
| `v2_Coarse_minus_v3_Clin_Disagg` | **`+0.01661`** | `2/5` | `0.50000` (floor `0.06250`) (`underpowered_by_construction`) | `0.27949` | exact finite-support p = 1.00000 (5/5, floor 1/5 = 0.20000) |

### 5. Part B3 — Direct `AnatPrior_Only (λ=0)` & `PhysBlend(λ)` External Biopsy Audit (`MET500+POG570` & Disjoint `MSK-CHORD 2024`-Only)

| External Biopsy Scope | `N` Units (`Biopsies`) | `AnatPrior (λ=0)` `TV` | `PhysBlend (λ=0.25)` `TV` | `PhysBlend (λ=0.50)` `TV` | `v3_Biop (λ=1.00)` `TV` | `LOO` `TV` | `LOO − AnatPrior (λ=0)` Gain | Exact Wilcoxon `p` | `Null_1` Empirical `p` (`B=200`, `q_m`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `MET500_POG570_min8` | `14` (`423`) | `0.36839` | `0.33851` | `0.31377` | **`0.30171`** | `0.37056` | **`+0.00218`** (`6/14`) | `0.80774` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |
| `MET500_POG570_min5` | `23` (`479`) | `0.41016` | `0.37838` | `0.35324` | **`0.33456`** | `0.39226` | **`-0.01790`** (`11/23`) | `0.77679` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |
| `CHORD_ONLY_min50` | `8` (`2314`) | `0.21783` | `0.16432` | `0.13450` | **`0.13604`** | `0.39255` | **`+0.17472`** (`7/8`) | `0.01562` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |
| `CHORD_ONLY_min20` | `11` (`2416`) | `0.24005` | `0.18126` | `0.14745` | **`0.14575`** | `0.37163` | **`+0.13158`** (`8/11`) | `0.01367` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00553`) |

### 6. Live Provenance (`15-3`, `26-3`) & Verification Checks (`F1`–`F8` Falsifiable + `S1`–`S8` SymPy/Z3 Separate)

- **Live cBioPortal Provenance (`User-Agent: Python-urllib/3.11`, `seed = 20261207`):** `msk_met_2021`: `25775/25775` samples (`truncated=False`, `25775` unique patients; `clinicalDataType=SAMPLE`: `319443` rows / `3` pages). `brca_mbcproject_2022`: `379/379` samples (`truncated=False`, `301` unique patients, `0` prior mentions on `origin/main`; `clinicalDataType=PATIENT`: `30901` rows / `4` pages; `clinicalDataType=SAMPLE`: `10522` rows / `2` pages). `metastatic_solid_tumors_mich_2017`: `500` samples (`truncated=False`); `pog570_bcgsc_2020`: `570` samples (`truncated=False`); `msk_chord_2024`: `25040` samples (`13015` raw overlap excluded → `11935` strictly disjoint patients). Cross-cohort overlap: `MSK ∩ MBCP = 0`, `MSK ∩ (MET500 ∪ POG570) = 0`, `MSK ∩ CHORD_only = 0`.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Untruncated live fetches across all 5 cBioPortal cohorts & 0 prior brca_mbcproject_2022 mentions on origin/main (prior=0) | `PASS` |
| `F2` | Falsifiable (`counted`) | Strict 12-1 null calibration across ALL parts (A, B1, B2 Expanded_12, B3): zero-external-fit Null_1 max marginal L1 < 1e-10 (obs=3.34e-13), max_entropy_abs_diff < 1e-4 (obs=9.98e-06), min external H_sd > 0 (obs=0.01258), AND both Null_1 (+0.01186) & Null_2 (+0.00369) beat LOO (>0.0) | `PASS` |
| `F3` | Falsifiable (`counted`) | Zero patient overlap between MSK-MET and all external cohorts (MSK∩MBCP=0, MSK∩MP=0, MSK∩CHORD_only=0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real zero-external-fit sentinel (flipped MBCP + 1000 MET500/POG570 + 3000 CHORD injected Brain biopsies via shared pipeline): train_diff=0.00e+00 == 0.0, min_ext_shift=0.3750 > 0.30 | `PASS` |
| `F5` | Falsifiable (`counted`) | Brute-force TV & JSD parity < 1e-14 across Part A + MBCP + External Biopsy units (tv_diff=1.11e-16, jsd_diff=0.00e+00) | `PASS` |
| `F6` | Falsifiable (`counted`) | PSV schema & uniqueness: 0 duplicates, lowercase is_control, 2404 control rows covering B=200 draws x 12 scopes + 4 exact finite-support Canonical_5 draws | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent disk PSV-to-JSON recomputation parity: max_abs_delta=1.64e-09 < 1e-7, rank_mismatches=0 | `PASS` |
| `F8` | Falsifiable (`counted`) | Exact D187 Part A MSK-MET reproduction (max_diff=0.00e+00 < 1e-12) and zero library warnings (warnings=0) | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | All 5 anatomical-vascular archetype vectors sum strictly to 20/20 == 1 | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Convex blend (1-lam)*A + lam*P preserves simplex sum == 1 | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | Sinkhorn IPF row renormalization strictly preserves simplex sum == 1 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | Exact Wilcoxon floor 2/2^12 < 0.05 (Expanded_12) while 2/2^5 = 0.0625 > 0.05 (Canonical_5) | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Convexity of Total Variation under PhysBlend convex combination | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | TV metric triangle inequality on simplex coordinates | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical permutation p-value bounds 1/(B+1) <= (hits+1)/(B+1) <= 1 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Exact patient-set partition identity card(CHORD_only) + card(CHORD cap MSK) == card(CHORD) | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Real zero-external-fit sentinel (`F4`, `+1000` injected `Brain` records into external cohorts through shared pipeline): `max_train_param_diff = 0.00e+00`, `max_ext_tv_shift = 0.8856`. Brute-force TV/JSD parity (`F5`): `max |tv_diff| = 1.11e-16`, `max |jsd_diff| = 0.00e+00`. Independent disk PSV-to-JSON recomputation (`F7`): `max |delta| = 1.64e-09`, `rank_mismatches = 0`. Embedded script SHA-256: `58add6ea753ef92bd942f2a7befb2c45c54a7f45e04632d112590f18991cb373`.

## Opposite findings

1. **Observable-Mismatch Boundary of `AnatPrior_Only (λ=0)` on External Biopsy Cohorts (`12-2`):** While zero-parameter `AnatPrior_Only (λ=0)` strongly beats `LOO` and `Null_1` on clinical-observable external cohorts (`brca_mbcproject_2022` `TV = 0.06436` vs `LOO` `0.27286`; `Riihimäki 2018` `Expanded_12` `TV = 0.16783` vs `LOO` `0.33743`) and on `MSK-CHORD`-only (`min_n=50` gain `+0.17472`), it **fails to beat `LOO` on `MET500 + POG570` biopsies** (`min_n=8` gain `+0.00218`, Wilcoxon `p = 0.80774`; `min_n=5` gain `-0.01790`, Wilcoxon `p = 0.77679`) and trails empirical `v3_Biop_Fine (λ=1.00)` on ALL four biopsy scopes because biopsy cohorts oversample accessible sites (liver/lymph nodes) and undersample bone/brain.
2. **What Strict Marginal- and Entropy-Matched Nulls Remove vs Cannot Refute (`12-1`):** Even after matching the exact empirical 6-site marginal (`max L1 = 3.34e-13`), exact row entropy (`2.24193` bits), and body-cavity super-basin membership (raising the null mean gain from `-0.08727` to `+0.01186` ABOVE `LOO`), `Null_1_MarginalEntropyWrongDrainage` cannot separate vascular first-pass mechanics from sub-cavity non-vascular tissue-microenvironment or embryologic similarity shared within the same drainage basin.
3. **Observable & Subtype Sensitivity on `brca_mbcproject_2022` (`ABST_MedR` & `ILC_only`) and Small-`N` Finite-Support Floor on `Riihimäki Canonical_5` (`07-4`, `10-2`):** On `brca_mbcproject_2022` medical-record abstracted `ABST_MedR` (`n = 242`), `AnatPrior_Only (λ=0)` drops to **`#6/8`** (`TV = 0.15435`, `Null_1` `p = 0.25871 (52/201)`) behind `OrgaGemma_v3_Genomic` (`#1`, `TV = 0.08069`), and on `ANYTIME_PRD ILC_only` (`n = 16`), `AnatPrior_Only (λ=0)` drops to **`#7/8`** (`TV = 0.25000`, behind `OrgaGemma_v3_Genomic` at `0.17137`), reflecting lobular peritoneal/GI tropism beyond baseline vascular mechanics. Meanwhile, on `Riihimäki Canonical_5` (`N = 5`, `4 PORTAL + 1 PULMONARY`), BOTH exact Wilcoxon (`floor = 0.06250`, `p = 0.12500`) AND the exact finite-support permutation (`5` distinct assignments, floor `1/5 = 0.20000`, `exact finite-support p = 0.20000 (1/5, floor 1/5 = 0.20000)`) are `underpowered_by_construction`, so `0.05` significance flips between `Expanded_12` (`Wilcoxon p = 0.00488`) and `Canonical_5`. Finally, `brca_mbcproject_2022` tests a single primary organ (`Breast Cancer`, with `25.5%` Batson self-retention in Part A `Null_1`, complemented by `0.0%` self-retention `Null_1_Deranged`), and while zero-refit `OrgaGemma_v3_Genomic` lowers TV relative to `v3_Clin` (`TV = 0.06645` vs `0.10447`), it remains close to `AnatPrior_Only` (`TV = 0.06436`) on `ANYTIME_PRD`.

## Exploratory

- **Scope & Research-Only Notice:** `D190` is a `not human-checked`, strictly exploratory computational audit resolving `REV-2026-12-07-12` (`12-1`, `12-2`, `12-3`, `12-4`) across `MSK-MET` (`n = 25775`), fresh `brca_mbcproject_2022` (`n = 301`), `Riihimäki 2018` (`N = 12` / `N = 5`), `MET500` (`n = 500`), `POG570` (`n = 570`), and disjoint `MSK-CHORD 2024`-only (`n = 11935`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `28.77s`.

## Corrections after review

Round REV-2026-12-08-01 recomputed from the PSV: AnatPrior mean TV 0.20459; the 200-draw nulls have mean TV 0.24432 (Null 1, min 0.20733), 0.25248 (Null 2, min 0.21801), 0.33965 (Null 3); the observed value is below every draw (rank 1/201, p = 1/201 is the floor). LOO 0.25618. BRCA cohort size at cBioPortal: brca_mbcproject_2022 has 379 samples (matches the filter chain's first step; the 301, 166, 144, 242 steps are the writer's, not recomputed). The Riihimaki 2018 and MBC patient-level numbers could not be recomputed here. Reading: this answers instruction 12-1 well, since the new nulls keep the site marginal and the row entropy and still sit below LOO only by 0.012; the prior beats them. The prior is still a hand-assigned drainage archetype per subtype (zero fitted parameters, not zero analyst choices) and its archetype map was fixed in D187, after looking at MSK-MET site tables, so the MSK-MET result is in-sample for the analyst. The external results (CHORD-only, Riihimaki Expanded_12, BRCA) are the better evidence; MET500+POG570 does not support the prior (p = 0.81).
