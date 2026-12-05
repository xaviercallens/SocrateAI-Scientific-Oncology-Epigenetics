# Organon Biosymbolicum — Persistent Memory & Strategic Roadmap

*Updated: 2026-12-05 (`origin/main` @ `ee93980`, `125` merged `ext/D` packages, `17` review rounds `REV-01`–`REV-17`)*

---

## 1. Current Verified State (`origin/main` @ `ee93980`)

| Dimension | Current Milestone | Exact Reference |
|---|---|---|
| **Merged Research Loops** | **`125` packages (`ext/D01`–`ext/D125`, PRs `#1`–`#166`)** | `origin/main` @ `ee93980` |
| **Review Loop Maturity** | **`17` rounds (`REV-2026-12-04-01` → `REV-2026-12-05-05`)**; Wave 34 (`D122`–`D125`) merged `4/4` in one atomic pass with all recomputed figures exact | `origin/feedback/REV-2026-12-05-05` (`17-1`, `17-2`) |
| **Lean 4 Formal Backbone** | **`42` composable modules · `650` public theorems & lemmas · `184` public definitions**; **Module #42 (`D125`) independently compiled `20/20` clean on pinned `v4.34.1` Mathlib!** | `scratch/lean4_env/SocrateAI/` + `D125` |
| **Organon-Bench Open-Source Hub** | **v2.0.0 (`30` SHA-256-verified data artifacts across `5` tracks)** including NEW **`track_05_real_spatial`** (`Zenodo 4751624`, 8 human HER2+ donors, `3,157` real spots) | `scratch/organon_neurosymbolic_datasets/CATALOG.json` |
| **Reusable Methodology Skills** | **3 global Antigravity Skills** (`closed-loop-peer-review`, `neurosymbolic-ml-rigor`, `lean4-formal-hygiene`) + `loop_preflight.py` (241 extracted instructions across 13 rounds) | `~/.gemini/config/skills/` & `origin/contrib/closed-loop-review-skills` |

---

## 2. Key Scientific & Methodological Insights Earned Through Wave 34 (`D122`–`D125`)

1. **Real Spatial Transcriptomics (`D122`, `Zenodo 4751624`, 8 human donors A–H):**
   - Spatial graph Laplacian smoothing (`S2`, pooled `Macro-F1 = 0.5014`, `+0.0334` vs spot-only `S1`) and Multi-Scale Expr+Laplacian+GUDHI TDA (`S4`, highest mean donor `0.3939`, beating `S1` in `6/8` donors, complement `2/8`, worst donor `F` `-0.0747`) deliver real cross-donor spatial gain on human breast cancer tissue.
   - Warm-start `POT FGW` (`G0 = pi_ref`) completely eliminated Frank–Wolfe upper-envelope violations (`5/10 → 0/10`, `max = 1.39e-17`); exact `8! = 40,320` donor permutation honestly showed `ρ(FGW_dist, F1)` is null (`p = 0.882`).
   - `WCP-RandAPS` lifted minimum held-out donor coverage from `0.7734` to `0.9064` (with `1/8` vacuous donor `H` explicitly flagged).
2. **Beyond Split Conformal (`D123` CCLE + `D124` `METABRIC → CPTAC`):**
   - **Within-distribution CCLE (`D123`):** `M2_CQR_QuantileGBR` beat `M1_Split` in `8/10` drugs on Winkler score (`q_BH = 0.0293 < 0.05`) and pushed `2/10` drugs below `W/Marg < 0.70` at `>= 0.90` coverage (`Dabrafenib 0.560`, `Afatinib-2 0.599`).
   - **Real Cohort / Lineage OOD Shift (`D123` & `D124`):** High-dimensional density-ratio `WCP` suffers severe **Kish `ESS` collapse** (`ESS = 8.6–55.2` in CCLE; `AUROC = 0.9985` domain separability in `METABRIC → CPTAC`) triggering **Tibshirani's infinite-interval phase transition (`p_{n+1}(x) > alpha`)** when unclipped (`>2,150` infinite intervals at `clip10+`).
   - **Practical discovery (`D124`):** **Clipped `WCP-CQR (clip5)`** achieved the best finite calibration under real cohort shift (`90.15%`, `34/40` CIs containing `90%`, `0` infinite intervals), while `CQR_QGBM` halved Winkler (`10.13 → 5.02`). Yet median external `W/Marg` stayed `> 1.0` — proving the need for **low-dimensional / localized / Mondrian / studentized conformal methods** in Wave 35!
3. **Closed-Loop Discipline (`REV-15`–`REV-17`):**
   - Atomic wave pushes eliminated split-wave review misses.
   - `17-1` reinforced strict **Name-vs-Statement honesty** in Lean 4: NEVER name a `Finset`-sum theorem after a matrix/eigenvalue/cohomology theorem unless those objects appear in the Lean statement.
   - Independent `v4.34.1` Mathlib compilation is now LIVE on the reviewing host (`D125` compiled `20/20` clean!).

---

## 3. Active Roadmap (Waves 35 → 37)

| Wave | Packages | Strategic Roadmap Focus |
|---|---|---|
| **Wave 35 (NEXT — NOW)** | **`ext/D126`–`ext/D129`** | - **`D126`:** Real Cross-Organ Human Spatial Transcriptomics #2 (**`Zenodo 18306028` Breast Cancer Liver Metastasis 10x Visium `A_0069226` & `B_0069229`** + cross-section & primary-breast `Zenodo 4751624` spatial-gene transfer with `GUDHI` + warm-start `POT FGW` + spatial Dirichlet energy + `Clipped-WCP` vs `RandAPS`!).<br>- **`D127`:** Live CCLE Conformal Efficiency Breakthrough (**Mondrian-Lineage CQR + Studentized-Residual Conformal + Low-Dim PCA Density-Ratio `WCP` (`clip3`/`clip5`) + Jackknife+**) testing whether localized/low-dim conformal avoids `ESS` collapse and pushes more drugs under `W/Marg < 0.70–0.80`!<br>- **`D128`:** Fresh Non-Overlapping Axis #6 (**Polyamine / Arginine / Urea-Cycle: `ODC1, SRM, SMS, ARG2, ASS1`** or live-verified MS-prot `>= 250` panel) across CCLE MS-prot + paginated `METABRIC → CPTAC` (`Low-Dim PCA WCP-CQR (clip3/clip5)` + `Studentized Conformal`) + `GTEx v8` `52` native organs.<br>- **`D129`:** **Lean 4 Module #43 (`SocrateAI/FiniteWeightedConformalShift.lean`)** — Formal finite-sum (`Finset` / `ℝ`) guarantees of **Weighted Conformal Prediction under Likelihood-Ratio Weighting**: exact weight normalization, Tibshirani finite-vs-infinite interval phase transition (`p_{n+1} > alpha`), Kish `ESS` Cauchy–Schwarz bounds (`1 <= ESS <= n`), and weight-clipping deviation bounds — **100% `17-1`-compliant naming & `v4.34.1`-compatible Mathlib proofs (`670` cumulative public theorems & lemmas)!** |
| **Wave 36** | **`ext/D130`–`ext/D133`** | - **`D130`:** Multi-study Spatial Transcriptomics (`GSE144239` Cutaneous SCC Visium + `Zenodo 4751624` + `Zenodo 18306028`) pan-tissue topological/sheaf invariance benchmark.<br>- **`D131`:** CCLE Adaptive Conformal Inference (`ACI`) / Mondrian-CQR across full multi-class drug mechanisms + conformalized active learning (`GP-UCB` with conformal uncertainty).<br>- **`D132`:** Fresh Axis #7 (e.g. **One-Carbon / Folate / Methionine Cycle** `MTHFD2, SHMT2, MAT2A, AHCY, TYMS`) cross-cohort transfer + Organon-Bench v2.2.<br>- **`D133`:** **Lean 4 Module #44 (`SocrateAI/FiniteEdgeSheafDirichletStability.lean`)** — Formal finite-graph (`Finset` / `ℝ`) **Edge-Weighted Cellular Sheaf / Restriction-Map Dirichlet Energy Stability** under biological edge-weight perturbation (strictly `17-1`-compliant finite-graph naming, `690` cumulative public theorems & lemmas!). |
| **Wave 37+** | **`ext/D134`+ & Owner Gates** | - Consolidate **Organon-Bench v3.0** open-source release package (standardized Python benchmark runner + anti-leakage test harness) + await owner merges of PR `#162` (Gate v2 + binary guard), `contrib/closed-loop-review-skills`, and `feedback/REV-2026-12-05-05`. |
