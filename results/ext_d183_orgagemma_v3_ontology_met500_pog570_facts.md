# Loop D183 Facts — `OrgaGemma v3-Core` Fine-Ontology (`v3-Biop` vs `v3-Clin` vs `v2-Coarse`) Trained on Reused `MSK-MET` (`n = 25775`) and Evaluated Out-of-Institution on Fresh Unique `MET500` (`n = 500`) & `POG570` (`n = 570`) (`N = 14` Subtype Units, `0` Prior `ext_d*` Mentions) (`ext/D183`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d183_orgagemma_v3_ontology_met500_pog570_summary.psv` holds `540` rows with lowercase boolean `is_control` (`true`/`false`): `140` primary rows (`is_control == false`, covering Part A MSK-MET distortion tables, Part B scope summaries, and ALL `14 × 5 = 70` external `(cohort, subtype, model)` rows) and `400` structure-matched permutation null control rows (`is_control == true`: `200` Null 1 primary-label permutation draws + `200` Null 2 within-coarse-organ fine-subtype permutation draws; `0` duplicate key violations per `24-1`); filter `is_control == false` before aggregating primary metrics. Multiplicity: `multiplicity (BH-FDR multiple-testing correction)` applied across the `m = 2` structure-matched permutation tests (`q_2`) and the `m = 4` comparator contrast family (`q_4`); `1/2` primary empirical p-values sit on the `1/201 = 0.00498` floor. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-07 (carried forward by REV-2026-12-07-08 / `08-1` and REV-2026-12-07-09 / `09-1`; all three feedback memos were read from their off-main feedback branches and are intentionally omitted from `## Files opened` because they are not on `origin/main @ eac2cf8`) — changed: **`07-1`**: paired TWO structure-matched nulls (`B = 200` primary-label permutations removing marginal site prevalence, AND `B = 200` within-coarse-organ fine-subtype permutations removing coarse organ identity) and stated in the VERY FIRST headline sentence below which trivial data structure each null removes and which hypothesis it leaves; **`07-4`**: explicitly stated exact discrete two-sided signed-rank Wilcoxon floors `2/2^N` (`0.125` at `N = 4`, `0.0625` at `N = 5`, `0.03125` on `POG570` `N = 6`, `0.00781` on `MET500` `N = 8`, `0.00012` pooled `N = 14`) noting that whenever any stratum has `N <= 5` targets/subtypes no Wilcoxon test can pass at `0.05` and the pooled `B = 200` permutation tests carry the conclusion; not changed: **`07-2`** (requires closing the 4-package unstratified graph-curvature family across D175/D178/D179/D180; `D183` builds and evaluates an empirical organotropism distribution-transfer model on metastatic clinical cohorts with zero Forman-Ricci curvature graphs, so `07-2` is outside this package's scope), **`07-3`** (requires a script checking transcription of Lean 4 literal constants against merged PSV/JSON files; `D183` is an empirical Python multi-cohort transfer package containing zero `.lean` files, so `07-3` does not apply here).

## Rule commit seen

Rule commit seen: `eac2cf8bb54d4bf2e93cf0733082e14b9aa0387a`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Executive Headline (`07-1` Structure-Matched Nulls FIRST, `18-1` Strongest Comparator FIRST, `05-4` Freshness)

- **HEADLINE (`07-1` Structure Removed & Hypothesis Remaining FIRST):** On TWO 100% fresh out-of-institution human metastatic biopsy cohorts (`metastatic_solid_tumors_mich_2017` [`MET500`, `N = 8` fine subtypes] and `pog570_bcgsc_2020` [`POG570`, `N = 6` fine subtypes]; pooled **`N = 14` `(cohort, fine_subtype)` evaluation units**, `423` harmonized metastatic biopsies, `0` overlapping MSK patients across `25775` MSK / `500` MET500 / `570` POG570 unique patient IDs, `0` overlapping MET500/POG570 patient IDs, zero fitting on external cohorts or Riihimäki 2018): (1) **Null 1 (`B = 200` within-cohort primary-label permutations)** removes marginal external-cohort metastatic biopsy site prevalence across subtypes and leaves the hypothesis of whether MSK-trained OrgaGemma_v3_Biop_Fine primary-subtype organotropism transfers out-of-institution above LOO_NoModel and random primary-label assignment — `OrgaGemma_v3_Biop_Fine` achieves pooled **`mean TV = 0.3017`** (`median = 0.2499`, `SD = 0.1558`, `mean JSD = 0.1453`) vs `LOO_NoModel` (`mean TV = 0.3706`, `TV_gain = +0.0688`, `med = +0.0802`, wins `9/14`, Null 1 mean `-0.1888 ± 0.0266` [negative under shuffled labels because `LOO_NoModel` tracks the cohort marginal while subtype-specific `v3_Biop` diverges from shuffled labels; direct `TV(v3_Biop)` = `0.3017` vs Null 1 `0.3730`, p <= 1/201 (0.00498, floor set by B=200)], declared upper-tail **p <= 1/201 (0.00498, floor set by B=200)**, `q_2 = 0.00995`, `supports declared upper tail (primary-label permutation null, empirical p < 0.05)`); and (2) **Null 2 (`B = 200` within-coarse-organ fine-subtype permutations)** removes coarse organ identity (CANCER_TYPE) and leaves the hypothesis of whether fine-ontology OrgaGemma_v3_Biop_Fine lowers TV relative to coarse OrgaGemma_v2_Coarse beyond random within-coarse-organ fine-subtype reassignment — against the **strongest pooled comparator `OrgaGemma_v2_Coarse` (`18-1`, named FIRST; `mean TV = 0.3144`)**, `OrgaGemma_v3_Biop_Fine` achieves `TV_gain(OrgaGemma_v2_Coarse - OrgaGemma_v3_Biop_Fine) = +0.0126` (`median = +0.0044`, `SD = 0.0755`, wins `8/14`); specifically on the fine-over-coarse contrast (`OrgaGemma_v2_Coarse - OrgaGemma_v3_Biop_Fine = +0.0126`, Null 2 mean `-0.0084 ± 0.0270`), declared upper-tail is **p = 0.21891 (rank #44/201)**, `q_2 = 0.21891`, `null on declared upper tail (does not beat within-coarse-organ fine-subtype null)` (multi-subtype organs only `N = 13`: `TV_gain = +0.0136` vs Null 2 `-0.0090`, p = 0.21891 (rank #44/201)). Among all pooled comparators, `OrgaGemma_v3_Biop_Fine` vs `OrgaGemma_v3_Clin_Fine` yields the largest mean TV gain among the `4` pooled comparators: `TV_gain(OrgaGemma_v3_Clin_Fine - OrgaGemma_v3_Biop_Fine) = +0.1288` (`med = +0.1161`, `SD = 0.1503`, wins `12/14`, exact Wilcoxon `p = 0.02454`, `q_4 = 0.09814`).
- **Freshness & Round-Uniqueness Line (`05-4`):** metastatic_solid_tumors_mich_2017 (MET500) and pog570_bcgsc_2020 (POG570) each have 0 prior mentions across all 551 ext_d* files on origin/main @ eac2cf8; both fresh cohorts are unique to this package in this round (not shared with any other round package). msk_met_2021 is explicitly disclosed as a reused training cohort (including D27/D30).
- **Model Naming Transparency (`WRITER-INSTRUCTIONS.md`):** On `origin/main`, `OrgaGemma` (`D26`–`D28`, `D30`) names the spatial/organ-level organotropism model line. Here `OrgaGemma v3-Core` defines two transparent, zero-hyperparameter empirical conditional probability arms trained strictly on `msk_met_2021` (`n = 25775`): `OrgaGemma_v3_Biop_Fine` (fine `CANCER_TYPE_DETAILED` biopsy-site frequencies over `6` canonical compartments) and `OrgaGemma_v3_Clin_Fine` (fine `CANCER_TYPE_DETAILED` normalized `DMETS_DX_*` clinical metastasis rates), benchmarked against coarse `OrgaGemma_v2_Coarse` (`CANCER_TYPE` biopsy frequencies), `MSK_Pooled`, and `LOO_NoModel`.
- **Exact Small-`N` Wilcoxon Floor Disclosure (`07-4`):** For any stratum with `N <= 5` targets/subtypes, the exact two-sided signed-rank Wilcoxon discrete floor (`2/2^4 = 0.125` at `N = 4`; `2/2^5 = 0.0625` at `N = 5`) exceeds `0.05`, so no per-target Wilcoxon test can pass at `0.05`. Here `POG570` (`N = 6`) has floor `0.03125`, `MET500` (`N = 8`) has floor `0.00781`, and pooled `N = 14` has floor `0.00012`; the pooled `B = 200` structure-matched permutation tests (Null 1 & Null 2) carry the primary inference.

### 2. Part A — Inside `MSK-MET` (`n = 25775` Samples) Ontology Coarse-Pooling & Clinical-vs-Biopsy Selection Distortion

- **Biopsy-Selection Distortion Summary (`v3-Clin` [`DMETS_DX_*`] vs `v3-Biop` [`METASTATIC_SITE`]):** Across `42` major fine subtypes in `msk_met_2021`, `mean TV(v3-Clin, v3-Biop) = 0.3195` (`median = 0.3031`, `SD = 0.1292`, max `0.7778`). Sequenced biopsies systematically under-represent **Bone** (`mean Biop - Clin = -0.1014`, negative in `97.6%` of subtypes) and **CNS/Brain** (`mean Biop - Clin = -0.0195`, negative in `73.8%` of subtypes), while enriching accessible visceral/nodal biopsies such as **Liver** (`mean Biop - Clin = +0.0530`).

#### Table A1 — Within-Coarse-Organ Fine-Subtype Divergence Resolved by `OrgaGemma v3` Ontology (`msk_met_2021`)

| Coarse Organ (`v2` Pooled) | Fine Subtype A (`n` Biop) | Fine Subtype B (`n` Biop) | `TV(Biop)` | `JSD(Biop)` | `TV(Clin)` | `JSD(Clin)` |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `Esophagogastric Cancer` | `Esophageal Adenocarcinoma` (`63`) | `Stomach Adenocarcinoma` (`67`) | **`0.3404`** | `0.1712` | `0.2740` | `0.0653` |
| `Esophagogastric Cancer` | `Esophageal Adenocarcinoma` (`63`) | `Adenocarcinoma of the Gastroesophageal Junction` (`19`) | **`0.2648`** | `0.1298` | `0.1876` | `0.0549` |
| `Esophagogastric Cancer` | `Stomach Adenocarcinoma` (`67`) | `Adenocarcinoma of the Gastroesophageal Junction` (`19`) | **`0.3637`** | `0.1476` | `0.2077` | `0.0402` |
| `Hepatobiliary Cancer` | `Hepatocellular Carcinoma` (`20`) | `Intrahepatic Cholangiocarcinoma` (`71`) | **`0.4669`** | `0.2561` | `0.1644` | `0.0231` |
| `Hepatobiliary Cancer` | `Hepatocellular Carcinoma` (`20`) | `Gallbladder Cancer` (`50`) | **`0.6400`** | `0.4605` | `0.3510` | `0.1101` |
| `Hepatobiliary Cancer` | `Intrahepatic Cholangiocarcinoma` (`71`) | `Gallbladder Cancer` (`50`) | **`0.4606`** | `0.2081` | `0.1866` | `0.0461` |
| `Breast Cancer` | `Breast Invasive Ductal Carcinoma` (`653`) | `Breast Invasive Lobular Carcinoma` (`89`) | **`0.2806`** | `0.1023` | `0.1966` | `0.0494` |
| `Non-Small Cell Lung Cancer` | `Lung Adenocarcinoma` (`1118`) | `Lung Squamous Cell Carcinoma` (`103`) | **`0.0397`** | `0.0142` | `0.0877` | `0.0106` |

### 3. Part B — Strictly Out-of-Institution External Transfer on Fresh `MET500` & `POG570` (`N = 14` Subtype Units)

- **Deterministic `BIOPSY_SITE` Harmonization (`6` Canonical Compartments: `Liver, Lymph_Node, Lung, Bone, Peritoneum_Abdom, Brain`):** `MET500` (`metastatic_solid_tumors_mich_2017`): `500` metastatic biopsies -> `401` harmonized to canonical `6` sites (`99` non-canonical sites such as skin/chest wall/pleura excluded) -> **`8` qualifying fine subtypes (`n >= 8`, `201` biopsies)**. `POG570` (`pog570_bcgsc_2020`): `570` total biopsies -> `438` strictly `SAMPLE_TYPE == Metastatic` -> `364` harmonized to canonical `6` sites -> **`6` qualifying fine subtypes (`n >= 8`, `222` biopsies)**.

#### Table B1 — Model Performance Across Scopes (`OrgaGemma_v3_Biop_Fine` vs Comparators Ordered Strongest-First per `18-1`)

| Scope (`N` Units, Biopsies) | Model (`Strongest Comparator First`) | Mean `TV` | Median `TV` | `SD(TV)` | Mean `JSD` (bits) | Median `JSD` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `POOLED_MET500_POG570` (`N=14`, `n=423`) | `OrgaGemma_v3_Biop_Fine` **(target)** | **`0.3017`** | `0.2499` | `0.1558` | `0.1453` | `0.1026` |
| `POOLED_MET500_POG570` (`N=14`, `n=423`) | `OrgaGemma_v2_Coarse` **(strongest comp)** | **`0.3144`** | `0.3021` | `0.1469` | `0.1434` | `0.1153` |
| `POOLED_MET500_POG570` (`N=14`, `n=423`) | `LOO_NoModel` | **`0.3706`** | `0.3350` | `0.1628` | `0.1769` | `0.1638` |
| `POOLED_MET500_POG570` (`N=14`, `n=423`) | `MSK_Pooled` | **`0.3813`** | `0.3852` | `0.1467` | `0.1908` | `0.1740` |
| `POOLED_MET500_POG570` (`N=14`, `n=423`) | `OrgaGemma_v3_Clin_Fine` | **`0.4305`** | `0.4346` | `0.1485` | `0.2269` | `0.1860` |
| `MET500` (`N=8`, `n=201`) | `OrgaGemma_v3_Biop_Fine` **(target)** | **`0.3124`** | `0.2796` | `0.1796` | `0.1579` | `0.1026` |
| `MET500` (`N=8`, `n=201`) | `OrgaGemma_v2_Coarse` **(strongest comp)** | **`0.3146`** | `0.3469` | `0.1307` | `0.1511` | `0.1381` |
| `MET500` (`N=8`, `n=201`) | `MSK_Pooled` | **`0.3847`** | `0.3852` | `0.1279` | `0.1926` | `0.1740` |
| `MET500` (`N=8`, `n=201`) | `OrgaGemma_v3_Clin_Fine` | **`0.4002`** | `0.3523` | `0.1811` | `0.2149` | `0.1515` |
| `MET500` (`N=8`, `n=201`) | `LOO_NoModel` | **`0.4176`** | `0.4140` | `0.1369` | `0.2094` | `0.1999` |
| `POG570` (`N=6`, `n=222`) | `OrgaGemma_v3_Biop_Fine` **(target)** | **`0.2875`** | `0.2437` | `0.1325` | `0.1284` | `0.0926` |
| `POG570` (`N=6`, `n=222`) | `LOO_NoModel` **(strongest comp)** | **`0.3079`** | `0.2678` | `0.1854` | `0.1336` | `0.0775` |
| `POG570` (`N=6`, `n=222`) | `OrgaGemma_v2_Coarse` | **`0.3140`** | `0.2477` | `0.1795` | `0.1332` | `0.0840` |
| `POG570` (`N=6`, `n=222`) | `MSK_Pooled` | **`0.3768`** | `0.3931` | `0.1818` | `0.1885` | `0.1931` |
| `POG570` (`N=6`, `n=222`) | `OrgaGemma_v3_Clin_Fine` | **`0.4710`** | `0.4872` | `0.0893` | `0.2429` | `0.2397` |
| `MULTI_SUBTYPE_ORGANS_ONLY` (`N=13`, `n=346`) | `OrgaGemma_v3_Biop_Fine` **(target)** | **`0.3168`** | `0.2707` | `0.1512` | `0.1531` | `0.1080` |
| `MULTI_SUBTYPE_ORGANS_ONLY` (`N=13`, `n=346`) | `OrgaGemma_v2_Coarse` **(strongest comp)** | **`0.3304`** | `0.3365` | `0.1395` | `0.1512` | `0.1210` |
| `MULTI_SUBTYPE_ORGANS_ONLY` (`N=13`, `n=346`) | `LOO_NoModel` | **`0.3657`** | `0.3251` | `0.1683` | `0.1769` | `0.1499` |
| `MULTI_SUBTYPE_ORGANS_ONLY` (`N=13`, `n=346`) | `MSK_Pooled` | **`0.3805`** | `0.3786` | `0.1527` | `0.1920` | `0.1730` |
| `MULTI_SUBTYPE_ORGANS_ONLY` (`N=13`, `n=346`) | `OrgaGemma_v3_Clin_Fine` | **`0.4471`** | `0.4521` | `0.1405` | `0.2385` | `0.2021` |

#### Table B2 — Pooled Paired `TV_gain` & `JSD_gain` of `OrgaGemma_v3_Biop_Fine` Over Every Comparator (`m = 4` BH-FDR `q_4` + Structure-Matched Nulls `q_2`)

| Comparator (`Strongest First`, `18-1`) | Mean `TV_gain` (`Med`, `SD`) | Wins / Ties / Losses | Mean `JSD_gain` | Exact Wilcoxon `p` (`q_4`, floor) | Structure-Matched Null (`B = 200`) & Declared Upper `p` (`q_2`) |
| :--- | :--- | :--- | ---: | :--- | :--- |
| `OrgaGemma_v2_Coarse` | **`+0.0126`** (`+0.0044`, `0.0755`) | `8/1/5` | `-0.0018` | `0.49731` (`q_4=0.49731`, floor `0.00024`) | Null 2 (within-coarse): `-0.0084 ± 0.0270`; p = 0.21891 (rank #44/201) (`q_2=0.21891`) |
| `LOO_NoModel` | **`+0.0688`** (`+0.0802`, `0.1906`) | `9/0/5` | `+0.0317` | `0.13525` (`q_4=0.20410`, floor `0.00012`) | Null 1 (primary-label): `-0.1888 ± 0.0266`; p <= 1/201 (0.00498, floor set by B=200) (`q_2=0.00995`) |
| `MSK_Pooled` | **`+0.0796`** (`+0.0937`, `0.2000`) | `9/0/5` | `+0.0455` | `0.15308` (`q_4=0.20410`, floor `0.00012`) | Null 1 (primary-label): `-0.0688`; p <= 1/201 (0.00498, floor set by B=200) |
| `OrgaGemma_v3_Clin_Fine` | **`+0.1288`** (`+0.1161`, `0.1503`) | `12/0/2` | `+0.0816` | `0.02454` (`q_4=0.09814`, floor `0.00012`) | Observable-matching test (`v3-Biop` vs `v3-Clin`) |

- **Opposite-Tail Disclosures (`05-2`, Strictly `exploratory`):** Null 1 opposite (lower) tail: p = 1.00000 (rank #201/201); Null 2 opposite (lower) tail: p = 0.78607 (rank #158/201).

#### Table B3 — Complete Per-Unit Out-of-Institution Breakdown (`ALL` `N = 14` `(Cohort, Fine Subtype)` Units)

| Cohort | Fine Subtype (`Coarse Organ`, `n` Biop) | `TV(v3-Biop)` | `TV(v2-Coarse)` | `TV(LOO)` | `TV(MSK-Pool)` | `TV(v3-Clin)` | `Gain vs v2` | `Gain vs v3-Clin` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `MET500` | `Prostate Adenocarcinoma` (`Prostate Cancer`, `n=77`) | **`0.1055`** | `0.1055` | `0.4342` | `0.3919` | `0.2157` | `+0.0000` | `+0.1102` |
| `MET500` | `Breast Invasive Ductal Carcinoma` (`Breast Cancer`, `n=60`) | **`0.1645`** | `0.1715` | `0.2833` | `0.2448` | `0.3595` | `+0.0070` | `+0.1951` |
| `MET500` | `Extrahepatic Cholangiocarcinoma` (`Hepatobiliary Cancer`, `n=12`) | **`0.2292`** | `0.2677` | `0.4206` | `0.3786` | `0.3451` | `+0.0386` | `+0.1159` |
| `MET500` | `Lung Adenocarcinoma` (`Non-Small Cell Lung Cancer`, `n=12`) | **`0.3737`** | `0.3760` | `0.5780` | `0.5176` | `0.7219` | `+0.0023` | `+0.3482` |
| `MET500` | `Breast Invasive Lobular Carcinoma` (`Breast Cancer`, `n=11`) | **`0.2074`** | `0.3573` | `0.2498` | `0.3144` | `0.2957` | `+0.1499` | `+0.0883` |
| `MET500` | `Intrahepatic Cholangiocarcinoma` (`Hepatobiliary Cancer`, `n=11`) | **`0.6697`** | `0.5213` | `0.6421` | `0.6015` | `0.5166` | `-0.1484` | `-0.1530` |
| `MET500` | `Esophageal Adenocarcinoma` (`Esophagogastric Cancer`, `n=10`) | **`0.4190`** | `0.3812` | `0.4073` | `0.4018` | `0.5489` | `-0.0378` | `+0.1298` |
| `MET500` | `Colon Adenocarcinoma` (`Colorectal Cancer`, `n=8`) | **`0.3300`** | `0.3365` | `0.3251` | `0.2268` | `0.1982` | `+0.0065` | `-0.1318` |
| `POG570` | `Breast Invasive Ductal Carcinoma` (`Breast Cancer`, `n=88`) | **`0.2167`** | `0.2290` | `0.2449` | `0.2176` | `0.4171` | `+0.0123` | `+0.2004` |
| `POG570` | `Colon Adenocarcinoma` (`Colorectal Cancer`, `n=68`) | **`0.1345`** | `0.1532` | `0.2525` | `0.4865` | `0.4521` | `+0.0187` | `+0.3176` |
| `POG570` | `Pancreatic Adenocarcinoma` (`Pancreatic Cancer`, `n=30`) | **`0.2048`** | `0.1783` | `0.3448` | `0.6257` | `0.5399` | `-0.0265` | `+0.3351` |
| `POG570` | `Lung Adenocarcinoma` (`Non-Small Cell Lung Cancer`, `n=20`) | **`0.4488`** | `0.4414` | `0.2832` | `0.1447` | `0.5224` | `-0.0075` | `+0.0735` |
| `POG570` | `High-Grade Serous Ovarian Cancer` (`Ovarian Cancer`, `n=8`) | **`0.2707`** | `0.2664` | `0.6414` | `0.4687` | `0.3286` | `-0.0043` | `+0.0579` |
| `POG570` | `Leiomyosarcoma` (`Soft Tissue Sarcoma`, `n=8`) | **`0.4495`** | `0.6157` | `0.0806` | `0.3174` | `0.5658` | `+0.1663` | `+0.1163` |

### 4. Live cBioPortal Provenance (`15-3`, `13-24`) & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **`msk_met_2021` (`User-Agent: Python-urllib/3.11`, `seed = 183202612`):** `clinicalDataType = SAMPLE` returned `267893` rows across `27` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = PATIENT` returned `25771` rows across `3` page(s) (`truncated = False`).
- **`metastatic_solid_tumors_mich_2017` (`User-Agent: Python-urllib/3.11`, `seed = 183202612`):** `clinicalDataType = SAMPLE` returned `2490` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = PATIENT` returned `3025` rows across `1` page(s) (`truncated = False`).
- **`pog570_bcgsc_2020` (`User-Agent: Python-urllib/3.11`, `seed = 183202612`):** `clinicalDataType = SAMPLE` returned `2770` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = PATIENT` returned `4331` rows across `1` page(s) (`truncated = False`).
- **Exact Patient-ID Disjointness Audit (`F3`):** unique patient IDs extracted across PATIENT + SAMPLE clinical tables: `msk_met_2021` = `25775`, `metastatic_solid_tumors_mich_2017` = `500`, `pog570_bcgsc_2020` = `570`; `n_overlapping_msk_patients = 0`, `n_overlapping_met500_pog570 = 0`.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Both external cohorts (MET500 and POG570) have 0 prior ext_d* mentions on origin/main @ eac2cf8, and live paginated cBioPortal clinical-data (SAMPLE & PATIENT, 15-3, 13-24) returned truncated=False | `PASS` |
| `F2` | Falsifiable (`counted`) | Part A inside-MSK-MET coarse-pooling distortion covers all 8 fine-subtype pairs and observable-shift audit covers >=20 fine subtypes with finite TV and JSD in [0, 1] | `PASS` |
| `F3` | Falsifiable (`counted`) | Part B deterministic 6-compartment BIOPSY_SITE harmonization yields >=10 qualifying out-of-institution (cohort, fine_subtype) units across BOTH MET500 and POG570 with programmatic patient-ID intersection n_overlapping_msk_patients == 0 (observed: 0, MET500∩POG570=0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Zero-external-fitting leakage sentinel: perturbing external cohort biopsy counts by +1000 yields max_msk_param_diff == 0.0 while shifting evaluated external TV > 0.1 | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between vectorized TV/JSD metrics and independent pure-Python loops across ALL (cohort, subtype, model) evaluations (max |diff| < 1e-12) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent PSV-to-JSON disk recomputation across ALL observed unit rows and ALL 400 structure-matched permutation null draws (max |delta| < 1e-8, 0 rank mismatches, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths or identity tokens in embedded script, valid 64-hex SHA-256 self-digest, and byte-for-byte render_facts_md parity | `PASS` |
| `S1` | Z3 (`counted_in_falsifiable_tally=False`) | Total Variation distance TV(p, q) = 0.5 * sum |p_i - q_i| on probability simplex satisfies 0 <= TV <= 1 | `PASS` |
| `S2` | Z3 (`counted_in_falsifiable_tally=False`) | Total Variation distance satisfies triangle inequality TV(p, r) <= TV(p, q) + TV(q, r) | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | TV_gain(c, m) = TV(c, y) - TV(m, y) satisfies exact antisymmetry TV_gain(c, m) + TV_gain(m, c) = 0 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | Jensen-Shannon divergence satisfies exact identity JSD(p, p) = 0 | `PASS` |
| `S5` | SymPy (`counted_in_falsifiable_tally=False`) | Base-2 Jensen-Shannon divergence attains exact upper bound JSD((1,0), (0,1)) = 1 bit | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) at B=200 satisfies 1/201 <= p <= 1 for all integer ranks 1 <= r <= 201 | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjusted q_i = min(1, p_i*m/rank) satisfies p_i <= q_i <= 1 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Discrete two-sided signed-rank Wilcoxon floor at N<=5 (0.125 at N=4, 0.0625 at N=5) strictly exceeds 0.05 (07-4) | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Leak-free zero-external-fitting sentinel (`F4`): `max_msk_param_diff = 0.00e+00`, `max_external_tv_shift = 0.8051`. Pure-Python brute-force TV & JSD parity (`F5`): `max |diff| = 1.11e-16`. Full PSV-to-JSON disk recomputation (`F7`): `max |delta| = 7.30e-10`, `rank_mismatches = 0`. Embedded script SHA-256: `283113db64c0cfa013a25ec48e34d0338acd62e45a1e9df60bb5bf784ccc4591`.

## Opposite findings

1. **Fine-Over-Coarse Lift (`v3_Biop_Fine` vs `v2_Coarse`) Is Modest Overall & Heterogeneous Across Subtypes (`07-1`):** Across all `N = 14` external units, `OrgaGemma_v3_Biop_Fine` shifts mean TV relative to `OrgaGemma_v2_Coarse` by `+0.0126` (`wins = 8/14`, exact Wilcoxon `p = 0.49731`, `q_4 = 0.49731`; Null 2 within-coarse-organ permutation p = 0.21891 (rank #44/201), `q_2 = 0.21891`, `null on declared upper tail (does not beat within-coarse-organ fine-subtype null)`). Fine ontology gains most on `Leiomyosarcoma` in `POG570` (`TV = 0.449` vs coarse `0.616`, `n = 8`) and `Breast Invasive Lobular Carcinoma` in `MET500` (`TV = 0.207` vs coarse `0.357`, `n = 11`), while losing most on `Intrahepatic Cholangiocarcinoma` in `MET500` (`TV = 0.670` vs coarse `0.521`, `n = 11`) and `Esophageal Adenocarcinoma` in `MET500` (`TV = 0.419` vs coarse `0.381`, `n = 10`), reflecting finite-sample variance and institutional biopsy-site selection differences.
2. **Biopsy-Site Harmonization Excludes Non-Canonical Compartments & Reflects Biopsy Accessibility Bias:** Restricting to the `6` canonical compartments (`Liver, Lymph_Node, Lung, Bone, Peritoneum_Abdom, Brain`) excludes `99` `MET500` and `74` `POG570` biopsies from skin, chest wall, pleura, and soft tissue; consequently `v3-Biop` models sequenced-biopsy accessibility rather than true anatomical incidence, which is precisely why mismatched clinical `v3-Clin` (`DMETS_DX_*`) incurs a `+0.1288` TV penalty on biopsy cohorts.
3. **External Cohort Size & Single-Cohort `POG570` `LOO` Margin:** Individual external cohorts have modest unit counts (`MET500` `N = 8`, `POG570` `N = 6`), and on `POG570` alone `OrgaGemma_v3_Biop_Fine` (`mean TV = 0.2875`) beats `LOO_NoModel` (`0.3079`) by `+0.0204` (driven by strong liver-biopsy dominance across `POG570` GI/breast tumors); pooled Null 1 (`N = 14`) provides the primary test.

## Exploratory

- **Scope & Research-Only Notice:** `D183` is a `not human-checked`, strictly exploratory computational research package evaluating `OrgaGemma v3-Core` (`v3-Biop` vs `v3-Clin` vs `v2-Coarse`) trained strictly on reused `msk_met_2021` and transferred out-of-institution to fresh unique `MET500` (`metastatic_solid_tumors_mich_2017`) and `POG570` (`pog570_bcgsc_2020`) with `0` overlapping MSK patients (`0` overlapping MET500/POG570 patients) and zero fitting on external data. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `23.83s`.

## Corrections after review

Round REV-2026-12-07-10 recomputed from the PSV: 14 evaluation units, mean TV 0.3017 (model) vs 0.3706 (no-model leave-one-out), gain +0.0688, median +0.0802, wins 9/14; Null 1 mean -0.1888 (SD 0.0266), Null 2 mean -0.0084 (SD 0.0270). Cohort sizes checked at cBioPortal (msk_met_2021 25775, MET500 500, POG570 570). Reading: the gain over the no-model comparator is real against the label-permutation null, but my own exact Wilcoxon on the 14 gains is p = 0.135 (not reported by the writer), and the fine-over-coarse ontology gain (+0.0126) is a null against its within-coarse-organ null (p = 0.219). Null 1 is a weak control: it breaks the link between label and site, so any model beats it.
