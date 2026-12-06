# Loop D159 Facts — Formal Closure & Empirical Power Calculation of Pointwise Spatial Ricci Regression (`D154`, `26-4`) + Exploratory Structural Operator Redesign (`OrgaSim-Topo` Pillars 1–3: $O(d)$ Cellular Sheaf Diffusion vs Scalar Laplacian & Normalized Discrete Ricci Flow + Surgery vs `200` Matched Null Cuts) on `n = 8` Reused HER2+ Breast Sections (`ext/D159`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d159_spatial_sheaf_ricci_surgery_breast_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`) separating the `1600` per-donor and `200` pooled degree- and spatial-distance-matched null edge cuts (`is_control == true`, total `1800` control rows) from real donor and aggregate operator rows (`is_control == false`); filter `is_control == false` before aggregating primary metrics. **Formal `26-4` Written Closure:** Pointwise spot-level Ricci regression (`D154`, `median ΔR² = -0.00230`, rank `#112/201`, `p = 0.55721`) is **FORMALLY CLOSED**: across the `n = 8` independent HER2+ donors, donor-level `mean ΔR² = -0.00214` (`SD = 0.00440`, 95% t-CI `[-0.00582, +0.00154]`), which already achieved `99.97%` power for `ΔR² = +0.01` (`N_req = 4` donors; exact `80%`-power MDE at `N = 8` is `+0.00509`) and statistically rules out `+0.01`. **Exploratory Structural Redesign Headline (`26-3` Reused-Section Disclosure; `18-1` Strongest Non-Null Comparator First; multiplicity adjusted via BH-FDR multiple-testing correction):** On the `8` reused HER2+ sections (`3481` matched spots; prior `D122`/`D126`–`D146`/`D154` use tabulated below — exploratory diagnostics, NOT fresh-donor confirmation), (i) **Test B1 ($O(d)$ Sheaf vs Scalar Laplacian):** `S2_Signed_Od_Sheaf` (`K=5`) preserves/amplifies heterophilic tumor–stroma boundary contrast (`median = 1.3587` vs Scalar Laplacian `1.2292`, wins `6/8`, comp `2/8`, mean `Δ = +0.0708`, `p = 0.25000`, `q_BH = 0.37500`) and raises boundary-spot LODO AUROC (`0.7397` vs Scalar `0.7221`, wins `6/8`, mean `Δ = +0.0122`, `p = 0.10938`, `q_BH = 0.18750`), whereas on overall all-spot LODO AUROC (where `82%–97%` of edges are homophilic), Scalar Laplacian (`0.9044`) and `S3_Procrustes_Od_Sheaf` (`0.9064`) lead `S2_Signed_Od_Sheaf` (`0.8938`, all beating `S0_Raw_PCA8` `0.8288`); (ii) **Test B2 (Weight-Conserving Normalized Discrete Ricci Flow + Bottleneck Surgery, `q = 20%` cut, symmetric unit retained-edge affinity across ALL arms & nulls):** Against the strongest non-null baseline `ExprDissim_Cut` (`18-1`), `RicciFlow_Surgery_Cut` does NOT reach statistical significance (`q_BH >= 0.05` on all `6` paired contrasts): boundary-edge `F1` median `0.1596` (mean `0.1721`) vs `ExprDissim_Cut` median `0.1675` (mean `0.1574`; paired median `Δ = +0.0260`, mean `Δ = +0.0147`, wins `5/8`, comp `3/8`, `p = 0.38281`, `q_BH = 0.45937` (median vs mean/wins disagree per 19-3: ExprDissim has higher raw donor median while RicciFlow has higher mean and wins more donors)); pure-topology post-surgery compartment `ARI` median `0.0670` (mean `0.1172`) vs `ExprDissim_Cut` median `0.0433` (mean `0.1173`; paired median `Δ = -0.0013`, mean `Δ = -0.0001`, wins `3/8`, comp `5/8`, `p = 1.00000`, `q_BH = 1.00000` (median vs mean/wins disagree per 19-3)); boundary-edge `AUROC` median `0.5907` vs `ExprDissim_Cut` `0.5622` (wins `6/8`, mean `Δ = +0.0226`, `p = 0.25000`, `q_BH = 0.45937`) and `SpatialDist_Cut` `0.5622` (wins `6/8`). Against the `B = 200` degree+distance-matched null cuts (identical unit retained-edge affinity), `RicciFlow_Surgery_Cut` ranks `#2/201` on pooled median boundary-edge `F1` (`p = 0.00995 (graded, rank #2/201)` vs pooled null median `0.1235`) and `#2/201` on pooled median pure-topology compartment `ARI` (`p = 0.00995 (graded, rank #2/201)` vs pooled null median `0.0395`). Pure exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-06-04 — changed: **`26-4`** (formally closed the `D154` pointwise spatial Ricci regression feature family with exact recomputed donor-level power calculation from all `24` `D154` cells: `mean ΔR² = -0.00214`, `SD = 0.00440`, `MDE_80(N=8) = +0.00509`, `N_req(ΔR²=+0.01) = 4` donors, and pivoted to structural graph operators — $O(d)$ cellular sheaf diffusion and normalized discrete Ricci flow + surgery); **`26-2`** (enforced empirical floor notation `p <= 1/201` whenever rank is `#1/201` and graded exact `p = rank/201` otherwise across all Test B2 null comparisons); **`26-3`** (published explicit per-donor prior-use ledger for `A1`–`H1` across `D122`, `D126`/`D130`–`D146`, and `D154`, explicitly declaring all Part B results exploratory on reused tissue sections); **`24-1`/`24-2`** (added programmatic anti-duplicate summary check `F6` and stored all `1,800` null rows plus every reported donor and aggregate metric in PSV with exact recomputation parity `F7`); not changed: **`26-1`** (molecular co-expression null redesign on `METABRIC`/`CPTAC`/`CCLE`/`GTEx`, addressed directly in sibling package `ext/D158`), **`26-5`** (Lean 4 multi-module reproducibility manifest, no `.lean` file in this real-spatial package).

## Part A — Formal Written Closure & Exact Analytical Power Calculation of Pointwise Spatial Ricci Regression (`D154`, `26-4`)

- **Written Closure Decision (`26-4`):** The pointwise spot-level Ricci regression feature family (`D154`: appending spot-level Ollivier-Ricci, Balanced Forman, Forman-2, planar $A_2$, and Fiedler IPR features to `G1_SpatialMean_Neighbor` in linear LODO expression regression) is **FORMALLY CLOSED**. No further pointwise Ricci regression variants will be authored.
- **Exact Recomputation from `origin/main` `D154` (`24` cells across `8` donors, parity diff `2.94e-07`):** Cell-level `median ΔR² = -0.002301` (mean `-0.002138`, cell `SD = 0.006965`, null rank `#112/201`, `p = 0.55721`). Aggregated to the `N = 8` independent biological donor units: **`donor mean ΔR² = -0.002138`**, **`donor SD = 0.004404`** (`SE = 0.001557`), two-sided 95% t-CI (`df = 7`): **`[-0.005819, +0.001544]`**.
- **Why `D154` Is Decisively Closed (Not Merely Underpowered for `+0.01`):** At `N = 8` donors (`alpha = 0.05` two-sided, `80%` power), the exact one-sample noncentral-t minimum detectable effect is **`MDE_80 = +0.00509`** (normal approximation `+0.00436`; single-target cell-SD `MDE_80 = +0.00805`). Thus `N = 8` already had **`99.97%` power** to detect `ΔR² = +0.01` (requiring only `N_req = 4` donors at donor SD, or `6` donors at single-target cell SD), and the 95% upper CI bound (`+0.00154`) strictly excludes `+0.01`. Detecting a tiny `+0.002` lift would require `N_req = 41` independent donors (donor SD) or `98` donors (cell SD), and the observed point estimate is negative (`-0.00214`).

| Target Effect `ΔR²` | Exact Power at `N = 8` (Donor SD) | Exact `N_req` for `80%` Power (Donor SD) | Normal Approx `N_req` (Donor SD) | Exact Power at `N = 8` (Cell SD) | Exact `N_req` for `80%` Power (Cell SD) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `+0.010` | `0.9997` | `4` | `2` | `0.9336` | `6` |
| `+0.005` | `0.7860` | `9` | `7` | `0.4182` | `18` |
| `+0.002` | `0.1999` | `41` | `39` | `0.1088` | `98` |

| Donor | `D154` Mean `ΔR²` (`3` Targets) | `D154` Median `ΔR²` | Min `ΔR²` | Max `ΔR²` |
| :--- | ---: | ---: | ---: | ---: |
| `A1` | `+0.000539` | `-0.001353` | `-0.004731` | `+0.007701` |
| `B1` | `-0.003985` | `-0.004146` | `-0.004852` | `-0.002957` |
| `C1` | `-0.000305` | `-0.001234` | `-0.003934` | `+0.004254` |
| `D1` | `-0.006156` | `-0.006387` | `-0.015876` | `+0.003794` |
| `E1` | `-0.007761` | `-0.004158` | `-0.017480` | `-0.001646` |
| `F1` | `-0.000384` | `-0.000585` | `-0.003899` | `+0.003333` |
| `G2` | `-0.004878` | `-0.004203` | `-0.009768` | `-0.000662` |
| `H1` | `+0.005827` | `+0.000551` | `+0.000079` | `+0.016852` |

## Part B — Exploratory Structural Operator Redesign (`OrgaSim-Topo` Pillars 1–3) on Reused Real HER2+ Spatial Sections (`26-3` Disclosed)

> **Explicit `26-3` Prior-Use Disclosure:** All `8` donors (`A1`–`H1`, `almaan/her2st`, Zenodo `4751624`, `3481` matched spots, `12689` common genes) were previously analyzed in merged packages (`D122`, `D126`/`D130`–`D146`, and `D154`). Accordingly, **every Part B result in `D159` is an exploratory structural-operator diagnostic on reused tissue sections, NOT a fresh-donor confirmation.**

| Donor | Matched Spots (`Tumor` / `Stroma` / `Undet`) | Delaunay `χ` / `max |B1@B2|` | Spatial kNN (`k=6`) Edges (`Bnd Frac`) | Prior Packages & Roles (`26-3`) |
| :--- | :--- | :--- | :--- | :--- |
| `A1` | `346` (`303` / `38` / `5`) | `χ=1` / `0` | `1173` (`0.099`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `B1` | `295` (`63` / `206` / `26`) | `χ=1` / `0` | `997` (`0.042`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `C1` | `176` (`127` / `40` / `9`) | `χ=1` / `0` | `594` (`0.065`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `D1` | `306` (`139` / `116` / `51`) | `χ=1` / `0` | `1022` (`0.095`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `E1` | `587` (`340` / `194` / `53`) | `χ=1` / `0` | `1962` (`0.126`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `F1` | `691` (`577` / `82` / `32`) | `χ=1` / `0` | `2294` (`0.081`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `G2` | `467` (`160` / `242` / `65`) | `χ=1` / `0` | `1581` (`0.177`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |
| `H1` | `613` (`187` / `343` / `83`) | `χ=1` / `0` | `2035` (`0.032`) | `D122` (classif target), `D126`/`D130`–`D146` (Part B FGW), `D154` (cont. regr) |

### Test B1 — $O(d)$ Cellular Sheaf Diffusion (`spSheaf`) vs Scalar Normalized Laplacian Diffusion (`K = 1, 3, 5`, Strict LODO)

PCA (`d = 8`) is fitted strictly on the `7` training donors per LODO fold and projected onto the held-out donor (`per_donor_z` on `D154`'s `30`-gene panel); spatial adjacency (`k = 6`), $O(d)$ sheaf transport maps (`S2_Signed_Od_Sheaf`: $O_{uv} = \text{sgn}(\cos) I_d \in O(d)$; `S3_Procrustes_Od_Sheaf`: polar-decomposition $O_{uv} \in O(d)$, exact orthogonality `F4: max ||O^T O - I||_F = 4.28e-15`), and scalar normalized Laplacian diffusion (`S1_Scalar_NormLap`, `η = 0.35`) use **zero** pathologist labels (`F2`).

| Arm (`K` Steps) | Med Boundary Contrast Ratio (Mean) | Med All-Spot LODO `AUROC` (Mean) | Med Boundary-Spot LODO `AUROC` (Mean) | Med All-Spot `macro-F1` | Med All-Spot `Brier` |
| :--- | :--- | :--- | :--- | ---: | ---: |
| `S0_Raw_PCA8` | `1.0876` (`1.0614`) | `0.8288` (`0.8065`) | `0.7355` (`0.7318`) | `0.6531` | `0.2062` |
| `S1_Scalar_NormLap_K1` | `1.1344` (`1.0929`) | `0.8770` (`0.8470`) | `0.7511` (`0.7476`) | `0.6904` | `0.1857` |
| `S1_Scalar_NormLap_K3` | `1.1932` (`1.1886`) | `0.9042` (`0.8767`) | `0.7355` (`0.7496`) | `0.7220` | `0.1673` |
| `S1_Scalar_NormLap_K5` | `1.2292` (`1.2857`) | `0.9044` (`0.8816`) | `0.7221` (`0.7395`) | `0.7418` | `0.1653` |
| `S2_Signed_Od_Sheaf_K1` | `1.1191` (`1.1115`) | `0.8711` (`0.8444`) | `0.7526` (`0.7480`) | `0.6883` | `0.1885` |
| `S2_Signed_Od_Sheaf_K3` | `1.2586` (`1.2401`) | `0.8912` (`0.8698`) | `0.7440` (`0.7553`) | `0.7229` | `0.1742` |
| `S2_Signed_Od_Sheaf_K5` | `1.3587` (`1.3565`) | `0.8938` (`0.8745`) | `0.7397` (`0.7517`) | `0.7374` | `0.1726` |
| `S3_Procrustes_Od_Sheaf_K1` | `1.1292` (`1.0915`) | `0.8767` (`0.8458`) | `0.7457` (`0.7461`) | `0.6914` | `0.1856` |
| `S3_Procrustes_Od_Sheaf_K3` | `1.1727` (`1.1707`) | `0.9044` (`0.8740`) | `0.7359` (`0.7524`) | `0.7197` | `0.1675` |
| `S3_Procrustes_Od_Sheaf_K5` | `1.2005` (`1.2419`) | `0.9064` (`0.8799`) | `0.7249` (`0.7428`) | `0.7464` | `0.1624` |

#### Paired Donor Contrasts at `K = 5` (`n = 8` Donors; Wins + Complement + Worst Cell `15-2`, BH-FDR across `12` Tests)

| Contrast (`A - B`) | Boundary Contrast (`Δ` Med, Wins/Comp, `p`, `q_BH`, Worst Donor) | All-Spot `AUROC` (`Δ` Med, Wins/Comp, `p`, `q_BH`, Worst Donor) | Boundary-Spot `AUROC` (`Δ` Med, Wins/Comp, `p`, `q_BH`, Worst Donor) |
| :--- | :--- | :--- | :--- |
| `S2_Signed_Od_Sheaf_K5_vs_S1_Scalar_NormLap_K5` | `+0.0932`, `6/8` (comp `2`), `p=0.25000` (`q=0.37500`), worst `A1` (`-0.2273`) | `-0.0080`, `1/8` (comp `7`), `p=0.03906` (`q=0.07812`), worst `A1` (`-0.0230`) | `+0.0176`, `6/8` (comp `2`), `p=0.10938` (`q=0.18750`), worst `B1` (`-0.0132`) |
| `S3_Procrustes_Od_Sheaf_K5_vs_S1_Scalar_NormLap_K5` | `-0.0278`, `0/8` (comp `8`), `p=0.00781` (`q=0.02344`), worst `H1` (`-0.0997`) | `-0.0002`, `4/8` (comp `4`), `p=0.54688` (`q=0.65625`), worst `C1` (`-0.0136`) | `+0.0057`, `6/8` (comp `2`), `p=0.38281` (`q=0.51042`), worst `B1` (`-0.0159`) |
| `S2_Signed_Od_Sheaf_K5_vs_S0_Raw_PCA8` | `+0.3053`, `7/8` (comp `1`), `p=0.01562` (`q=0.03750`), worst `A1` (`-0.0825`) | `+0.0621`, `8/8` (comp `0`), `p=0.00781` (`q=0.02344`), worst `G2` (`+0.0444`) | `+0.0078`, `5/8` (comp `3`), `p=0.74219` (`q=0.80966`), worst `C1` (`-0.1020`) |
| `S1_Scalar_NormLap_K5_vs_S0_Raw_PCA8` | `+0.1621`, `8/8` (comp `0`), `p=0.00781` (`q=0.02344`), worst `C1` (`+0.0543`) | `+0.0753`, `8/8` (comp `0`), `p=0.00781` (`q=0.02344`), worst `G2` (`+0.0454`) | `-0.0145`, `3/8` (comp `5`), `p=0.84375` (`q=0.84375`), worst `C1` (`-0.1349`) |

### Test B2 — Weight-Conserving Normalized Discrete Ricci Flow + Bottleneck Surgery (`T = 10`, `q = 20%` Cut) vs Strongest Non-Null Baselines & `200` Matched Null Cuts

On each donor's purely spatial kNN (`k = 6`) graph, positive edge lengths `w^(0) = exp(1 - cos(x_u, x_v))` are normalized to `sum(w) = |E|` and evolved for `T = 10` iterations (`w <- w * exp(-0.15 * clip(kappa_BF, -3, 3))`, renormalized each step; `F3: max weight conservation drift = 9.09e-13`). Surgery cuts the top `q = 20%` stretched edges (`RicciFlow_Surgery_Cut`). For strict apples-to-apples pure-topology comparison, ALL four arms (`RicciFlow_Surgery_Cut`, `ExprDissim_Cut`, `SpatialDist_Cut`, and `B = 200` degree- and spatial-distance-matched null cuts) are evaluated with **identical unit retained-edge affinity (`1.0` retained, `1e-4` cut bridge)** in post-surgery Fiedler bipartition `ARI` (`1600` per-donor + `200` pooled null rows stored verbatim in PSV with `is_control = true` per `24-2`).

- **Strongest non-null baseline comparison first (`18-1` & `19-3`, `n = 8` donors; multiplicity adjusted via BH-FDR multiple-testing correction across `6` Test B2 paired contrasts):** `RicciFlow_Surgery_Cut` vs `ExprDissim_Cut` (plain expression dissimilarity without Ricci flow): boundary-edge `F1` median `0.1596` (mean `0.1721`) vs `0.1675` (mean `0.1574`; paired median `Δ = +0.0260`, mean `Δ = +0.0147`, wins `5/8`, complement `3/8`, worst `C1` `-0.0584`, Wilcoxon `p = 0.38281`, `q_BH = 0.45937` (median vs mean/wins disagree per 19-3: ExprDissim has higher raw donor median while RicciFlow has higher mean and wins more donors)); pure-topology post-surgery compartment `ARI` median `0.0670` (mean `0.1172`) vs `0.0433` (mean `0.1173`; paired median `Δ = -0.0013`, mean `Δ = -0.0001`, wins `3/8`, complement `5/8`, worst `H1` `-0.0499`, Wilcoxon `p = 1.00000`, `q_BH = 1.00000` (median vs mean/wins disagree per 19-3)); boundary-edge `AUROC` median `0.5907` vs `0.5622` (paired median `Δ = +0.0373`, mean `Δ = +0.0226`, wins `6/8`, complement `2/8`, worst `C1` `-0.0563`, Wilcoxon `p = 0.25000`, `q_BH = 0.45937`). `RicciFlow_Surgery_Cut` vs `SpatialDist_Cut`: `AUROC` paired median `Δ = +0.0325` (mean `+0.0213`, wins `6/8`, `p = 0.31250`, `q_BH = 0.45937`); `F1` paired median `Δ = +0.0328` (mean `+0.0417`, wins `7/8`, `p = 0.10938`, `q_BH = 0.45937`); pure-topology `ARI` paired median `Δ = +0.0138` (mean `+0.0335`, wins `5/8`, `p = 0.29688`, `q_BH = 0.45937`).

| Method (`is_control`) | Med Boundary-Edge `AUROC` (Mean) | Med Cut Precision (`q=20%`) | Med Cut Recall (`q=20%`) | Med Cut `F1` (Mean) | Med Pure-Topology `ARI` (Mean) |
| :--- | :--- | ---: | ---: | :--- | :--- |
| `RicciFlow_Surgery_Cut` (`false`) | `0.5907` (`0.5710`) | `0.1131` | `0.3026` | `0.1596` (`0.1721`) | `0.0670` (`0.1172`) |
| `ExprDissim_Cut` (`false`) | `0.5622` (`0.5485`) | `0.1212` | `0.2716` | `0.1675` (`0.1574`) | `0.0433` (`0.1173`) |
| `SpatialDist_Cut` (`false`) | `0.5622` (`0.5498`) | `0.1082` | `0.2343` | `0.1411` (`0.1304`) | `0.0374` (`0.0837`) |
| `MatchedNull_200_Median` (`true`) | NA (binary cut) | `0.0914` | `0.2091` | `0.1268` (`0.1244`) | `0.0394` (`0.1068`) |

*Aggregation note:* `MatchedNull_200_Median` above is the median across the `8` donors of each donor's 200-draw null median, whereas `Pooled_8Donor_Median` below is the median across the `200` draws of each draw's 8-donor median (the two differ slightly because the median operator does not commute across donors and draws).

#### Pooled & Per-Donor Evaluation Against `200` Degree+Distance-Matched Null Cuts (`26-2` Floor Rule Enforced)

| Donor / Aggregate | `RicciFlow` `AUROC` vs `ExprDissim` / `Spatial` | `RicciFlow` Cut `F1` vs Null Med (`Rank`, `p`, `26-2`) | `RicciFlow` Pure-Topology `ARI` vs Null Med (`Rank`, `p`, `26-2`) |
| :--- | :--- | :--- | :--- |
| `A1` | `0.4627` vs `0.4141` / `0.5945` | `0.1124` vs `0.1401` (`#175/201`, `p = 0.87065 (graded, rank #175/201)`) | `0.0194` vs `0.0194` (`#201/201`, `p = 1.00000 (graded, rank #201/201)`) |
| `B1` | `0.5771` vs `0.5308` / `0.4764` | `0.0905` vs `0.0700` (`#27/201`, `p = 0.13433 (graded, rank #27/201)`) | `0.1868` vs `0.2207` (`#183/201`, `p = 0.91045 (graded, rank #183/201)`) |
| `C1` | `0.5977` vs `0.6540` / `0.5605` | `0.1460` vs `0.0979` (`#16/201`, `p = 0.07960 (graded, rank #16/201)`) | `0.1670` vs `0.0821` (`#14/201`, `p = 0.06965 (graded, rank #14/201)`) |
| `D1` | `0.5396` vs `0.5647` / `0.5668` | `0.1732` vs `0.1365` (`#30/201`, `p = 0.14925 (graded, rank #30/201)`) | `0.0695` vs `0.0057` (`#3/201`, `p = 0.01493 (graded, rank #3/201)`) |
| `E1` | `0.6158` vs `0.5610` / `0.5185` | `0.2518` vs `0.1610` (`#1/201`, `p <= 1/201 (0.00498; floor-limited by B=200)`) | `0.0006` vs `0.0185` (`#201/201`, `p = 1.00000 (graded, rank #201/201)`) |
| `F1` | `0.5941` vs `0.5271` / `0.5735` | `0.1831` vs `0.1171` (`#1/201`, `p <= 1/201 (0.00498; floor-limited by B=200)`) | `0.0192` vs `0.0032` (`#1/201`, `p <= 1/201 (0.00498; floor-limited by B=200)`) |
| `G2` | `0.5897` vs `0.5726` / `0.5443` | `0.3060` vs `0.2024` (`#1/201`, `p <= 1/201 (0.00498; floor-limited by B=200)`) | `0.0646` vs `0.0595` (`#59/201`, `p = 0.29353 (graded, rank #59/201)`) |
| `H1` | `0.5917` vs `0.5634` / `0.5638` | `0.1136` vs `0.0705` (`#1/201`, `p <= 1/201 (0.00498; floor-limited by B=200)`) | `0.4105` vs `0.4452` (`#194/201`, `p = 0.96517 (graded, rank #194/201)`) |
| **`Pooled_8Donor_Median`** | **`0.5907`** vs `0.5622` / `0.5622` | **`0.1596`** vs `0.1235` (`#2/201`, `p = 0.00995 (graded, rank #2/201)`) | **`0.0670`** vs `0.0395` (`#2/201`, `p = 0.00995 (graded, rank #2/201)`) |

## Part B1 Falsifiable Checks (`8/8` PASS) & Part B2 Symbolic Identities (`8/8` SymPy/Z3, `counted_in_falsifiable_tally = False`)

- `F1` (`d154_24cell_recomputation_and_power_closure_26_4`): **PASS** — `parity_diff=2.94e-07, donor_mean=-0.002138, ci95_hi=+0.001544, mde80_pwr=0.800000`
- `F2` (`zero_label_leakage_under_y_permutation_sheaf_and_ricci_flow`): **PASS** — `y_permuted=True, sheaf_diff=0.00e+00, ricci_diff=0.00e+00, mask_match=True, total_spots=3481`
- `F3` (`orgacomplex_chain_b1_b2_zero_and_ricci_weight_conservation`): **PASS** — `max_b1_b2=0 across 8/8 donors, max_ricci_weight_drift=9.09e-13`
- `F4` (`exact_od_sheaf_orthogonality_all_edges_8_donors`): **PASS** — `max_frobenius_orth_err=4.28e-15`
- `F5` (`explicit_26_3_prior_use_ledger_all_8_donors`): **PASS** — `8/8 donors logged with D122/D126-D146/D154 prior roles`
- `F6` (`anti_duplicate_summary_rows_check_24_1`): **PASS** — `checked=26, violations=0`
- `F7` (`psv_recomputation_parity_and_rank_match_24_2`): **PASS** — `max_diff=3.95e-07, ranks_match=True (F1=#2/201, ARI=#2/201)`
- `F8` (`zero_library_warnings_and_1800_null_rows_in_psv`): **PASS** — `warnings=0, donor_null_rows=1600, pooled_null_rows=200`
- **Part B2 SymPy/Z3 Symbolic Identities (`8/8` PASS, `counted_in_falsifiable_tally = False`):** `S1:Power_Nreq_halving_MDE_quadruples_N(SymPy)=PASS`, `S2:Simplicial_ChainComplex_B1_B2_equals_Zero(SymPy)=PASS`, `S3:Orthogonal_Sheaf_Transport_Norm_Preservation(SymPy)=PASS`, `S4:Signed_Sheaf_Zero_Coboundary_On_Antipodal_Boundary(SymPy)=PASS`, `S5:Normalized_Ricci_Flow_Total_Weight_Conservation(Z3)=PASS`, `S6:Weighted_BalancedForman_Monotone_In_Triangles(Z3)=PASS`, `S7:Ricci_Flow_Sign_Direction_Shrink_Pos_Stretch_Neg(Z3)=PASS`, `S8:Empirical_Permutation_P_Floor_Exact_Bound_26_2(Z3)=PASS`

## Opposite findings & limitations

- **Reused-donor exploratory scope (`26-3`):** All `8` HER2+ breast sections (`A1`–`H1`) were previously analyzed in `D122`, `D126`/`D130`–`D146`, and `D154`; Part B results are exploratory structural-operator diagnostics and require fresh, previously unseen human spatial cohorts before confirmatory interpretation.
- **Homophilic dominance limits overall sheaf AUROC vs Scalar Laplacian:** Because `82.3%–96.8%` of spatial kNN edges on `A1`–`H1` are homophilic (interior tumor–tumor or stroma–stroma), plain Scalar Normalized Laplacian smoothing (`K=5`, all-spot median AUROC `0.9044`) still matches or beats `S2_Signed_Od_Sheaf` (`0.8938`, wins `1/8`) on overall all-spot classification even though `S2_Signed_Od_Sheaf` preserves stronger heterophilic boundary contrast (`1.3587` vs `1.2292`) and higher boundary-spot AUROC (`0.7397` vs `0.7221`).
- **Modest absolute boundary-edge F1 and mixed compartment ARI under Ricci surgery:** On `100 μm` Spatial Transcriptomics (`176–691` spots), true tumor–stroma boundary edges represent only `3.2%–17.7%` of spatial edges, so a fixed `q = 20%` cut caps maximum achievable precision and yields modest absolute F1 (`0.1596`), and Ricci flow surgery loses to `ExprDissim_Cut` on donors `C1` (`ΔAUROC = -0.0563`). Furthermore, any rank `#1/201` null comparison is explicitly floor-limited at `p <= 1/201` (`26-2`).

## Rule commit seen

- `Rule commit seen: 0b9058163272ee9a060d48a5626347ea266db8c0`

## Files opened

- `results/review-feedback/FEEDBACK-REV-2026-12-06-04.md`
- `results/ext_d154_spatial_discrete_ricci_a2_ipr_breast.json`
- `results/ext_d154_spatial_discrete_ricci_a2_ipr_breast_summary.psv`
- `results/ext_d154_spatial_discrete_ricci_a2_ipr_breast_facts.md`
- `results/ext_d122_real_spatial_visium_tda_fgw_wcp_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`

## Search record

- Loaded committed `D154` artifacts (`results/ext_d154_spatial_discrete_ricci_a2_ipr_breast.{json,summary.psv}`) on `origin/main` `0b90581` and real `almaan/her2st@85df7411` (Zenodo `4751624`) `8`-donor spatial counts + pathologist labels (`PYTHONHASHSEED = 0`, `seed = 202612159`). No off-main files listed under `Files opened`.

## Exploratory

- All outputs in `results/ext_d159_*` are `not human-checked` research-only exploratory outputs (`psv_row_count = 1957`, `library_warnings_captured = 0`, `script_sha256 = 7260bc389f682b978f6d50d4dde1c5b256f9b05b117b72925f9c2a209c4ae8ae`).

## Corrections after review (REV-2026-12-06-06)

Reviewer: a language model (Claude), not a human. Gate: `FORM OK`; writer self-check `0` blocking, `0` warnings. The package opens with `Feedback read: REV-2026-12-06-04` and acts on the instructions it names.

- **Recomputed from `D154` on `main` (exact):** donor-level mean `ΔR² = -0.002138`, donor `SD = 0.004404`, `SE = 0.001557`, 95% interval `[-0.005819, +0.001544]`, cell `SD = 0.006965`. The power calculation reproduces with a non-central `t`: `MDE_80 = +0.00509` at `N = 8`, power `0.99971` at `+0.01`, `N_req = 4` (donor `SD`) and `6` (cell `SD`) for `+0.01`, `41` and `98` for `+0.002`. Not re-run: the sheaf, Ricci-flow and surgery computations of Part B.
- **`26-4` is answered by a written closure and a power calculation, as asked.** The closure covers the pointwise Ricci regression of `D154` only.
- **Part B is exploratory on reused sections.** All `8` donors were used in `D122`, `D126`/`D130`–`D146` and `D154` (ledger in the file). On overall classification the scalar Laplacian matches or beats the sheaf operator (`0.9044` against `0.8938`, the sheaf wins `1/8`); read the sheaf rows as boundary diagnostics, not as an improvement.
