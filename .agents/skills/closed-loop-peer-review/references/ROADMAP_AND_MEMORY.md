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
| **Wave 35 (PUSHED — `11cd556`..`e3d64f6`)** | **`ext/D126`–`ext/D129`** | **COMPLETED, GOLDFISH-AUDITED (6 criticals + 11 minors fixed pre-push!), 16/16 `organon_ci.py` PASS & ATOMICALLY PUSHED (`Organon-Bench v2.1.0`, `33` artifacts, `43` Lean modules / `670` thms + `190` defs).** |
| **Wave 36 (PUSHED — `e9a09b6`..`434083f`)** | **`ext/D130`–`ext/D133`** | **COMPLETED, GOLDFISH-AUDITED (6 criticals + 10 minors fixed pre-push — caught real `M10` `y_cal` leak, dead `AQ3` `q_hat`, & `D133` `sheafEnergy` reading!), 16/16 `organon_ci.py` PASS & ATOMICALLY PUSHED (`Organon-Bench v2.2.0`, `36` artifacts, `44` Lean modules / `690` thms + `197` defs, `0/20` proof-skeleton leads `>= 0.40`!).** |
| **Wave 37+** | **`ext/D134`+ & Owner Gates** | - Consolidate **Organon-Bench v3.0** open-source release package (standardized Python benchmark runner + anti-leakage test harness) + await owner merges of PR `#162` (Gate v2 + binary guard), `contrib/closed-loop-review-skills`, and `feedback/REV-2026-12-05-05`. |
