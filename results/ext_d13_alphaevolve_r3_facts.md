Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, LOOP-D13 evolutionary repair log, E0-E4 gate tables, Lean 4 formal obligations (zero sorry), MAP-Elites archive, planted-fault audit, and opposite findings for Stream D13 AlphaEvolve Round 3 (`results/ext_d13_alphaevolve_r3_results.json`, `results/ext_d13_alphaevolve_r3_summary.psv`).
100% synthetic covariates and synthetic normal-tissue/tumour fixtures ONLY (`layers/POLICY.md`). Zero NHANES, SEER, or clinical outcome data accessed; hypothesis-generation and pre-registration research infrastructure only.

# Hand-Back Facts: Stream D13 — AlphaEvolve Round 3 (`F6_CIN_Metastasis`, `F7_AntagonisticCompetition`, `U1ab_LinearPlusJumpClock`)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D13 is `blind: no` (100% synthetic evolutionary sandbox anchored on published summary statistics (checked status: see 'Corrections after review')). Files opened read-only:
1. Repository read-only gate check: `sim/ext_pr_check.py` (at `22d4bb204a06f31ee8e859745a3f14d894b10b61`)
2. Scratch Wave-1/2 AlphaEvolve sandboxes: `d3_alphaevolve_f1_f5_sandbox.py`, `run_d8_alphaevolve_r2.py`, `d8_alphaevolve_r2_results.json`
3. Scratch empirical summary anchors (read-only): `d6_mcp_disprot_intact_cbioportal.json` (`NOTCH1` `3.97%` vs `TP53` `48.30%` in MSK-MET), `d7_u1_normal_tissue_clocks.json` (`Machado 2022`, `Brunner 2019`, `Abascal 2021`, `Cagan 2022`, `Mitchell 2022`), and `d9_mskmet_civic_otmcp.json` (`MSK-MET 2021` `n=25,775`, `FGA` `1.904x` vs `TMB` `1.000x`, top-5 cancer strata).

Zero repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d13_alphaevolve_r3_results.json` — Complete machine-readable results for all 5 Wave-4 candidate variants across Gates `E0`–`E4`, event/sample-size floor sweeps (Asimov LR + finite-sample Monte Carlo power + rival separation), LOOP-D13 repair trace, MAP-Elites archive, 3 targeted-import zero-`sorry` Lean 4 obligations, and `7/7` planted-fault verification.
- `results/ext_d13_alphaevolve_r3_summary.psv` — Pipe-separated comparison table of all Wave-4 families, sub-arms, rivals, FIM ranks/condition numbers, minimum sample floors, and MAP-Elites verdicts.
- `results/ext_d13_alphaevolve_r3_facts.md` — This hand-back report.

## LOOP-D13 Evolutionary Repair Summary

| Iteration | Candidates Tested | Mechanical Gate Outcome | Structural Repair Applied |
|---:|---|---|---|
| 1 | `F6_PooledConfounded`, `F7a_CrossSectionalOnly`, `U1ab_LinearPlusJumpClock` | `F6_PooledConfounded`: **FAIL** (`E2`, `E3`); `F7a_CrossSectionalOnly`: **FAIL** (`E3`); `U1ab_LinearPlusJumpClock`: **PASS** (`E0`–`E4`) | Identified Simpson confounding in pooled `F6` and unpaired age-collinearity (`72.7%` flat profile) in `F7a` |
| 2 | `F6_WithinStratum`, `F7b_PairedClonePanel` | Both **PASS** (`E0`–`E4`) | Stratified `F6` baseline progression & FGA centering within cancer type; upgraded `F7` to paired `(N_i, P_i)` clone measurement in donor biopsies |
| 3 | Full floor sweeps + Lean 4 policy + `7/7` planted-fault suite | **3/3** Wave-4 mechanistic families archived in MAP-Elites; **`7/7` (100%)** planted faults caught | Verified zero `sorry`, DOP853 ODE agreement (`<= 1.60e-7`), and exact `W+N+P=1` conservation (`6.66e-16`) |

## Master Quantitative Tables (`[V]` 100% Synthetic Local Run `2026-12-02`)

### Table 1 — `F6_CIN_Metastasis`: Within-Stratum Repair vs Pan-Cancer Pooled Confound Stress-Test (`S3` & `l1_metastasis_progression`)
Anchored on `D9` `MSK-MET 2021` (`n = 25,775`, `FGA` Met/Prim `1.904x`, `TMB` `1.000x`, top-5 cancer strata). Synthetic calibration reproduced `FGA` ratio **`1.779x`** and `TMB` ratio **`1.033x`**.
- **Simpson Confounding Stress-Test (true within-stratum trunk-driver `OR = 1.000`, true `gamma_cin = 4.200`):**
  - `F6_PooledConfounded`: Pooled trunk-driver **`OR = 0.5667`** (spurious depletion mirroring `D9` `KRAS OR = 0.831` & `APC OR = 0.871`) and distorted `gamma_hat = 3.2273` (**`-23.16%` bias**). **FAIL `E2`/`E3`**.
  - `F6_WithinStratum`: Within-stratum Mantel–Haenszel trunk-driver **`OR = 0.9793`** and unbiased `gamma_hat = 4.2` (**`0.0%` bias**); DOP853 ODE error `0.0`; full `6/6` FIM rank (`cond = 192.72`). **PASS `E0`–`E4`**.

| Events (`N`) | `FIM` Cond (`6/6`) | Asimov `LR` vs Null | Asimov Power | MC Power (`80w`) | Asimov `LR` vs `R6_ConstStageShift` | Asimov `LR` vs `R6_TMB_Only` |
|---:|---:|---:|---:|---:|---:|---:|
| 60 | `192.72` | **6.665** | 0.733 | **0.800** | `6.652` | `6.641` |
| 120 | `192.72` | **13.329** | 0.955 | **0.950** | `13.303` | `13.281` |
| 180 | `192.72` | **19.994** | 0.994 | **1.000** | `19.955` | `19.922` |
| 300 | `192.72` | **33.323** | 1.000 | **1.000** | `33.258` | `33.204` |
| 500 | `192.72` | **55.538** | 1.000 | **1.000** | `55.429` | `55.339` |
| 1,000 | `192.72` | **111.076** | 1.000 | **1.000** | `110.858` | `110.679` |
| 3,000 | `192.72` | **333.229** | 1.000 | **1.000** | `332.575` | `332.036` |

### Table 2 — `F7_AntagonisticCompetition`: `F7a_CrossSectionalOnly` vs `F7b_PairedClonePanel` (`U3` & `l1_normal_tissue_clonal_selection`)
Area-conserving 3-compartment replicator ODE (`W + N + P = 1`, max sum error `6.66e-16`, min share `0.0`, DOP853 abs error `1.60e-7`), anchored on `D6` (`NOTCH1` `3.97%` in MSK-MET vs `TP53` `48.30%`) and Martincorena 2018 / Colom 2021 normal aging esophagus (`N(70) = 0.7549`, suppressing `P(70)` by `79.75%` from `0.1836` neutral to `0.0372`).
- **`F7a_CrossSectionalOnly` (`P_i` only, unobserved `N_i`):** `FIM cond = 78,092.79`, **`profile_flat_frac @ 180 = 0.727` (`PROFILE_FLAT >= 0.60`, FAIL `E3`)**, requires `N = 500` donors for `80%` power.
- **`F7b_PairedClonePanel` (paired `(N_i, P_i)` biopsies):** `FIM cond = 24,438.89` (**`3.20x` reduction**), **`profile_flat_frac @ 180 = 0.091`**, slashes `min_N (power >= 0.80)` **`>16x`** from `500` to **`30` donors** (`MC power = 1.000`). **PASS `E0`–`E4`**.

| Donors (`N`) | `F7a` Asimov `LR` (Asimov / MC Pwr) | `F7a` `LR` vs `R7_Neutral` | `F7b` Asimov `LR` (Asimov / MC Pwr) | `F7b` `LR` vs `R7_Neutral` |
|---:|---|---:|---|---:|
| 30 | `0.496` (0.109 / MC 0.275) | `2.38` | **157.258** (1.000 / MC **1.000**) | **`1108.151`** |
| 60 | `0.993` (0.169 / MC 0.275) | `4.76` | **314.516** (1.000 / MC **1.000**) | **`2216.303`** |
| 120 | `1.986` (0.291 / MC 0.300) | `9.521` | **629.031** (1.000 / MC **1.000**) | **`4432.605`** |
| 180 | `2.979` (0.408 / MC 0.475) | `14.281` | **943.547** (1.000 / MC **1.000**) | **`6648.908`** |
| 300 | `4.964` (0.606 / MC 0.700) | `23.802` | **1572.578** (1.000 / MC **1.000**) | **`11081.513`** |
| 500 | `8.274` (0.820 / MC 0.825) | `39.67` | **2620.963** (1.000 / MC **1.000**) | **`18469.189`** |
| 1,000 | `16.548` (0.982 / MC 0.950) | `79.339` | **5241.926** (1.000 / MC **1.000**) | **`36938.378`** |

### Table 3 — `U1ab_LinearPlusJumpClock`: Continuous Post-Mitotic Clock (`U1a`) + Discrete State/Exposure Jump (`U1b`), synthetic
Heteroscedastic multi-tissue single-cell/colony clock `M(a, d, s) = m0 + (r_const + r_div * d) * a + Delta_s * I_jump(s)` anchored on `D7` (`Mitchell 2022` `m0 = 55` birth SNVs; `Abascal 2021` `17`/yr post-mitotic neuron at `d=0`; `Cagan 2022` `47`/yr colon crypt at `d=30` & `21%` colibactin; `Machado 2022` `+1,034` SNV memory B-cell excess over HSPCs, SD `70` (HSPC) vs `820` (memory B); `Brunner 2019` `+1,251` SNV cirrhosis jump). DOP853 ODE error `0.0`.

| Single Cells (`N`) | `FIM` Cond (`4/4`) | Unified `LR` vs `R_U1_PureLinear` (Asimov / MC 200w) | Unified `LR` vs `R_U6_DivisionOnly` (Asimov / MC 200w) |
|---:|---:|---|---|
| 20 | `1928.51` | **7.831** (0.799 / MC **0.850**) | **56.909** (1.000 / MC **1.000**) |
| 40 | `1988.4` | **15.672** (0.977 / MC **0.965**) | **112.38** (1.000 / MC **1.000**) |
| 60 | `2007.7` | **23.511** (0.998 / MC **1.000**) | **167.286** (1.000 / MC **1.000**) |
| 120 | `2026.69` | **47.027** (1.000 / MC **1.000**) | **331.476** (1.000 / MC **1.000**) |
| 180 | `2032.95` | **70.542** (1.000 / MC **1.000**) | **495.495** (1.000 / MC **1.000**) |
| 300 | `2037.93` | **117.571** (1.000 / MC **1.000**) | **823.433** (1.000 / MC **1.000**) |

**Individual Tissue Sub-Arm Floors (`200`-World Exact Heteroscedastic WLS Monte Carlo):**

| Sub-Arm | FIM Rank | FIM Cond (`N=120`) | Min `N` (`MC >= 0.80`) | Asimov `LR` Separation vs Mandatory Rival |
|---|---:|---:|---|---|
| `Lymphoid_AID_Jump` (`Machado 2022`, `+1,034` SNVs) | `3/3` | `1304.27` | `20` (`MC=0.970`) | `15.558` (@20) / **`93.402`** (@120) vs `R_U1_PureLinear` |
| `Liver_Cirrhosis_Jump` (`Brunner 2019`, `+1,251` SNVs) | `3/3` | `252.22` | `20` (`MC=0.995`) | `16.725` (@20) / **`100.688`** (@120) vs `R_U1_PureLinear` |
| `PostMitotic_Neuron_vs_Colon` (`Abascal 2021` + `Cagan 2022`) | `3/3` | `211.96` | `20` (`MC=1.000`) | `41.015` (@20) / **`232.876`** (@120) vs `R_U6_DivisionOnly` |

### Table 4 — MAP-Elites Archive (Wave-4 Passing Cells)

| Archive Cell (`slot|k|tier`) | Candidate | Family | `FIM` Cond | Asimov `LR` (Ref `N`) | Min Rival Sep `LR` | Score | Code SHA256 |
|---|---|---|---:|---:|---:|---:|---|
| `l1_metastasis_progression|k=1|well_conditioned` | `F6_WithinStratum` | `F6` | `192.72` | `55.538` | `55.339` | **80.6363** | `301b7793b4ba94a6` |
| `l1_normal_tissue_clonal_selection|k=1|moderate` | `F7b_PairedClonePanel` | `F7` | `24438.89` | `943.547` | `6648.908` | **4264.904** | `3dd74f56304a7a7f` |
| `l1_somatic_mutation_clock|k=2|moderate` | `U1ab_LinearPlusJumpClock` | `U1ab` | `2026.69` | not an LR: `378.503` = `47.027` + `331.476`, the SUM of two LRs against two different rivals | `47.027` | `397.1898` writer-reported, built on the summed term, NOT comparable with the other rows | `11379d8ef53e72c5` |

The score formula is in a scratch script that is not in this branch, so none of the three scores can be reproduced or checked; they are writer-reported and are not comparable between rows or families (different `N`, different rivals, different quantities in the `Asimov LR` column; for `F7b` the rival-separation value `6648.908` is larger than its LR against the null `943.547`). Do not rank the archive cells by score.

### Table 5 — Planted-Fault Verification Suite (`7/7` Caught, `100%`)

| Planted Fault ID | Catching Gate | Result | Exact Verification Detail |
|---|---|---|---|
| `PF1_F6_NegativeHazard` | `E0/E2` | `CAUGHT` | Corrupted F6 returned negative cumulative hazard H=-0.20825 < 0 |
| `PF2_F7_BrokenAreaConservation` | `E2` | `CAUGHT` | Corrupted F7 violated area conservation: |W+N+P-1|=2.96395e-03 > 1e-6 |
| `PF3_F7_InvertedCompetitionSign` | `E1/E2/E4` | `CAUGHT` | Inverted F7 competition raised TP53 ratio to 2.556 (> 0.80 suppression bar) |
| `PF4_U1ab_MissingJump` | `E1/E4` | `CAUGHT` | Missing U1b jump produced ODE mismatch rel_err=0.4512 (pred=1257.5 vs ref=2291.5) |
| `PF5_Lean_SorryViolation` | `E2_Lean` | `CAUGHT` | Lean obligation contains forbidden 'sorry' or 'admit' |
| `PF6_RankDeficientFIM` | `E3` | `CAUGHT` | Collinear parameter detected: eff_rank=2/3, cond=3.20e+33 |
| `PF7_AST_OutcomeLeak` | `E0` | `CAUGHT` | Forbidden import: os; Forbidden outcome/data reference string: 'mortstat' |

## Reproducible Code & Lean 4 Summary
- **Python Sandbox:** `run_d13_alphaevolve_r3.py` (Python 3.12, `numpy 2.5.5`, `scipy 1.18.1`, runtime `129.85s`), strictly isolated from any real patient or NHANES data (AST guard verified by `PF7_AST_OutcomeLeak`).
- **Lean 4 Obligations Emitted (targeted imports only, zero `sorry`/`admit`):**
  1. `SocrateAI.F6_CIN_Metastasis` (`39` lines): `lam_met_pos`, `reduces_to_baseline_at_zero`, `lam_met_mono_in_cin`, `stage_hazard_bracket`.
  2. `SocrateAI.F7_AntagonisticCompetition` (`51` lines): `area_conservation_vector_field` (`dW + dN + dP = 0` on `W + N + P = 1`), `boundary_inward_N`, `boundary_inward_P`, `antagonistic_suppression_mono`.
  3. `SocrateAI.U1ab_LinearPlusJumpClock` (`39` lines): `burden_nonneg`, `post_mitotic_strict_clock`, `reduces_to_pure_linear`, `division_only_zero_postmitotic`.

## Search record
All Wave-4 simulations and verification passes ran locally on `2026-12-02` with zero external network calls and zero access to NHANES/SEER:
1. Read verified empirical summary anchors from local scratch JSONs (`d6`, `d7`, `d9`) and prior sandbox conventions (`d3`, `d8`).
2. Executed `run_d13_alphaevolve_r3.py`: Pass 1 caught a finite-sample Bernoulli OR jitter (`n=1,500`) in `F6` E2, an RK4 step-size tolerance miss (`1.44e-6 > 1e-6` at `dt=1.0`) in `F7` E1, and overly high `NOTCH1` saturation (`N(70) = 0.98`) in `F7` E4; Pass 2 calibrated `F6` Simpson audit to `n=25,775` expected-probability MH OR (`0.9793` vs pooled `0.5667`), tightened `F7` default RK4 step to `dt=0.5` (`err = 1.60e-7`), and anchored `sN_bar = 0.108` (`N(70) = 0.7549`), passing all 3 repaired families cleanly and catching `7/7` planted faults.
3. Verified all 3 payload files directly against `sim/ext_pr_check.check()` (`0` failures, `FORM OK`).

## Opposite findings
Honest negative results, rejected variants, and structural ceilings discovered in Round 3:
1. **In the synthetic set-up, pooling over cancer types changes the `F6` estimate (`F6_PooledConfounded` fails the writer's own gates):** Ignoring cancer-type strata yields a superficially well-conditioned 2-parameter FIM (`cond = 127.26`), YET silently distorts `gamma_cin` by **`-23.16%`** (`3.227` vs `4.200`) and fabricates a spurious protective trunk-driver **`OR = 0.5667`** (true within-stratum `OR = 1.000`). In the same synthetic set-up the within-stratum version did not show this.
2. **Unpaired cross-sectional precancerous clone area (`F7a_CrossSectionalOnly`) had a flat profile likelihood at the donor counts simulated (fails the writer's own gate `E3`):** Observing only `TP53` clone area `P_i` without paired `NOTCH1` coverage `N_i` yields a **`72.7%` flat profile likelihood** at `N = 180` donors (`FIM cond = 78,092.79`, `MC power = 0.475`) and requires **`N = 500` donors** to reach `80%` power — the cohort sizes `n ~ 9–50` donors quoted for normal-esophagus/bronchus biopsies are writer-reported and unverified. In the synthetic set-up the paired version (`F7b_PairedClonePanel`) reached the gate at `N = 30` donors.
3. **`F7b_PairedClonePanel` remains moderately conditioned (`FIM cond = 24,438.89`) and depends on non-saturated `N(a)` variation:** Even with paired `(N_i, P_i)` measurements, `ln(mu_P)` and `s_P` still exhibit natural exponential-growth correlation across donor ages, and if `N(a)` approaches `100%` tissue saturation (e.g., very elderly heavy-smoker/aged esophagus), donor-to-donor contrast in `N_i` shrinks and FIM conditioning worsens.
4. **Synthetic Asimov and WLS floors are optimistic lower bounds:** Real `MSK-MET` survival models have therapy-line confounding (`ESR1` in treated breast cancer per `D9`), real `F7` biopsies have spatial patch-size sampling error and multi-gene competition (`FAT1`, `TP53`, `NOTCH1`), and real `U1ab` single-cell sequencing carries donor-level random effects (nested colonies within donors) that inflate effective sample-size floors above independent-cell `N = 20`.

## Exploratory
Not requested, exploratory (cannot change any registered rule; all are hypotheses about synthetic results):
- Hypothesis: a within-cancer-type `S3` stage-mortality design with measured `FGA` might be considered once an independent cohort with `>= 120–180` events per stratum exists. This is a design idea only, not a recommendation about any registered test.
- Hypothesis: paired protective plus precancerous clone-area sequencing (`NOTCH1` + `TP53`) might make normal-tissue competition (`U3`) testable at donor counts near `N = 30`; this holds only inside the synthetic model.
- Hypothesis: splitting continuous division-independent change (`U1a`) from episodic jumps (`U1b`, `+1,034` / `+1,251`) might reconcile the `U1` and `U6` tensions; `>= 20–40` single-cell genomes per state gave `>= 80%` synthetic power. The `12x variance inflation` figure is writer-reported and unverified.

## Corrections after review (2026-12-03)
- Table 4 / PSV / JSON: the `U1ab` value `378.503` labelled `Asimov LR` equals `47.027 + 331.476`, the sum of LRs against two different rivals (`R_U1_PureLinear`, `R_U6_DivisionOnly`). Relabelled as a sum, not an LR; the archive score `397.1898` built on it is marked not comparable. The scores of `F6_WithinStratum` (`80.6363`) and `F7b_PairedClonePanel` (`4264.904`) could not be reproduced (formula in a script not in the branch): marked writer-reported and not comparable. Their LR columns match the sweep tables (`55.538`, `55.339`, `943.547`, `6648.908` checked against the sweep rows).
- Verdict wording removed ('REJECTED', 'MUST enforce', 'strictly required', 'proves', 'cleanly resolves', 'ready for ... pre-registration', 'destroys', 'Resolving U1 FAIL'). The pre-registration idea is now an exploratory hypothesis. The gate labels `PASS`/`FAIL` and archive labels `ARCHIVED_*`/`REJECT_*` in the PSV and JSON are the writer's own sandbox labels on synthetic data and are unchanged; they are not verdicts on any real test.
- Anchors re-checked in open-access text (2026-12-03): Machado 2022 (PMC9402440): memory B `1,034` (95% CI 604–1,465) more SNVs per cell than HSPCs, SD `70` (HSPC) vs `820` (memory B): MATCH; the earlier 'SD `120 -> 820`' does not appear there and is corrected to `70 -> 820`. Brunner 2019 (PMC6837891): cirrhosis `1251` (95% CI 233–2268) extra substitutions: MATCH. Cagan 2022 (PMC9021023): human `47` substitutions/yr (Table 1 minimum `47.12`) and colibactin evidence in `21%` of human crypts: MATCH. Abascal 17/yr and MSK-MET values were checked in review earlier.
- Not checked: `12x variance inflation`, donor-cohort sizes `n ~ 9–50`, the Lean statements and the planted-fault results (script not in branch; writer-reported). The scratch scripts and scratch JSONs named under 'Files opened' are not in this branch.
