# Loop D187 Facts — `OrgaGemma v3` Axe 4 Zero-Parameter Anatomical-Vascular Prior (`A_{o->j}`), Seed-and-Soil Residual Matrix (`S_{h->j}`) Across `42` `MSK-MET` Subtypes, and Out-of-Institution `PhysBlend` Transfer (`MET500`+`POG570` & Disjoint `MSK-CHORD 2024`-Only) (`ext/D187`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **Cohort Reuse Disclosure (`05-4`):** `msk_met_2021` (training/Part A), `metastatic_solid_tumors_mich_2017`, `pog570_bcgsc_2020`, and `msk_chord_2024` were previously used in merged `D183`/`D184` on `origin/main @ 9518dbd` (`0` overlapping patients between `MSK-MET` and `MET500`/`POG570`, `0` between `MSK-MET` and `CHORD-only`, verified programmatically in `F3`). **PSV Filter (`21-3` & `24-2`):** `ext_d187_orgagemma_v3_anat_prior_and_seed_soil_summary.psv` holds `1390` data rows with lowercase boolean `is_control` (`true`/`false`): `390` primary rows (`is_control == false`) and `1000` matched-structure permutation null control rows (`is_control == true`, `B = 200` draws across Part A coarse-organ-block null and all `4` distinct Part B within-coarse-organ scopes; `0` duplicate key violations per `24-1`); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / BH-FDR multiple-testing correction): applied across the `m = 5` distinct headline matched-structure permutation tests (`q_5`); `2/5` headline matched-structure empirical p-values sit on the `1/201 = 0.00498` floor. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-10 (carried forward by REV-2026-12-07-11 / `11-1`; addressing `10-1` to `10-4` and `11-2`; off-main feedback memos `REV-2026-12-07-05`..`-11` were read from their feedback branches and are intentionally omitted from `## Files opened` because they are not on `origin/main @ 9518dbd`) — changed: **`10-1`**: removed easy primary-label shuffle from the headline, promoted the matched-structure nulls (Part A coarse-organ-block permutation null; Part B within-coarse-organ fine-subtype permutation null) into the headline stating explicitly what each removes and what it cannot refute, and reported the exact paired Wilcoxon `p` right next to the matched-structure permutation `p` (explicitly reproducing `D183`'s `MET500+POG570` `min_n=8` `LOO − v3_Biop` exact Wilcoxon `p = 0.13525`); **`10-2`**: evaluated TWO distinct inclusion thresholds on BOTH external benchmarks (`MET500+POG570` `min_n=8` vs `min_n=5`; `MSK-CHORD 2024`-only `min_n=50` vs `min_n=20`, explicitly noting `min_n=10` selects the identical `N = 11` subtypes because `0` shared CHORD subtypes lie in `[10, 19]`) and reported BOTH and whether the conclusion flips in the VERY FIRST headline sentence; **`10-4` & `11-1`**: answered `REV-2026-12-07-10` and `REV-2026-12-07-11` here item by item; not changed: **`10-3`** (requires extending `07-3`'s Lean-4 literal transcription audit to check JSON values against PSV; `D187` is an empirical Python organotropism package with zero `.lean` files so the Lean half does not apply, while `F7` independently verifies disk PSV-to-JSON recomputation parity `< 1e-8` across all observed and `B = 200` null rows), **`11-2`** (governs citing merged `#142` CellGemma K562 files from `origin/main` and reporting `CellGemma − LOO` first; `D187` evaluates anatomical-vascular metastasis priors on human metastatic clinical cohorts with zero CellGemma signatures, so `11-2` does not apply here).

## Rule commit seen

Rule commit seen: `9518dbde445a652194df72b73873277ceb64e3cd`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d183_orgagemma_v3_ontology_met500_pog570.json`
- `results/ext_d184_orgagemma_v3_genomic_and_chord_transfer.json`

## Search record

### 1. Executive Headline (`10-2` Two-Threshold Sensitivity FIRST, `10-1` Matched-Structure Null + Exact Paired Wilcoxon `p` Side-by-Side)

- **HEADLINE (`10-2` Inclusion-Threshold Sensitivity + `10-1` Matched-Structure Null & Exact Wilcoxon `p` FIRST):** Evaluating nested-CV `OrgaGemma_v3_PhysBlend = (1 - λ*)·A_{o->j} + λ*·P_v3_Biop` (with **`λ* = 1.00`** tuned strictly inside `MSK-MET` 5-fold patient CV, zero external fitting) across TWO distinct inclusion thresholds on BOTH out-of-institution metastatic biopsy benchmarks against the **`B = 200` within-coarse-organ fine-subtype matched-structure permutation null**: (1) **`MET500 + POG570`**: at **`min_n = 8`** (`N = 14` units, `423` biopsies, reproducing `D183`), `v2_Coarse − v3_PhysBlend` mean TV gain = **`+0.01264`** (exact paired Wilcoxon **`p = 0.49731`**, within-coarse null `p = 0.25373 (51/201)`, `q_5 = 0.25373`; while `LOO_NoModel − v3_Biop_Fine` = `+0.06885` with exact Wilcoxon **`p = 0.13525`** [`D183` `10-1` contrast], and `LOO_NoModel − v3_PhysBlend` = `+0.06885`, exact Wilcoxon **`p = 0.13525`**, within-coarse null `p = 0.25373 (51/201)`), and at **`min_n = 5`** (`N = 23` units, `479` biopsies), `v2_Coarse − v3_PhysBlend` = **`+0.02704`** (exact paired Wilcoxon **`p = 0.98544`**, within-coarse null `p = 0.10448 (21/201)`, `q_5 = 0.13060`; `LOO_NoModel − v3_PhysBlend` = `+0.05770`, exact Wilcoxon **`p = 0.24675`**, `LOO_NoModel − v3_Biop_Fine` = `+0.05770`, exact Wilcoxon `p = 0.24675`) — **the 0.05 within-coarse conclusion does NOT flip between min_n=8 and min_n=5**; (2) **Disjoint `MSK-CHORD 2024`-Only** (`0` patient overlap with `MSK-MET`): at **`min_n = 50`** (`N = 8` fine subtypes, `2314` biopsies), `v2_Coarse − v3_PhysBlend` = **`+0.03019`** (exact Wilcoxon **`p = 0.46875`**, within-coarse null `p = 0.00995 (2/201)`, `q_5 = 0.01658`; `LOO − v3_PhysBlend` = `+0.25652`, exact Wilcoxon `p = 0.00781`); at **`min_n = 20`** (`N = 11` fine subtypes, `2416` biopsies; identical to `min_n = 10` because `0` shared CHORD subtypes lie in `[10, 19]`, so `min_n = 10` is not double-counted in `q_5`), `v2_Coarse − v3_PhysBlend` = **`+0.04272`** (exact Wilcoxon **`p = 0.19336`**, within-coarse null `p <= 1/201 (0.00498, floor set by B=200)`, `q_5 = 0.01244`; `LOO − v3_PhysBlend` = `+0.22588`, exact Wilcoxon `p = 0.00684`) — the 0.05 within-coarse conclusion **does NOT flip between min_n=50 and min_n=20 (identical to min_n=10)**. The within-coarse-organ matched-structure null removes BOTH marginal site prevalence AND coarse-organ identity; it **cannot refute** coarse-organ-level vascular organotropism (shared by all fine subtypes of a coarse organ) or single-subtype coarse organs with zero within-organ permutation degrees of freedom (`1/14` at `min_n=8`, `3/23` at `min_n=5`, `1/8` at `CHORD min_n=50`, `1/11` at `CHORD min_n=20`; leaving `13/14`, `20/23`, `7/8`, and `10/11` multi-subtype units).
- **PART A HEADLINE (Zero-Parameter Anatomical-Vascular Prior `A_{o->j}` on `42` `MSK-MET` `v3-Clin` Subtypes):** With ZERO parameters fitted to `MSK-MET`, `AnatPrior_Only` achieves **`mean TV = 0.20459`** (`median = 0.18332`, `SD = 0.07045`) vs strongest no-prior baseline **`LOO_NoModel`** (`mean TV = 0.25618`, **`mean TV gain = +0.05159`**, `median = +0.05384`, `SD = 0.11284`, wins **`31/42`**, **paired Wilcoxon `p = 5.832e-03`**, **`B = 200` coarse-organ-block permutation null** mean `-0.08727 ± 0.02462`, **`p <= 1/201 (0.00498, floor set by B=200)`**, `q_5 = 0.01244`). Cross-observable inside `MSK-MET` (`(1 - λ)·A + λ·P_v3_Biop` predicting full-body clinical `v3-Clin` across all `42` subtypes) achieves its optimum at **`λ*_clin = 0.25`** (`TV = 0.18952` vs pure `A` `0.20459` and pure `v3_Biop` `0.31949`), which lowers TV below BOTH pure `A` and pure `v3_Biop` on clinical organotropism even though in-institution biopsy CV selects `λ* = 1.00`. The coarse-organ-block permutation null removes prior sharpness/entropy and accounts for coarse-organ clustering across all `42` subtypes (`24` coarse-organ blocks); it **cannot refute** non-vascular embryologic or tissue-microenvironment similarity shared by organs in the same anatomical cavity.

### 2. Part A — Zero-Parameter Anatomical-Vascular Prior (`A_{o->j}`) & Seed-and-Soil Residual Matrix (`S_{h->j} = P_clin - A`)

| Model (`Strongest First` on `42` `MSK-MET` `v3-Clin` Subtypes) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) |
| :--- | ---: | ---: | ---: | ---: |
| `AnatPrior_Only` | **`0.20459`** | `0.18332` | `0.07045` | `0.05458` |
| `LOO_NoModel` | **`0.25618`** | `0.23937` | `0.09192` | `0.07628` |
| `Uniform_6` | **`0.28555`** | `0.26871` | `0.08997` | `0.09648` |

#### Table A1 — Top Biological Seed-and-Soil Positive Excesses (`S_{h->j} = P_clin(h, j) - A_{o(h)->j} > 0`, Beyond Circulatory Mechanics)

| Fine Subtype (`CANCER_TYPE_DETAILED`) | Anatomical Class | Compartment | Observed `P_clin` | Prior `A_{o->j}` | Seed-and-Soil Residual `S_{h->j}` |
| :--- | :--- | :--- | ---: | ---: | ---: |
| `Uveal Melanoma` | `CAVAL_VENOUS_FIRSTPASS` | `Liver` | `0.3617` | `0.1000` | **`+0.2617`** |
| `Papillary Thyroid Cancer` | `BATSON_PELVIC_THORACIC` | `Lung` | `0.3822` | `0.1500` | **`+0.2322`** |
| `Stomach Adenocarcinoma` | `PORTAL_VENOUS` | `Peritoneum_Abdom` | `0.3745` | `0.1500` | **`+0.2245`** |
| `Gastrointestinal Stromal Tumor` | `PORTAL_VENOUS` | `Peritoneum_Abdom` | `0.3625` | `0.1500` | **`+0.2125`** |
| `Pancreatic Neuroendocrine Tumor` | `PORTAL_VENOUS` | `Liver` | `0.6420` | `0.4500` | **`+0.1920`** |
| `Poorly Differentiated Thyroid Cancer` | `BATSON_PELVIC_THORACIC` | `Lung` | `0.3311` | `0.1500` | **`+0.1811`** |
| `Melanoma of Unknown Primary` | `CAVAL_VENOUS_FIRSTPASS` | `Brain` | `0.2210` | `0.0500` | **`+0.1710`** |
| `Uterine Leiomyosarcoma` | `COELOMIC_PERITONEAL` | `Lung` | `0.3161` | `0.1500` | **`+0.1661`** |
| `Mucinous Adenocarcinoma of the Appendix` | `COELOMIC_PERITONEAL` | `Liver` | `0.3102` | `0.1500` | **`+0.1602`** |
| `Gallbladder Cancer` | `PORTAL_VENOUS` | `Peritoneum_Abdom` | `0.3081` | `0.1500` | **`+0.1581`** |

#### Table A2 — Largest Mechanical-Barrier / Negative Residuals (`S_{h->j} < 0`)

| Fine Subtype (`CANCER_TYPE_DETAILED`) | Anatomical Class | Compartment | Observed `P_clin` | Prior `A_{o->j}` | Residual `S_{h->j}` |
| :--- | :--- | :--- | ---: | ---: | ---: |
| `Cutaneous Squamous Cell Carcinoma` | `CAVAL_VENOUS_FIRSTPASS` | `Lymph_Node` | `0.0000` | `0.2500` | **`-0.2500`** |
| `Melanoma of Unknown Primary` | `CAVAL_VENOUS_FIRSTPASS` | `Lymph_Node` | `0.0000` | `0.2500` | **`-0.2500`** |
| `Cutaneous Melanoma` | `CAVAL_VENOUS_FIRSTPASS` | `Lymph_Node` | `0.0111` | `0.2500` | **`-0.2389`** |
| `Stomach Adenocarcinoma` | `PORTAL_VENOUS` | `Liver` | `0.2288` | `0.4500` | **`-0.2212`** |
| `Uveal Melanoma` | `CAVAL_VENOUS_FIRSTPASS` | `Lung` | `0.1862` | `0.4000` | **`-0.2138`** |
| `Leiomyosarcoma` | `CAVAL_VENOUS_FIRSTPASS` | `Lymph_Node` | `0.0522` | `0.2500` | **`-0.1978`** |

### 3. Part B — External Transfer Across Thresholds (`18-1` Strongest Comparator First, `10-1` Matched Null + Exact Wilcoxon `p`)

#### Table B (MET500_POG570, `min_n_8`, `N = 14` Units, `423` Biopsies)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) | Median `JSD` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `OrgaGemma_v3_Biop_Fine` | **`0.30171`** | `0.24995` | `0.15582` | `0.14526` | `0.10258` |
| `OrgaGemma_v3_PhysBlend` | **`0.30171`** | `0.24995` | `0.15582` | `0.14526` | `0.10258` |
| `OrgaGemma_v2_Coarse` | **`0.31436`** | `0.30209` | `0.14693` | `0.14344` | `0.11530` |
| `AnatPrior_Only` | **`0.36839`** | `0.36373` | `0.13078` | `0.19031` | `0.16778` |
| `LOO_NoModel` | **`0.37056`** | `0.33496` | `0.16276` | `0.17694` | `0.16375` |

| Paired Contrast (`TV Gain > 0` Favors 2nd Term) | Mean Gain | Median | `SD` | Wins / Losses | Exact Wilcoxon `p` (Floor `2/2^N`) | Within-Coarse Null `p` (`B=200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `v2_Coarse_minus_v3_PhysBlend` | `+0.01264` | `+0.00439` | `0.07554` | `8/5` (of `14`) | `0.49731` (floor `0.00012`) | p = 0.25373 (51/201) |
| `v2_Coarse_minus_v3_Biop_Fine` | `+0.01264` | `+0.00439` | `0.07554` | `8/5` (of `14`) | `0.49731` (floor `0.00012`) | p = 0.25373 (51/201) |
| `v3_Biop_Fine_minus_v3_PhysBlend` | `+0.00000` | `+0.00000` | `0.00000` | `0/0` (of `14`) | `1.00000` (floor `0.00012`) | NA (paired only) |
| `LOO_NoModel_minus_v3_PhysBlend` | `+0.06885` | `+0.08019` | `0.19057` | `9/5` (of `14`) | `0.13525` (floor `0.00012`) | p = 0.25373 (51/201) |
| `LOO_NoModel_minus_v3_Biop_Fine` | `+0.06885` | `+0.08019` | `0.19057` | `9/5` (of `14`) | `0.13525` (floor `0.00012`) | NA (paired only) |
| `LOO_NoModel_minus_AnatPrior_Only` | `+0.00218` | `-0.04140` | `0.20876` | `6/8` (of `14`) | `0.80774` (floor `0.00012`) | NA (paired only) |

#### Table B (MET500_POG570, `min_n_5`, `N = 23` Units, `479` Biopsies)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) | Median `JSD` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `OrgaGemma_v3_Biop_Fine` | **`0.33456`** | `0.32997` | `0.17139` | `0.17552` | `0.12362` |
| `OrgaGemma_v3_PhysBlend` | **`0.33456`** | `0.32997` | `0.17139` | `0.17552` | `0.12362` |
| `OrgaGemma_v2_Coarse` | **`0.36161`** | `0.35727` | `0.18461` | `0.19051` | `0.15518` |
| `LOO_NoModel` | **`0.39226`** | `0.31938` | `0.19870` | `0.21623` | `0.15697` |
| `AnatPrior_Only` | **`0.41016`** | `0.40000` | `0.16179` | `0.23586` | `0.18856` |

| Paired Contrast (`TV Gain > 0` Favors 2nd Term) | Mean Gain | Median | `SD` | Wins / Losses | Exact Wilcoxon `p` (Floor `2/2^N`) | Within-Coarse Null `p` (`B=200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `v2_Coarse_minus_v3_PhysBlend` | `+0.02704` | `+0.00000` | `0.16198` | `10/10` (of `23`) | `0.98544` (floor `0.00000`) | p = 0.10448 (21/201) |
| `v2_Coarse_minus_v3_Biop_Fine` | `+0.02704` | `+0.00000` | `0.16198` | `10/10` (of `23`) | `0.98544` (floor `0.00000`) | p = 0.10448 (21/201) |
| `v3_Biop_Fine_minus_v3_PhysBlend` | `+0.00000` | `+0.00000` | `0.00000` | `0/0` (of `23`) | `1.00000` (floor `0.00000`) | NA (paired only) |
| `LOO_NoModel_minus_v3_PhysBlend` | `+0.05770` | `+0.09247` | `0.25309` | `14/9` (of `23`) | `0.24675` (floor `0.00000`) | p = 0.10448 (21/201) |
| `LOO_NoModel_minus_v3_Biop_Fine` | `+0.05770` | `+0.09247` | `0.25309` | `14/9` (of `23`) | `0.24675` (floor `0.00000`) | NA (paired only) |
| `LOO_NoModel_minus_AnatPrior_Only` | `-0.01790` | `-0.07252` | `0.25944` | `11/12` (of `23`) | `0.77679` (floor `0.00000`) | NA (paired only) |

#### Table B (CHORD_ONLY, `min_n_50`, `N = 8` Units, `2314` Biopsies)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) | Median `JSD` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `OrgaGemma_v3_Biop_Fine` | **`0.13604`** | `0.13352` | `0.07414` | `0.03696` | `0.02508` |
| `OrgaGemma_v3_PhysBlend` | **`0.13604`** | `0.13352` | `0.07414` | `0.03696` | `0.02508` |
| `OrgaGemma_v2_Coarse` | **`0.16623`** | `0.16898` | `0.09606` | `0.04858` | `0.03688` |
| `AnatPrior_Only` | **`0.21783`** | `0.21095` | `0.08376` | `0.06204` | `0.05522` |
| `LOO_NoModel` | **`0.39255`** | `0.41720` | `0.11892` | `0.16613` | `0.17168` |

| Paired Contrast (`TV Gain > 0` Favors 2nd Term) | Mean Gain | Median | `SD` | Wins / Losses | Exact Wilcoxon `p` (Floor `2/2^N`) | Within-Coarse Null `p` (`B=200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `v2_Coarse_minus_v3_PhysBlend` | `+0.03019` | `+0.00307` | `0.08444` | `5/2` (of `8`) | `0.46875` (floor `0.00781`) | p = 0.00995 (2/201) |
| `v2_Coarse_minus_v3_Biop_Fine` | `+0.03019` | `+0.00307` | `0.08444` | `5/2` (of `8`) | `0.46875` (floor `0.00781`) | p = 0.00995 (2/201) |
| `v3_Biop_Fine_minus_v3_PhysBlend` | `+0.00000` | `+0.00000` | `0.00000` | `0/0` (of `8`) | `1.00000` (floor `0.00781`) | NA (paired only) |
| `LOO_NoModel_minus_v3_PhysBlend` | `+0.25652` | `+0.20163` | `0.16176` | `8/0` (of `8`) | `0.00781` (floor `0.00781`) | p = 0.00995 (2/201) |
| `LOO_NoModel_minus_v3_Biop_Fine` | `+0.25652` | `+0.20163` | `0.16176` | `8/0` (of `8`) | `0.00781` (floor `0.00781`) | NA (paired only) |
| `LOO_NoModel_minus_AnatPrior_Only` | `+0.17472` | `+0.19651` | `0.11462` | `7/1` (of `8`) | `0.01562` (floor `0.00781`) | NA (paired only) |

#### Table B (CHORD_ONLY, `min_n_20`, `N = 11` Units, `2416` Biopsies)

| Model (`Strongest First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) | Median `JSD` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `OrgaGemma_v3_Biop_Fine` | **`0.14575`** | `0.17344` | `0.08180` | `0.04074` | `0.02825` |
| `OrgaGemma_v3_PhysBlend` | **`0.14575`** | `0.17344` | `0.08180` | `0.04074` | `0.02825` |
| `OrgaGemma_v2_Coarse` | **`0.18847`** | `0.18051` | `0.09275` | `0.05814` | `0.05137` |
| `AnatPrior_Only` | **`0.24005`** | `0.21821` | `0.11076` | `0.07809` | `0.05476` |
| `LOO_NoModel` | **`0.37163`** | `0.41875` | `0.15942` | `0.16261` | `0.17250` |

| Paired Contrast (`TV Gain > 0` Favors 2nd Term) | Mean Gain | Median | `SD` | Wins / Losses | Exact Wilcoxon `p` (Floor `2/2^N`) | Within-Coarse Null `p` (`B=200`) |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `v2_Coarse_minus_v3_PhysBlend` | `+0.04272` | `+0.00376` | `0.08029` | `7/3` (of `11`) | `0.19336` (floor `0.00098`) | p <= 1/201 (0.00498, floor set by B=200) |
| `v2_Coarse_minus_v3_Biop_Fine` | `+0.04272` | `+0.00376` | `0.08029` | `7/3` (of `11`) | `0.19336` (floor `0.00098`) | p <= 1/201 (0.00498, floor set by B=200) |
| `v3_Biop_Fine_minus_v3_PhysBlend` | `+0.00000` | `+0.00000` | `0.00000` | `0/0` (of `11`) | `1.00000` (floor `0.00098`) | NA (paired only) |
| `LOO_NoModel_minus_v3_PhysBlend` | `+0.22588` | `+0.20325` | `0.22109` | `9/2` (of `11`) | `0.00684` (floor `0.00098`) | p <= 1/201 (0.00498, floor set by B=200) |
| `LOO_NoModel_minus_v3_Biop_Fine` | `+0.22588` | `+0.20325` | `0.22109` | `9/2` (of `11`) | `0.00684` (floor `0.00098`) | NA (paired only) |
| `LOO_NoModel_minus_AnatPrior_Only` | `+0.13158` | `+0.14903` | `0.12547` | `8/3` (of `11`) | `0.01367` (floor `0.00098`) | NA (paired only) |

### 4. Live Provenance (`15-3`, `26-3`) & Verification Checks (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Live cBioPortal Provenance (`User-Agent: Python-urllib/3.11`, `seed = 20261207`):** `msk_met_2021`: `25775/25775` samples (`truncated=False`, `25775` unique patients; `clinicalDataType=SAMPLE`: `267893` rows / `3` pages; `clinicalDataType=PATIENT`: `224455` rows / `23` pages). `metastatic_solid_tumors_mich_2017`: `500/500` samples (`truncated=False`, `500` unique patients; `clinicalDataType=SAMPLE`: `1999` rows / `1` pages; `clinicalDataType=PATIENT`: `3025` rows / `1` pages). `pog570_bcgsc_2020`: `570/570` samples (`truncated=False`, `570` unique patients; `clinicalDataType=SAMPLE`: `2280` rows / `1` pages; `clinicalDataType=PATIENT`: `4331` rows / `1` pages). `msk_chord_2024`: `25040/25040` samples (`truncated=False`, `24950` unique patients; raw overlap with `MSK-MET` = `13015` excluded → **`11935` strictly disjoint `CHORD-only` patients**, `0` overlap after filter; `clinicalDataType=SAMPLE`: `40218` rows / `2` pages; `clinicalDataType=PATIENT`: `548175` rows / `55` pages). Cross-institution overlap: `MSK ∩ (MET500 ∪ POG570) = 0`, `MET500 ∩ POG570 = 0`, `MSK ∩ CHORD_only = 0`. Nested-CV blend tuning strictly inside `MSK-MET`: **`λ* = 1.00`** (`MSK-MET` 5-fold CV mean TV = `0.19181` vs pure `A` at `λ=0`: `0.37508`, vs pure `v3_Biop` at `λ=1`: `0.19181`).

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Untruncated live fetches across all 4 cohorts (MSK=25775, MET500=500, POG570=570, CHORD=25040) | `PASS` |
| `F2` | Falsifiable (`counted`) | All 42 major MSK-MET subtypes explicitly mapped to zero-parameter anatomical archetypes with simplex sums == 1.0 (all_explicit=True, all_simplex_ok=True) | `PASS` |
| `F3` | Falsifiable (`counted`) | Zero patient overlap between MSK-MET and external cohorts (MSK∩(MET500∪POG570)=0, MET500∩POG570=0, MSK∩CHORD_only=0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real zero-external-fit sentinel (+1000 injected Brain records in MET500/POG570/CHORD via shared pipeline): max_lambda_diff=0.00e+00, max_prob_diff=0.00e+00, max_ext_tv_shift=0.5095 > 0.1 | `PASS` |
| `F5` | Falsifiable (`counted`) | Independent brute-force TV & JSD parity < 1e-15 across all Part A subtypes & all Part B external units (max_tv_diff=1.11e-16, max_jsd_diff=0.00e+00) | `PASS` |
| `F6` | Falsifiable (`counted`) | PSV schema & uniqueness: 0 duplicate keys (observed=0), lowercase is_control, 1000 control rows covering B=200 draws x 5 distinct matched nulls | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent disk PSV-to-JSON recomputation parity (incl. Uniform_6 & lambda curves): max|delta| < 1e-8 and 0 rank mismatches (observed=4.97e-09, rank_mismatches=0) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero library warnings captured (observed=0) and D183 MET500+POG570 min_n=8 N=14 reproduction (observed N=14, min_n=5 N=23) | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | All 5 rational anatomical-vascular prior vectors sum strictly to 20/20 = 1 | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | Convex blend (1 - lambda)*A + lambda*P preserves simplex normalization == 1 | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | Zero-sum conservation of seed-and-soil residual sum_j (P_clin - A) == 0 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | TV(P_clin, A) equals positive excess mass of seed-and-soil residual S | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Convexity of Total Variation under PhysBlend convex combination | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | TV metric triangle inequality holds over probability simplex | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical permutation p-value bounds 1/(B+1) <= (hits+1)/(B+1) <= 1 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Exact patient-set partition identity |CHORD_only| + |CHORD cap MSK| == |CHORD| | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Real zero-external-fit sentinel (`F4`, `+1000` injected `Brain` records into external cohorts through shared pipeline): `max_lambda_diff = 0.00e+00`, `max_train_prob_diff = 0.00e+00`, `max_ext_tv_shift = 0.5095`. Brute-force TV/JSD parity (`F5`, Part A + all Part B units): `max |tv_diff| = 1.11e-16`, `max |jsd_diff| = 0.00e+00`. Independent disk PSV-to-JSON recomputation (`F7`): `max |delta| = 4.97e-09`, `rank_mismatches = 0`. Embedded script SHA-256: `4cb186f79a0e278ff9368fd7a0473357fc0c056b7daf60d6f0c1ac0b8983747e`.

## Opposite findings

1. **Fine-Over-Coarse & `PhysBlend` Gains Remain Modest and Sensitive to Small `N` / Inclusion Threshold (`10-1`, `10-2`):** On `MET500 + POG570` (`min_n = 8`, `N = 14`), `LOO_NoModel − v3_Biop_Fine` achieves `+0.0688` mean TV gain (`wins 9/14`), and its exact paired Wilcoxon `p = 0.13525` does NOT cross 0.05 (directly answering `REV-2026-12-07-10` / `10-1`), while `v2_Coarse − v3_PhysBlend` is `+0.01264` (`exact Wilcoxon p = 0.49731`, within-coarse null `p = 0.25373 (51/201)`). Expanding to `min_n = 5` (`N = 23`) gives `v2_Coarse − v3_PhysBlend = +0.02704` (`Wilcoxon p = 0.98544`, within-coarse null `p = 0.10448 (21/201)`), illustrating how small-sample external biopsy counts widen subtype-level TV variance.
2. **`AnatPrior_Only` (`TV = 0.2046` on `v3-Clin`) vs Empirical Fine Subtype Models on Biopsy Cohorts:** Although the zero-parameter anatomical prior beats `LOO_NoModel` on full-body clinical `DMETS_DX_*` incidence across `42` `MSK-MET` subtypes (`TV gain = +0.05159`, Wilcoxon `p = 5.832e-03`, coarse-block null `p <= 1/201 (0.00498, floor set by B=200)`), on external biopsy cohorts (`MET500+POG570` `TV = 0.3684` vs `0.3017`, `MSK-CHORD` `TV = 0.2400` vs `0.1457`), `AnatPrior_Only` trails empirical `v3_Biop_Fine` because biopsied sites reflect clinical accessibility (liver/lymph-node over-representation and bone/brain under-representation) plus biological seed-and-soil organotropism (`S_{h->j}`).
3. **Nested-CV `λ* = 1.00` on Biopsy CV vs Cross-Observable `λ*_clin = 0.25` and Cohort Reuse (`05-4`):** Because `MSK-MET` biopsy histograms reflect clinical biopsy accessibility rather than full-body clinical incidence and have large subtype counts, 5-fold biopsy CV inside `MSK-MET` selects `λ* = 1.00`, so `OrgaGemma_v3_PhysBlend` collapses identically to `OrgaGemma_v3_Biop_Fine` (`v3_Biop − v3_PhysBlend = +0.00000`) (whereas cross-observable prediction of full-body `v3-Clin` selects `λ*_clin = 0.25`). Moreover, all four cohorts were previously evaluated in merged `D183`/`D184` on `origin/main @ 9518dbd`, so Part B is a hypothesis-testing model-architecture audit on reused external cohorts rather than a brand-new unseen dataset.

## Exploratory

- **Scope & Research-Only Notice:** `D187` is a `not human-checked`, strictly exploratory computational audit evaluating a zero-parameter human anatomical-vascular prior `A_{o->j}`, seed-and-soil residuals `S_{h->j}`, and nested-CV `OrgaGemma_v3_PhysBlend` across `MSK-MET` (`n = 25775`), `MET500` (`n = 500`), `POG570` (`n = 570`), and strictly disjoint `MSK-CHORD 2024`-only (`n = 11935`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `60.16s`.

## Corrections after review

Round REV-2026-12-07-12 recomputed from the PSV: AnatPrior mean TV 0.20459, LOO 0.25618; coarse-block null mean -0.08727 (SD 0.02462, 200 draws); CHORD min_n 50 LOO minus PhysBlend +0.25652, 8/8 wins, Wilcoxon p = 0.00781; MET500+POG570 min_n 8 LOO gain +0.06885, p = 0.13525 (match). My Wilcoxon for the v2-Coarse contrast at min_n 8 is 0.463 (scipy, ties) against the writer's 0.497; the conclusion does not change. Reading: (1) the tuned lambda is 1.00, so PhysBlend equals the biopsy model on the external cohorts and the anatomical prior is not tested there; (2) the coarse-block null has mean -0.087, so any sensible prior beats it: it is the weak-control pattern of instruction 10-1 again, not a structure-matched control.
