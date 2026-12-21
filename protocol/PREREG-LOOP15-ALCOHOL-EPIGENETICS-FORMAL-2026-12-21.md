# Pre-Registration — Loop 15: Formal & Epigenetic Proof of Alcohol Impact on Cancer (Dose, Cessation, Smoking Synergy & DNA Methylation Across 3 Human 450K Cohorts, `n = 409`)

*Pre-registered 2026-12-21 by a language model (Antigravity / Gemini) **strictly BEFORE downloading or inspecting any DNA methylation beta-value matrix**. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

## 1. Scientific Motivation & Prior Memory Check

- **AureliaDB / OncoGraph prior results**:
  - `C-029` (E9-b, NHANES `n = 37,763`): self-reported alcohol all-cancer mortality `HR = 0.96` vs smoking `HR = 2.88` (highlighting self-report error and confounding by smoking).
  - `C-056` (E35, NHANES `n = 31,275`): log gamma-GT `G1 REFUTED`.
  - **Loop 14 (`R_LOOP14_ALCOHOL_HNSCC_20261221`, `GSE65858 + GSE117973`, `n = 347` HNSCC)**: confirmed `ALDH2 ↔ CYT_8` 2/2 (`r_part = +0.3080 / +0.3084`) and ordinal alcohol downregulation of `ETOH_DETOX_6` (`r_part = -0.1623`), **yet failed `H9`**: bulk tumor mRNA (`-(z(ALDH2)+z(CYT_8))`) did **not** transfer across hospitals to predict alcohol exposure (`AUROC = 0.3354 / 0.3772`).
- **Loop 15 Dual Objective (Formal + Empirical)**:
  1. **Formal Proof Track (`lean/AlcoholCancerModel.lean`)**: Formalize 11 scalar definitions and 19 theorems covering ADH1B/ALDH2 acetaldehyde kinetics, zero-threshold cumulative dose–duration relative risk (`RR = exp(beta * d * T)`), multiplicative alcohol × tobacco synergy (`RERI = (RR_A - 1)(RR_S - 1)`), post-cessation exponential decay & exact half-life (`t_1/2 = ln(2)/kappa`), and omitted-variable confounding bias (verified numerically in Python and statically audited for Lean 4 / Mathlib4 v4.34.1; uncompiled on CPU VM — honestly disclosed).
  2. **Empirical Proof Track**: Replay the published **blood DNA methylation alcohol biomarkers** of **Beach *et al.*, *Genes* Jan 2026 (`PMID:41595490`)**, **Yuan *et al.*, *Int J Cancer* Dec 2025 (`PMID:40827617`)**, and **Liu *et al.*, *Mol Psychiatry* 2018 (`PMID:27843151`)**, together with **post-cessation epigenetic reversibility** (Philibert *et al.*, `PMID:25147915`; Gapstur/IARC *NEJM* 2023 `PMID:38157507`) and **alcohol × tobacco dose-response on real human oral/pharyngeal cancer (OPSCC)** (Bagnardi *et al.*, *Br J Cancer* 2015 `PMID:25422909`; Langevin *et al.*, `PMID:26635906`), across **3 independent human Illumina 450K (`GPL13534`) cohorts (`n = 409` total samples)**:
     - **`GSE110043`** (`GPL13534`, whole blood, `n = 94`: `47` heavy drinkers vs `47` non-drinkers, sex-stratified).
     - **`GSE57853`** (`GPL13534`, lymphocyte DNA, `n = 92`: `33` heavy drinkers at rehab entry `T1`, **`26` paired patients at `T2` post-detoxification/abstinence**, `33` abstinent controls).
     - **`GSE70977`** (`GPL13534`, oral rinse DNA, `n = 223`: `152` incident OPSCC oral/pharyngeal cancer cases vs `71` cancer-free controls; `alcohol_consumption: 0/1/2` (`n = 214` non-missing), continuous `packyrs`, `age`, `Sex`).

## 2. Frozen Published CpG Panels (Locked Prior to Download — Zero Data Snooping)

All CpG IDs and signs are taken verbatim from PMC full texts (`PMC12840812`, `PMC12541559`, `PMC5575985`):
- **`ATS_4` (Beach *et al.*, *Genes* Jan 2026 `PMID:41595490` — Chronic Heavy Alcohol T-Score, all 4 hypomethylated in heavy drinkers)**:
  `cg02583484` (*HNRNPA1*), `cg04987734` (*CDC42BPB*), `cg09935388` (*GFI1*), `cg04583842` (*BANP*).
  - Zero-refit directional score: `ATS_4_SCORE = -mean(z(cpg))` (higher = greater chronic alcohol hypomethylation).
- **`LIU_ALC_8` (Yuan 2025 `PMID:40827617` universal anchor `cg06690548` + Liu 2018 `PMID:27843151` top replicated blood hypomethylated CpGs, all published `beta < 0`)**:
  `cg06690548` (*SLC7A11*), `cg02583484` (*HNRNPA1*), `cg13729116` (*LETM1*), `cg05593667` (chr6), `cg03523740` (*TXLNA*), `cg11194994` (*PEA15*), `cg11376147` (*SLC43A1*), `cg16246545` (*PHGDH*).
  - Zero-refit directional score: `LIU_ALC_8_SCORE = -mean(z(cpg))`.
- **`ALC_UNION_11`**: Union of `LIU_ALC_8` and `ATS_4` (`11` unique CpGs, since `cg02583484` is shared).
- **`ACUTE_ALC_1` (Beach 2026 `PMID:41595490`)**: `cg07375256` (short-term heavy alcohol locus).
- **`SMK_CTRL_1` (Beach 2026 / Philibert `PMID:26441693` positive control)**: `cg05575921` (*AHRR*, hypomethylated in smokers).

## 3. Pre-Registered Hypotheses (`M1`–`M10`) & Decision Rules

All OLS partial correlations use **exact Freedman–Lane permutation (`B_PERM = 2000`, seed `20261221`)** (re-projecting permuted residuals onto $M_Z = I - Q Q^T$ on every draw); all panel tests compare against **`B_PANEL = 2000` random CpG panels** of identical size sampled without replacement from non-target common probes on `GPL13534` (using a deterministic reservoir/stride sample of `>= 20,000` valid common probes if full 450K matrix is streamed cleanly, or full common valid CpG pool).

| ID | Cohort(s) | Pre-Registered Claim | Exact Confirmation Rule |
|---|---|---|---|
| **M1** | `GSE110043` (`n=94` WB) | Whole-blood epigenetic alcohol signal (`LIU_ALC_8_SCORE` & `ATS_4_SCORE`, sex-adjusted) | `LIU_ALC_8_SCORE` higher in drinkers (`partial r > 0`, `AUROC >= 0.70`, `p_perm_1s < 0.025`, `p_panel_1s < 0.025`) AND `ATS_4_SCORE` positive (`partial r > 0`, `p_perm_1s < 0.025`). |
| **M2** | `GSE57853` (`n=66` LC `T1` vs `Ctrl`) | Independent lymphocyte replication of `LIU_ALC_8_SCORE` & `ATS_4_SCORE` (sex-adjusted) | `LIU_ALC_8_SCORE` `partial r > 0`, `AUROC >= 0.70`, `p_perm_1s < 0.025`, `p_panel_1s < 0.025` AND `ATS_4_SCORE` `partial r > 0`, `p_perm_1s < 0.025`. |
| **M3** | `GSE110043 <-> GSE57853` | **Zero-refit cross-cohort epigenetic transfer** (solving Loop 14 `H9`!): frozen L2 logistic model on `ALC_UNION_11` (`GSE110043 -> GSE57853` AND `GSE57853 -> GSE110043`) + zero-refit `LIU_ALC_8_SCORE` | Frozen L2 achieves `AUROC >= 0.75` (95% bootstrap CI lower bound > `0.50`) AND `p_panel_1s < 0.025` vs `2,000` random 11-CpG panels in **BOTH** transfer directions. |
| **M4** | `GSE57853` (`n=26` paired `T2-T1`) | **Paired epigenetic reversibility after stopping alcohol (`T1 -> T2`)**: alcohol hypomethylation scores decline toward controls after short-term abstinence | Mean paired `delta = Score(T2) - Score(T1) < 0` on `LIU_ALC_8_SCORE` OR `ATS_4_SCORE` (Bonferroni `alpha = 0.025`: exact paired sign-flip `p_perm_1s < 0.025` AND `p_panel_1s < 0.025`). |
| **M5** | `GSE110043` & `GSE57853` | **Beach 2026 chronic (`ATS_4`) vs acute (`cg07375256`) contrast**: chronic `ATS_4` achieves higher AUROC than single acute locus `cg07375256` for heavy drinking status | Paired bootstrap `delta_AUROC = AUROC(ATS_4) - AUROC(cg07375256) > 0` with 95% CI lower bound `> 0` in at least one cohort and positive point estimate in both (`cg07375256` `T2-T1` reversal also reported descriptively). |
| **M6** | `GSE70977` (`n=214` OPSCC vs Ctrl) | **Epidemiological dose-response & alcohol × smoking synergy on human oral/pharyngeal cancer** (multivariable logistic regression adjusted for `packyrs`, `age`, `Sex`) | Adjusted ordinal `alcohol_consumption (0/1/2)` `OR > 1.0`, `p_perm_1s < 0.025` (exact label/residual permutation or Wald + bootstrap 95% CI > `1.0`), AND positive super-additive synergy (`RERI > 0` between high alcohol `=2` and heavy smoking `packyrs >= 20`, matching Lean 4 Section 3). |
| **M7** | `GSE70977` (`n=214` oral rinse) | **Cross-tissue blood-to-oral-rinse transfer**: do blood alcohol CpG panels (`LIU_ALC_8_SCORE` / `ATS_4_SCORE`) track ordinal `alcohol_consumption` in oral-rinse DNA after adjusting for `packyrs`, `age`, `Sex`, `case/control`? | Either `LIU_ALC_8_SCORE` or `ATS_4_SCORE` has `partial r > 0` with Bonferroni `p_perm_1s < 0.025` AND `p_panel_1s < 0.025` in oral-rinse DNA (honest cross-tissue boundary test). |
| **M8** | `GSE70977` (`n=214` oral rinse) | **Oral-rinse epigenetic alcohol score → OPSCC cancer odds beyond self-report** (adjusted for `age`, `Sex`, `packyrs`, `alcohol_consumption`) | Either `LIU_ALC_8_SCORE` or `ATS_4_SCORE` distinguishes OPSCC cases vs controls beyond covariates (`p_perm < 0.025` AND `p_panel < 0.025`). |
| **M9** | `GSE70977` (`n=214` oral rinse) | **Epigenetic specificity (smoking vs alcohol)**: canonical smoking CpG `cg05575921` (*AHRR*) is strongly hypomethylated by `packyrs` (adj. alcohol, age, sex, case) while showing weak/attenuated association with alcohol once `packyrs` is controlled | `partial r(cg05575921, packyrs | alcohol, age, sex, case) <= -0.25` (`p_perm_1s < 0.005`) AND `|partial r(cg05575921, alcohol | packyrs, age, sex, case)| < |partial r(cg05575921, packyrs | ...)|`. |
| **M10** | All 3 cohorts (`n=409`) + Lean oracle | **Preflight, positive controls & formal Lean 4 numerical oracle**: exact SHA-256 & sample counts (`94`, `92`, `223`), 100% presence of all 13 target CpGs across all 3 matrices, positive `alcohol–packyrs` confounding in `GSE70977` (`r > 0`, `p_perm < 0.01`), and `19/19` numerical property tests matching `lean/AlcoholCancerModel.lean` | ALL 4 conditions pass simultaneously. |

## 4. Reporting & Integrity Commitment

- All 10 verdicts (`CONFIRMED` / `NOT_CONFIRMED`) will be reported verbatim in `results/loop15_alcohol_epigenetics_formal_20261221_{result.json,facts.md}` with `--verify-facts` byte-for-byte parity, and both positive AND null findings will be ingested into **AureliaDB** and **OncoGraph**.
- Published literature dose-response curves (Bagnardi 2015 `PMID:25422909`, Gapstur/IARC *NEJM* 2023 `PMID:38157507`, Rumgay *Lancet Oncol* 2021 `PMID:34270924` & *Lancet Reg Health Eur* 2026 `PMID:42375818`) will be clearly separated by epistemic tier (`[L]` literature vs `[C]` empirical replay vs uncompiled Lean 4 `[C]` formal invariants).
