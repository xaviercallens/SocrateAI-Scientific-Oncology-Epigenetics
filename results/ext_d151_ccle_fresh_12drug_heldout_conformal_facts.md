# Loop D151 Facts — Prospective Fresh 12-Drug Held-Out CCLE Conformal Benchmark (`0/12` Overlap with All Prior CCLE Conformal Drugs `D107`–`D147`; Pre-Committed Arms + One New Arm `M22_SuperLineage_CalibBlend_CQR`) (`ext/D151`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d151_ccle_fresh_12drug_heldout_conformal_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`); filter **`is_control == false`** for the **`12` fresh unseen CCLE drugs** (`192` primary rows = `12 drugs × 2 regimes × 8 arms`) and `is_control == true` for the `2` fresh shuffled-label negative controls (`THZ-2-102-1_SHUFFLED_CTRL`, `Daporinad_SHUFFLED_CTRL`, `32` rows) — never mix controls into primary conformal aggregates.
> **Feedback read:** `REV-2026-12-06-01` (off-main `origin/feedback/REV-2026-12-06-01`, plus merged `REV-2026-12-05-10`, `REV-2026-12-05-09`, `REV-2026-12-05-08`, `REV-2026-12-05-07` at `1714e35`) — changed: **`FEEDBACK-REV-2026-12-06-01.md`, `23-3`** ("Stop selecting conformal arms on the cells that score them. ... Before adding an arm, set aside drugs (or patients) that no earlier package used, declare them in the package, and report the new arm there only."): excluded all `10` reused CCLE conformal drugs (`D123`/`D127`/`D131`/`D135`/`D139`/`D143`/`D147`) plus all `14` additional drugs scored in `D107`/`D111`/`D115`/`D119` (`24` excluded drugs + canonical twins, verified exhaustive across `D01`–`D149`), selected **`12` completely fresh CCLE drugs** (`0/12` overlap) strictly by pre-declared outcome-blind eligibility rules (`n_common >= 550`, `q99 - q01 >= 0.65`, `sd >= 0.18`, distinct primary target), evaluated `7` pre-committed arms (`M0`, `M1`, `M2`, `M11a`, `M12`, `M14`, `M19`) out-of-sample, and scored ONE new arm **`M22_SuperLineage_CalibBlend_CQR`** strictly on this fresh `12`-drug held-out panel; **`FEEDBACK-REV-2026-12-06-01.md`, `23-4`** ("Name the latest feedback file you read first."): `REV-2026-12-06-01` is named first above; **`FEEDBACK-REV-2026-12-05-09.md`, `21-3` & `21-4`** ("If a PSV mixes controls with real units in one column, say so in the first lines of `facts.md`."; "A Winkler win at `W/Marg ≈ 1` is not a width result."): explicit `is_control` column + header filter, and every Winkler contrast states in the same sentence the majority-count leader and both arms' `W/Marg` relative to the no-model marginal band; **`FEEDBACK-REV-2026-12-05-08.md`, `20-1` & `20-2`** ("A count you did not commit is a writer report, and must say so."; "When you cite a review round, cite the file and the instruction number, not your memory of it."): zero uncommitted critic/sub-agent counts anywhere, and every prior rule is quoted verbatim with exact filename and ID; **`FEEDBACK-REV-2026-12-05-07.md`, `19-2` & `19-3`** ("Over-coverage is not an efficiency result either."; "Put the headline's mean beside its win count whenever the two disagree."): every arm is tagged `under-cover` (`< 0.90`), `INTERIOR` (`[0.90, 0.94]`), or `over-cover` (`> 0.94`), inline coverage vs `0.90` appears in every width/Winkler sentence (`18-2`), and every contrast reports wins + complement + mean Δ + median Δ with explicit disagreement flags; not changed: **`23-1`, `23-2` & `21-1`** (cross-cohort METABRIC/CPTAC negative-`R²` and 200-random-gene null — not a cross-cohort gene-axis package), **`19-1` & `21-2`** (Lean 4 — no `.lean` file in this package), **`19-4`** (MS-proteomics missing entity in title — this package uses CCLE RNA-seq + drug AUC), **`22-1`, `22-2`, `22-3`** (PR `#142` GPU T4 track — non-applicable to this CPU public-API CCLE benchmark).

Rule commit seen: `1714e351f5ed8e9c1e56b57890c645bd612fdcad`

## Executive Headline (`12` Fresh Unseen CCLE Drugs, `0/12` Prior Overlap, `is_control == false`)

1. **Strict `23-3` Prospective Held-Out Integrity:** All `12` evaluated drugs (`THZ-2-102-1, Daporinad, Gemcitabine, GSK1070916, Bleomycin, Thapsigargin, PI-103, Belinostat, OSI-027, ObatoclaxMesylate, 5Z-7-Oxozeaenol, SNX-2112`) have **`0/12` overlap** with the `10` reused CCLE conformal drugs (`D123`–`D147`) and **`0/12` overlap** with all `24` drugs (and canonical-name twins) scored in any prior CCLE ML/conformal package across `D01`–`D149` (`D107`, `D111`, `D115`, `D119`, `D123`, `D127`, `D131`, `D135`, `D139`, `D143`, `D147`). All `7` pre-committed arms (`M0`, `M1`, `M2`, `M11a`, `M12`, `M14`, `M19`) and the single new arm **`M22_SuperLineage_CalibBlend_CQR`** were scored strictly on this unseen `12`-drug panel; multiplicity is controlled per regime via Benjamini-Hochberg FDR (`q_BH` across `32` paired contrasts).
2. **Out-of-Sample Evaluation of Pre-Committed `M14` and `M19` vs Strongest Base `M2_CQR_QuantileGBR` (Out-of-Lineage PRIMARY, `12` fresh drugs):** - **`M14_CalibBlend_CQR_LinearGBR` vs `M2_CQR_QuantileGBR`:** Winkler (`lower` better; cov `0.9054` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M14_CalibBlend_CQR_LinearGBR` wins **`10/12`** (complement `2/12`, `mean Δ = -0.01323`, `median Δ = -0.01208`, exact Wilcoxon `p = 0.07715`, multiple-testing `q_BH = 0.15430`), where majority-count leader `M14_CalibBlend_CQR_LinearGBR` (10/12) is narrower than the no-model marginal band (`W/Marg = 0.9575 < 1.00`) while `M2_CQR_QuantileGBR` is narrower than the no-model marginal band (`W/Marg = 0.9585 < 1.00`); `width_to_marginal_ratio` (`lower` better; cov `0.9054` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M14_CalibBlend_CQR_LinearGBR` wins **`4/12`** (complement `8/12`, median `0.9575` vs `0.9585`, `mean Δ = +0.00668`, `median Δ = +0.00586`, `p = 0.20361`, `q_BH = 0.31027`). - **`M19_SuperLineage_Mondrian_CQR` vs `M2_CQR_QuantileGBR`:** `worst_macro_group_cov` (`higher` better; cov `0.9212` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M19_SuperLineage_Mondrian_CQR` wins **`12/12`** (complement `0/12`, median `0.9014` vs `0.8419`, `mean Δ = +0.06285`, `median Δ = +0.03490`, `p = 0.00049`, `q_BH = 0.00781`); `max_macro_group_gap` (`lower` better; cov `0.9212` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M19_SuperLineage_Mondrian_CQR` wins **`9/12`** (complement `3/12`, median `0.0485` vs `0.0581`, `mean Δ = -0.03353`, `median Δ = -0.02004`, `p = 0.06396`, `q_BH = 0.13646`); Winkler (`lower` better; cov `0.9212` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M19_SuperLineage_Mondrian_CQR` wins **`4/12`** (complement `8/12`, `mean Δ = -0.00694`, `median Δ = +0.00715`, exact Wilcoxon `p = 0.73340`, multiple-testing `q_BH = 1.00000`) (**`19-3` count-vs-mean disagreement**), where majority-count leader `M2_CQR_QuantileGBR` (8/12) is narrower than the no-model marginal band (`W/Marg = 0.9585 < 1.00`) while `M19_SuperLineage_Mondrian_CQR` is narrower than the no-model marginal band (`W/Marg = 0.9698 < 1.00`).
3. **New Arm `M22_SuperLineage_CalibBlend_CQR` Head-to-Head on the `12` Fresh Unseen Drugs (Out-of-Lineage PRIMARY):** `M22_SuperLineage_CalibBlend_CQR` achieves median coverage **`0.9234`** (`INTERIOR` vs `0.90` target), median Winkler **`0.8551`**, median `W/Marg` **`0.9699`** (narrower than the no-model marginal band (`W/Marg = 0.9699 < 1.00`)), median `worst_macro_group_cov` **`0.9063`**, and median `max_macro_group_gap` **`0.0434`**. - **vs Strongest Base `M2_CQR_QuantileGBR` (`18-1`):** Winkler (`lower` better; cov `0.9234` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`10/12`** (complement `2/12`, `mean Δ = -0.02427`, `median Δ = -0.01540`, exact Wilcoxon `p = 0.01221`, multiple-testing `q_BH = 0.07292`), where majority-count leader `M22_SuperLineage_CalibBlend_CQR` (10/12) is narrower than the no-model marginal band (`W/Marg = 0.9699 < 1.00`) while `M2_CQR_QuantileGBR` is narrower than the no-model marginal band (`W/Marg = 0.9585 < 1.00`); `width_to_marginal_ratio` (`lower` better; cov `0.9234` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`1/12`** (complement `11/12`, median `0.9699` vs `0.9585`, `mean Δ = +0.01248`, `median Δ = +0.02382`, `p = 0.03418`, `q_BH = 0.09115`); `worst_macro_group_cov` (`higher` better; cov `0.9234` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`11/12`** (complement `1/12`, median `0.9063` vs `0.8419`, `mean Δ = +0.05355`, `median Δ = +0.04578`, `p = 0.02100`, `q_BH = 0.08398`); `max_macro_group_gap` (`lower` better; cov `0.9234` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`8/12`** (complement `4/12`, median `0.0434` vs `0.0581`, `mean Δ = -0.02769`, `median Δ = -0.02408`, `p = 0.20361`, `q_BH = 0.31027`). - **vs Pre-Committed `M14_CalibBlend_CQR_LinearGBR`:** Winkler (`lower` better; cov `0.9234` `INTERIOR` vs `0.9054` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`4/12`** (complement `8/12`, `mean Δ = -0.01104`, `median Δ = +0.00255`, exact Wilcoxon `p = 0.96973`, multiple-testing `q_BH = 1.00000`) (**`19-3` count-vs-mean disagreement**), where majority-count leader `M14_CalibBlend_CQR_LinearGBR` (8/12) is narrower than the no-model marginal band (`W/Marg = 0.9575 < 1.00`) while `M22_SuperLineage_CalibBlend_CQR` is narrower than the no-model marginal band (`W/Marg = 0.9699 < 1.00`); `worst_macro_group_cov` (`higher` better; cov `0.9234` `INTERIOR` vs `0.9054` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`11/12`** (complement `1/12`, median `0.9063` vs `0.8341`, `mean Δ = +0.06820`, `median Δ = +0.05030`, `p = 0.00146`, `q_BH = 0.01172`). - **vs Pre-Committed `M19_SuperLineage_Mondrian_CQR`:** Winkler (`lower` better; cov `0.9234` `INTERIOR` vs `0.9212` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`11/12`** (complement `1/12`, `mean Δ = -0.01732`, `median Δ = -0.01524`, exact Wilcoxon `p = 0.01611`, multiple-testing `q_BH = 0.07366`), where majority-count leader `M22_SuperLineage_CalibBlend_CQR` (11/12) is narrower than the no-model marginal band (`W/Marg = 0.9699 < 1.00`) while `M19_SuperLineage_Mondrian_CQR` is narrower than the no-model marginal band (`W/Marg = 0.9698 < 1.00`); `worst_macro_group_cov` (`higher` better; cov `0.9234` `INTERIOR` vs `0.9212` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`5/12`** (complement `7/12`, median `0.9063` vs `0.9014`, `mean Δ = -0.00930`, `median Δ = +0.00000`, `p = 0.92188`, `q_BH = 1.00000`). - **Within-Distribution Secondary (`12` fresh drugs):** Winkler (`lower` better; cov `0.9210` `INTERIOR` vs `0.9068` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`6/12`** (complement `6/12`, `mean Δ = -0.00665`, `median Δ = +0.00023`, exact Wilcoxon `p = 0.90967`, multiple-testing `q_BH = 0.93901`), where tied on count (`6/12` each) with `M22_SuperLineage_CalibBlend_CQR` narrower than the no-model marginal band (`W/Marg = 0.9767 < 1.00`) and `M2_CQR_QuantileGBR` narrower than the no-model marginal band (`W/Marg = 0.9192 < 1.00`); `worst_macro_group_cov` (`higher` better; cov `0.9210` `INTERIOR` vs `0.9068` `INTERIOR`, target `0.90`): `M22_SuperLineage_CalibBlend_CQR` wins **`12/12`** (complement `0/12`, median `0.9080` vs `0.8467`, `mean Δ = +0.07229`, `median Δ = +0.07049`, `p = 0.00049`, `q_BH = 0.00195`).
4. **Coverage Regime Audit (`18-2` / `19-2`) & Asymmetric Online Regime Disclosure:** On Out-of-Lineage (`12` fresh drugs): **`under-cover` (`< 0.90`)**: `['M0_NoModel_Marginal']`; **`INTERIOR` (`[0.90, 0.94]`)**: `['M1_SplitConformal_Ridge', 'M2_CQR_QuantileGBR', 'M11a_Online_ACI_CQR_g002', 'M12_Studentized_Ridge_Split', 'M14_CalibBlend_CQR_LinearGBR', 'M19_SuperLineage_Mondrian_CQR', 'M22_SuperLineage_CalibBlend_CQR']`; **`over-cover` (`> 0.94`)**: `NONE`. On Within-Distribution (`12` fresh drugs): **`under-cover`**: `['M0_NoModel_Marginal']`; **`over-cover`**: `NONE`. **Asymmetric Online Disclosure (`M11a_Online_ACI_CQR_g002`):** `M11a` observes each test label `y_t` sequentially immediately after predicting `t` to update `α_t`, so it is NOT a drop-in replacement for static split/Mondrian methods; on Out-of-Lineage, Winkler (`lower` better; cov `0.9011` `INTERIOR` vs `0.9035` `INTERIOR`, target `0.90`): `M11a_Online_ACI_CQR_g002` wins **`8/12`** (complement `4/12`, `mean Δ = -0.01629`, `median Δ = -0.00073`, exact Wilcoxon `p = 0.20361`, multiple-testing `q_BH = 0.31027`), where majority-count leader `M11a_Online_ACI_CQR_g002` (8/12) is narrower than the no-model marginal band (`W/Marg = 0.9457 < 1.00`) while `M2_CQR_QuantileGBR` is narrower than the no-model marginal band (`W/Marg = 0.9585 < 1.00`).

## Live cBioPortal Data Provenance & Pre-Declared Fresh 12-Drug Selection (`23-3`)

- **Live cBioPortal (`ccle_broad_2019`, `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 20261206151`):** Paginated clinical fetches with `pageSize = 10000`: `clinicalDataType = SAMPLE` returned `40978` rows across `5` pages (`truncated = False`); `clinicalDataType = PATIENT` returned `5506` rows across `1` pages (`truncated = False`). Common intersection across RNA-seq (`1156` lines), `CANCER_TYPE` (`1739` labels), and drug AUC (`266` drugs) is **`688` cell lines** across all `40` lineages (retaining singleton lineages without `D147`'s `MIN_LINEAGE_N = 5` filter, absorbed cleanly into `3` biological macro-strata with `n_cal_g < 15` Mondrian global fallback: `Hematologic_Lymphoid = 115`, `Solid_Epithelial = 450`, `Solid_Mesenchymal_Neural = 123`).
- **Outcome-blind selection rule:** Exclude all `24` prior CCLE conformal/ML drugs (`EXCLUDED_DEV_10` + `14` earlier `D107`/`D111`/`D115`/`D119` drugs) and canonical twins; require `n_common >= 550`, `q99 - q01 >= 0.65`, `sd >= 0.18` (`30` eligible drugs); sort by descending `(span, n_common)` then ascending `stableId` and pick the top `12` compounds with distinct primary pharmacological targets (`0/12` overlap verified).

| # | Fresh Drug (`is_control=false`) | `n_lines` | `q99-q01` Span | `SD(AUC)` | Primary Target | Full Target Annotation |
| ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| 1 | `THZ-2-102-1` | `636` | `0.9791` | `0.3009` | `CDK7` | `CDK7` |
| 2 | `Daporinad` | `610` | `0.9703` | `0.3477` | `NAMPT` | `NAMPT` |
| 3 | `Gemcitabine` | `616` | `0.9627` | `0.3112` | `Pyrimidine antimetabolite` | `Pyrimidine antimetabolite` |
| 4 | `GSK1070916` | `629` | `0.9618` | `0.2183` | `AURKA` | `AURKA, AURKC` |
| 5 | `Bleomycin` | `617` | `0.9452` | `0.2838` | `dsDNA break induction` | `dsDNA break induction` |
| 6 | `Thapsigargin` | `612` | `0.9399` | `0.2560` | `SERCA` | `SERCA` |
| 7 | `PI-103` | `638` | `0.9302` | `0.2645` | `PI3Kalpha` | `PI3Kalpha, DAPK3, CLK4, PIM3, HIPK2` |
| 8 | `Belinostat` | `627` | `0.9276` | `0.2318` | `HDAC1` | `HDAC1` |
| 9 | `OSI-027` | `642` | `0.9259` | `0.2731` | `MTORC1` | `MTORC1, MTORC2` |
| 10 | `ObatoclaxMesylate` | `617` | `0.9124` | `0.2291` | `BCL2` | `BCL2, BCL-XL, BCL-W, MCL1` |
| 11 | `5Z-7-Oxozeaenol` | `621` | `0.8795` | `0.1801` | `TAK1` | `TAK1` |
| 12 | `SNX-2112` | `643` | `0.8510` | `0.2493` | `HSP90` | `HSP90` |

## Regime Summary Tables (`12` Fresh Held-Out Drugs, `is_control == false`)

### Out-of-Lineage GroupKFold (PRIMARY)

| Arm | Med Cov (Mean) | Tag (`18-2`/`19-2`) | Med Winkler (Mean) | Med `W/Marg` (`21-4`) | Med Worst-Macro Cov | Med Max-Macro Gap | Hem / Epi / Mes Med Cov |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `M0_NoModel_Marginal` | `0.8901` (`0.8882`) | **`under-cover`** | `0.9122` (`0.9166`) | `1.0000` | `0.6768` | `0.2232` | `0.677` / `0.923` / `0.908` |
| `M1_SplitConformal_Ridge` | `0.9048` (`0.9045`) | **`INTERIOR`** | `0.9786` (`0.9978`) | `0.9951` | `0.8672` | `0.0487` | `0.898` / `0.919` / `0.899` |
| `M2_CQR_QuantileGBR` | `0.9035` (`0.9054`) | **`INTERIOR`** | `0.8919` (`0.8824`) | `0.9585` | `0.8419` | `0.0581` | `0.852` / `0.924` / `0.895` |
| `M11a_Online_ACI_CQR_g002` | `0.9011` (`0.9045`) | **`INTERIOR`** | `0.8787` (`0.8661`) | `0.9457` | `0.8636` | `0.0480` | `0.864` / `0.922` / `0.882` |
| `M12_Studentized_Ridge_Split` | `0.9014` (`0.9031`) | **`INTERIOR`** | `0.9852` (`0.9783`) | `0.9956` | `0.8505` | `0.0674` | `0.899` / `0.915` / `0.896` |
| `M14_CalibBlend_CQR_LinearGBR` | `0.9054` (`0.9042`) | **`INTERIOR`** | `0.8767` (`0.8691`) | `0.9575` | `0.8341` | `0.0685` | `0.849` / `0.927` / `0.903` |
| `M19_SuperLineage_Mondrian_CQR` | `0.9212` (`0.9162`) | **`INTERIOR`** | `0.9099` (`0.8754`) | `0.9698` | `0.9014` | `0.0485` | `0.920` / `0.916` / `0.917` |
| `M22_SuperLineage_CalibBlend_CQR` | `0.9234` (`0.9154`) | **`INTERIOR`** | `0.8551` (`0.8581`) | `0.9699` | `0.9063` | `0.0434` | `0.909` / `0.919` / `0.921` |

### Within-Distribution StratifiedKFold (SECONDARY)

| Arm | Med Cov (Mean) | Tag (`18-2`/`19-2`) | Med Winkler (Mean) | Med `W/Marg` (`21-4`) | Med Worst-Macro Cov | Med Max-Macro Gap | Hem / Epi / Mes Med Cov |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `M0_NoModel_Marginal` | `0.8975` (`0.8968`) | **`under-cover`** | `0.9015` (`0.8946`) | `1.0000` | `0.7336` | `0.1664` | `0.734` / `0.932` / `0.908` |
| `M1_SplitConformal_Ridge` | `0.9019` (`0.9039`) | **`INTERIOR`** | `0.9357` (`0.9313`) | `0.9306` | `0.8641` | `0.0380` | `0.896` / `0.911` / `0.877` |
| `M2_CQR_QuantileGBR` | `0.9068` (`0.9045`) | **`INTERIOR`** | `0.8491` (`0.8528`) | `0.9192` | `0.8467` | `0.0559` | `0.872` / `0.920` / `0.913` |
| `M11a_Online_ACI_CQR_g002` | `0.9033` (`0.9029`) | **`INTERIOR`** | `0.8598` (`0.8565`) | `0.9234` | `0.8502` | `0.0498` | `0.878` / `0.916` / `0.886` |
| `M12_Studentized_Ridge_Split` | `0.9028` (`0.9032`) | **`INTERIOR`** | `0.8927` (`0.9087`) | `0.9185` | `0.8750` | `0.0411` | `0.915` / `0.903` / `0.886` |
| `M14_CalibBlend_CQR_LinearGBR` | `0.9088` (`0.9083`) | **`INTERIOR`** | `0.8426` (`0.8345`) | `0.9374` | `0.8636` | `0.0456` | `0.874` / `0.920` / `0.889` |
| `M19_SuperLineage_Mondrian_CQR` | `0.9222` (`0.9236`) | **`INTERIOR`** | `0.8750` (`0.8642`) | `0.9729` | `0.9050` | `0.0715` | `0.964` / `0.912` / `0.944` |
| `M22_SuperLineage_CalibBlend_CQR` | `0.9210` (`0.9240`) | **`INTERIOR`** | `0.8533` (`0.8461`) | `0.9767` | `0.9080` | `0.0675` | `0.959` / `0.908` / `0.940` |

## Head-to-Head Paired Wilcoxon + BH-FDR Contrasts (`12` Fresh Drugs, Out-of-Lineage PRIMARY)

| Contrast | Metric (`dir`) | Cand Med vs Comp Med | Mean Δ (Med Δ) | Wins / Losses+Ties (`19-3` disagree?) | Worst Drug (Δ) | Exact Wilcoxon `p` (`q_BH`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M22_SuperLineage_CalibBlend_CQR` vs `M2_CQR_QuantileGBR` | `winkler_score` (`lower`) | `0.8551` (`W/M=0.9699`) vs `0.8919` (`W/M=0.9585`) | `-0.02427` (`-0.01540`) | `10/12` / `2/12` (no) | `Gemcitabine` (`+0.0068`) | `0.01221` (`q=0.07292`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M2_CQR_QuantileGBR` | `width_to_marginal_ratio` (`lower`) | `0.9699` (`W/M=0.9699`) vs `0.9585` (`W/M=0.9585`) | `+0.01248` (`+0.02382`) | `1/12` / `11/12` (no) | `Thapsigargin` (`+0.0493`) | `0.03418` (`q=0.09115`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M2_CQR_QuantileGBR` | `worst_macro_group_cov` (`higher`) | `0.9063` (`W/M=0.9699`) vs `0.8419` (`W/M=0.9585`) | `+0.05355` (`+0.04578`) | `11/12` / `1/12` (no) | `Daporinad` (`-0.1285`) | `0.02100` (`q=0.08398`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M2_CQR_QuantileGBR` | `max_macro_group_gap` (`lower`) | `0.0434` (`W/M=0.9699`) vs `0.0581` (`W/M=0.9585`) | `-0.02769` (`-0.02408`) | `8/12` / `4/12` (no) | `Daporinad` (`+0.0970`) | `0.20361` (`q=0.31027`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M14_CalibBlend_CQR_LinearGBR` | `winkler_score` (`lower`) | `0.8551` (`W/M=0.9699`) vs `0.8767` (`W/M=0.9575`) | `-0.01104` (`+0.00255`) | `4/12` / `8/12` (YES) | `Belinostat` (`+0.0159`) | `0.96973` (`q=1.00000`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M14_CalibBlend_CQR_LinearGBR` | `width_to_marginal_ratio` (`lower`) | `0.9699` (`W/M=0.9699`) vs `0.9575` (`W/M=0.9575`) | `+0.00580` (`+0.01617`) | `2/12` / `10/12` (no) | `Thapsigargin` (`+0.0456`) | `0.04248` (`q=0.10457`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M14_CalibBlend_CQR_LinearGBR` | `worst_macro_group_cov` (`higher`) | `0.9063` (`W/M=0.9699`) vs `0.8341` (`W/M=0.9575`) | `+0.06820` (`+0.05030`) | `11/12` / `1/12` (no) | `ObatoclaxMesylate` (`-0.0161`) | `0.00146` (`q=0.01172`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M14_CalibBlend_CQR_LinearGBR` | `max_macro_group_gap` (`lower`) | `0.0434` (`W/M=0.9699`) vs `0.0685` (`W/M=0.9575`) | `-0.04240` (`-0.02402`) | `9/12` / `3/12` (no) | `THZ-2-102-1` (`+0.0485`) | `0.05225` (`q=0.11942`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M19_SuperLineage_Mondrian_CQR` | `winkler_score` (`lower`) | `0.8551` (`W/M=0.9699`) vs `0.9099` (`W/M=0.9698`) | `-0.01732` (`-0.01524`) | `11/12` / `1/12` (no) | `5Z-7-Oxozeaenol` (`+0.0294`) | `0.01611` (`q=0.07366`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M19_SuperLineage_Mondrian_CQR` | `width_to_marginal_ratio` (`lower`) | `0.9699` (`W/M=0.9699`) vs `0.9698` (`W/M=0.9698`) | `-0.00271` (`+0.00222`) | `5/12` / `7/12` (YES) | `5Z-7-Oxozeaenol` (`+0.0259`) | `0.79102` (`q=1.00000`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M19_SuperLineage_Mondrian_CQR` | `worst_macro_group_cov` (`higher`) | `0.9063` (`W/M=0.9699`) vs `0.9014` (`W/M=0.9698`) | `-0.00930` (`+0.00000`) | `5/12` / `7/12` (no) | `Daporinad` (`-0.1347`) | `0.92188` (`q=1.00000`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M19_SuperLineage_Mondrian_CQR` | `max_macro_group_gap` (`lower`) | `0.0434` (`W/M=0.9699`) vs `0.0485` (`W/M=0.9698`) | `+0.00585` (`-0.00331`) | `6/12` / `6/12` (no) | `THZ-2-102-1` (`+0.0707`) | `1.00000` (`q=1.00000`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M1_SplitConformal_Ridge` | `winkler_score` (`lower`) | `0.8551` (`W/M=0.9699`) vs `0.9786` (`W/M=0.9951`) | `-0.13968` (`-0.10256`) | `12/12` / `0/12` (no) | `OSI-027` (`-0.0323`) | `0.00049` (`q=0.00781`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M1_SplitConformal_Ridge` | `width_to_marginal_ratio` (`lower`) | `0.9699` (`W/M=0.9699`) vs `0.9951` (`W/M=0.9951`) | `-0.04497` (`-0.03270`) | `7/12` / `5/12` (no) | `Belinostat` (`+0.0466`) | `0.17627` (`q=0.31027`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M1_SplitConformal_Ridge` | `worst_macro_group_cov` (`higher`) | `0.9063` (`W/M=0.9699`) vs `0.8672` (`W/M=0.9951`) | `+0.06339` (`+0.02676`) | `10/12` / `2/12` (no) | `Daporinad` (`-0.0928`) | `0.03418` (`q=0.09115`) |
| `M22_SuperLineage_CalibBlend_CQR` vs `M1_SplitConformal_Ridge` | `max_macro_group_gap` (`lower`) | `0.0434` (`W/M=0.9699`) vs `0.0487` (`W/M=0.9951`) | `-0.03921` (`+0.00058`) | `5/12` / `7/12` (YES) | `Daporinad` (`+0.0928`) | `0.83105` (`q=1.00000`) |
| `M14_CalibBlend_CQR_LinearGBR` vs `M2_CQR_QuantileGBR` | `winkler_score` (`lower`) | `0.8767` (`W/M=0.9575`) vs `0.8919` (`W/M=0.9585`) | `-0.01323` (`-0.01208`) | `10/12` / `2/12` (no) | `5Z-7-Oxozeaenol` (`+0.0394`) | `0.07715` (`q=0.15430`) |
| `M14_CalibBlend_CQR_LinearGBR` vs `M2_CQR_QuantileGBR` | `width_to_marginal_ratio` (`lower`) | `0.9575` (`W/M=0.9575`) vs `0.9585` (`W/M=0.9585`) | `+0.00668` (`+0.00586`) | `4/12` / `8/12` (no) | `ObatoclaxMesylate` (`+0.0325`) | `0.20361` (`q=0.31027`) |
| `M14_CalibBlend_CQR_LinearGBR` vs `M2_CQR_QuantileGBR` | `worst_macro_group_cov` (`higher`) | `0.8341` (`W/M=0.9575`) vs `0.8419` (`W/M=0.9585`) | `-0.01465` (`+0.00894`) | `6/12` / `6/12` (no) | `Daporinad` (`-0.1483`) | `0.92188` (`q=1.00000`) |
| `M14_CalibBlend_CQR_LinearGBR` vs `M2_CQR_QuantileGBR` | `max_macro_group_gap` (`lower`) | `0.0685` (`W/M=0.9575`) vs `0.0581` (`W/M=0.9585`) | `+0.01471` (`+0.00000`) | `5/12` / `7/12` (no) | `SNX-2112` (`+0.1313`) | `1.00000` (`q=1.00000`) |
| `M19_SuperLineage_Mondrian_CQR` vs `M2_CQR_QuantileGBR` | `winkler_score` (`lower`) | `0.9099` (`W/M=0.9698`) vs `0.8919` (`W/M=0.9585`) | `-0.00694` (`+0.00715`) | `4/12` / `8/12` (YES) | `ObatoclaxMesylate` (`+0.0293`) | `0.73340` (`q=1.00000`) |
| `M19_SuperLineage_Mondrian_CQR` vs `M2_CQR_QuantileGBR` | `width_to_marginal_ratio` (`lower`) | `0.9698` (`W/M=0.9698`) vs `0.9585` (`W/M=0.9585`) | `+0.01519` (`+0.02646`) | `1/12` / `11/12` (no) | `Belinostat` (`+0.0617`) | `0.03418` (`q=0.09115`) |
| `M19_SuperLineage_Mondrian_CQR` vs `M2_CQR_QuantileGBR` | `worst_macro_group_cov` (`higher`) | `0.9014` (`W/M=0.9698`) vs `0.8419` (`W/M=0.9585`) | `+0.06285` (`+0.03490`) | `12/12` / `0/12` (no) | `ObatoclaxMesylate` (`+0.0035`) | `0.00049` (`q=0.00781`) |
| `M19_SuperLineage_Mondrian_CQR` vs `M2_CQR_QuantileGBR` | `max_macro_group_gap` (`lower`) | `0.0485` (`W/M=0.9698`) vs `0.0581` (`W/M=0.9585`) | `-0.03353` (`-0.02004`) | `9/12` / `3/12` (no) | `Daporinad` (`+0.0346`) | `0.06396` (`q=0.13646`) |
| `M11a_Online_ACI_CQR_g002` vs `M2_CQR_QuantileGBR` | `winkler_score` (`lower`) | `0.8787` (`W/M=0.9457`) vs `0.8919` (`W/M=0.9585`) | `-0.01629` (`-0.00073`) | `8/12` / `4/12` (no) | `Thapsigargin` (`+0.0082`) | `0.20361` (`q=0.31027`) |
| `M11a_Online_ACI_CQR_g002` vs `M2_CQR_QuantileGBR` | `width_to_marginal_ratio` (`lower`) | `0.9457` (`W/M=0.9457`) vs `0.9585` (`W/M=0.9585`) | `-0.00854` (`+0.00119`) | `6/12` / `6/12` (no) | `GSK1070916` (`+0.0438`) | `0.67725` (`q=0.98508`) |
| `M11a_Online_ACI_CQR_g002` vs `M2_CQR_QuantileGBR` | `worst_macro_group_cov` (`higher`) | `0.8636` (`W/M=0.9457`) vs `0.8419` (`W/M=0.9585`) | `+0.02353` (`+0.01005`) | `8/12` / `4/12` (no) | `Daporinad` (`-0.0268`) | `0.10547` (`q=0.19853`) |
| `M11a_Online_ACI_CQR_g002` vs `M2_CQR_QuantileGBR` | `max_macro_group_gap` (`lower`) | `0.0480` (`W/M=0.9457`) vs `0.0581` (`W/M=0.9585`) | `-0.02808` (`-0.01515`) | `9/12` / `3/12` (no) | `ObatoclaxMesylate` (`+0.0104`) | `0.01367` (`q=0.07292`) |
| `M12_Studentized_Ridge_Split` vs `M2_CQR_QuantileGBR` | `winkler_score` (`lower`) | `0.9852` (`W/M=0.9956`) vs `0.8919` (`W/M=0.9585`) | `+0.09593` (`+0.08041`) | `1/12` / `11/12` (no) | `Daporinad` (`+0.2425`) | `0.00098` (`q=0.01042`) |
| `M12_Studentized_Ridge_Split` vs `M2_CQR_QuantileGBR` | `width_to_marginal_ratio` (`lower`) | `0.9956` (`W/M=0.9956`) vs `0.9585` (`W/M=0.9585`) | `+0.03576` (`+0.04663`) | `3/12` / `9/12` (no) | `Thapsigargin` (`+0.1143`) | `0.03418` (`q=0.09115`) |
| `M12_Studentized_Ridge_Split` vs `M2_CQR_QuantileGBR` | `worst_macro_group_cov` (`higher`) | `0.8505` (`W/M=0.9956`) vs `0.8419` (`W/M=0.9585`) | `+0.00751` (`+0.02020`) | `6/12` / `6/12` (no) | `Daporinad` (`-0.0804`) | `0.76465` (`q=1.00000`) |
| `M12_Studentized_Ridge_Split` vs `M2_CQR_QuantileGBR` | `max_macro_group_gap` (`lower`) | `0.0674` (`W/M=0.9956`) vs `0.0581` (`W/M=0.9585`) | `-0.00205` (`+0.00869`) | `5/12` / `7/12` (YES) | `GSK1070916` (`+0.0521`) | `0.96582` (`q=1.00000`) |

## Per-Drug Out-of-Lineage Breakdown (`12` Fresh Drugs + `2` Shuffled Controls)

| Task (`is_control`) | `n` | Ridge `R²` | `M2` Cov / Wink / `W/M` / WorstM | `M14` Cov / Wink / `W/M` / WorstM | `M19` Cov / Wink / `W/M` / WorstM | `M22` Cov / Wink / `W/M` / WorstM |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| `THZ-2-102-1` (`false`) | `636` | `+0.269` | `0.895`/`0.952`/`0.901`/`0.859` | `0.914`/`0.928`/`0.924`/`0.859` | `0.909`/`0.947`/`0.914`/`0.897` | `0.925`/`0.929`/`0.930`/`0.910` |
| `Daporinad` (`false`) | `610` | `+0.255` | `0.916`/`0.955`/`0.969`/`0.911` | `0.903`/`0.950`/`0.980`/`0.762` | `0.925`/`0.963`/`0.978`/`0.917` | `0.892`/`0.951`/`0.978`/`0.782` |
| `Gemcitabine` (`false`) | `616` | `+0.022` | `0.890`/`0.943`/`0.987`/`0.845` | `0.906`/`0.940`/`1.001`/`0.866` | `0.912`/`0.951`/`1.012`/`0.877` | `0.925`/`0.950`/`1.016`/`0.904` |
| `GSK1070916` (`false`) | `629` | `+0.101` | `0.898`/`0.805`/`0.627`/`0.698` | `0.892`/`0.786`/`0.631`/`0.698` | `0.921`/`0.723`/`0.675`/`0.906` | `0.924`/`0.704`/`0.658`/`0.875` |
| `Bleomycin` (`false`) | `617` | `-0.008` | `0.924`/`0.935`/`1.017`/`0.898` | `0.925`/`0.930`/`1.024`/`0.916` | `0.934`/`0.937`/`1.028`/`0.923` | `0.925`/`0.934`/`1.038`/`0.921` |
| `Thapsigargin` (`false`) | `612` | `-0.022` | `0.897`/`0.918`/`1.011`/`0.887` | `0.894`/`0.913`/`1.015`/`0.866` | `0.923`/`0.925`/`1.056`/`0.915` | `0.923`/`0.920`/`1.061`/`0.915` |
| `PI-103` (`false`) | `638` | `+0.172` | `0.908`/`0.828`/`0.899`/`0.747` | `0.908`/`0.795`/`0.892`/`0.768` | `0.931`/`0.814`/`0.928`/`0.924` | `0.928`/`0.780`/`0.913`/`0.909` |
| `Belinostat` (`false`) | `627` | `+0.178` | `0.896`/`0.903`/`0.948`/`0.788` | `0.904`/`0.832`/`0.935`/`0.828` | `0.922`/`0.910`/`1.010`/`0.875` | `0.919`/`0.848`/`0.975`/`0.909` |
| `OSI-027` (`false`) | `642` | `+0.234` | `0.914`/`0.847`/`0.928`/`0.820` | `0.905`/`0.825`/`0.908`/`0.840` | `0.928`/`0.857`/`0.962`/`0.910` | `0.925`/`0.834`/`0.937`/`0.914` |
| `ObatoclaxMesylate` (`false`) | `617` | `-0.023` | `0.900`/`0.881`/`0.987`/`0.878` | `0.908`/`0.858`/`1.019`/`0.901` | `0.891`/`0.910`/`1.020`/`0.882` | `0.909`/`0.862`/`1.026`/`0.885` |
| `5Z-7-Oxozeaenol` (`false`) | `621` | `+0.041` | `0.916`/`0.856`/`1.087`/`0.768` | `0.910`/`0.895`/`1.113`/`0.750` | `0.882`/`0.791`/`0.939`/`0.786` | `0.886`/`0.821`/`0.965`/`0.777` |
| `SNX-2112` (`false`) | `643` | `+0.200` | `0.911`/`0.766`/`0.927`/`0.838` | `0.882`/`0.778`/`0.926`/`0.707` | `0.916`/`0.776`/`0.951`/`0.879` | `0.904`/`0.764`/`0.943`/`0.879` |
| `THZ-2-102-1_SHUFFLED_CTRL` (`true`) | `636` | `+0.007` | `0.910`/`0.998`/`0.979`/`0.657` | `0.899`/`0.977`/`1.004`/`0.687` | `0.940`/`1.003`/`1.011`/`0.808` | `0.932`/`0.977`/`1.012`/`0.808` |
| `Daporinad_SHUFFLED_CTRL` (`true`) | `610` | `-0.046` | `0.882`/`0.984`/`1.002`/`0.713` | `0.889`/`0.973`/`1.005`/`0.683` | `0.897`/`0.987`/`1.008`/`0.772` | `0.902`/`0.977`/`1.008`/`0.752` |

## Part B1 — Falsifiable Empirical Checks & Part B2 — Non-Falsifiable Algebraic/SMT Checks

- **Part B1 Falsifiable Empirical Checks:** `5/5` passed:
  - `[PASS]` `B1_1_zero_overlap_with_all_24_prior_ccle_drugs` — 0/12 overlap with dev-10 and all 24 prior CCLE ML/conformal drugs across D107-D147 (+ canonical twins); outer GroupKFold lineage overlap = 0
  - `[PASS]` `B1_2_shuffled_controls_uninformative` — Shuffled controls (THZ-2-102-1_SHUFFLED_CTRL, Daporinad_SHUFFLED_CTRL): Ridge R²=[0.0072, -0.0458], M22 W/Marg=[1.0115, 1.008]
  - `[PASS]` `B1_3_m22_zero_leak_and_mondrian_fallback_accounting` — M22 & M19 share identical Mondrian n_cal_g < 15 fallback counts (OOL=43, WD=0); inner-OOF blend weights chosen strictly on X_fit
  - `[PASS]` `B1_4_live_pagination_and_common_lines_integrity` — SAMPLE=40978 rows, PATIENT=5506 rows (truncated=False), common_lines=688
  - `[PASS]` `B1_5_exact_determinism_rerun_drug0` — Rerun on THZ-2-102-1 (out_of_lineage) across all 8 arms: max_abs_diff = 0.00e+00
- **Part B2 Non-Falsifiable Algebraic & SMT Checks (`counted_in_falsifiable_tally = False`):** `8/8` verified (SymPy + Z3; excluded from empirical falsifiable tally):
  - `[PASS]` `B2_1_sympy_convex_blend_width_nonneg` (`sympy`): `For w in [0,1] and hi_k = lo_k + d_k (d_k >= 0), hi_blend - lo_blend == w*d1 + (1-w)*d2 >= 0`
  - `[PASS]` `B2_2_z3_convex_blend_width_sandwich` (`z3`): `For w in [0,1] and 0 <= w1 <= w2, w1 <= w*w1 + (1-w)*w2 <= w2`
  - `[PASS]` `B2_3_z3_winkler_ge_width` (`z3`): `Winkler(y, lo, hi; alpha) >= hi - lo >= 0 for all lo <= hi and alpha in (0, 1)`
  - `[PASS]` `B2_4_z3_mondrian_stratum_coverage_bound` (`z3`): `For n_g >= 15 and k_g = ceil((n_g+1)*(1-alpha)), finite-sample stratum bound k_g/(n_g+1) >= 1 - alpha`
  - `[PASS]` `B2_5_z3_cqr_inflation_monotonicity` (`z3`): `q1 <= q2 implies [lo - q1, hi + q1] subset [lo - q2, hi + q2]`
  - `[PASS]` `B2_6_z3_coverage_regime_partition` (`z3`): `under-cover (<0.90), INTERIOR ([0.90,0.94]), over-cover (>0.94) form an exact partition of [0,1]`
  - `[PASS]` `B2_7_z3_width_to_marginal_iff` (`z3`): `For marg_width > 0, W/Marg < 1 iff mean_width < marg_width`
  - `[PASS]` `B2_8_sympy_online_aci_step_identity` (`sympy`): `ACI step equals +gamma*alpha on coverage hit and -gamma*(1-alpha) on coverage miss`

## Opposite findings

- **Honest assessment of `M22_SuperLineage_CalibBlend_CQR` vs `M2`, `M14`, and `M19` on unseen drugs:** Any contrast above with `q_BH >= 0.05` is NOT statistically distinguishable at the 5% FDR level across `n = 12` drugs (exact two-sided Wilcoxon floor for `12` pairs is `2 / 2^12 = 0.000488`, adjusted across `32` tests per regime). Specifically, `M22_SuperLineage_CalibBlend_CQR` inherits Mondrian calibration variance in smaller macro-strata (notably `Hematologic_Lymphoid` and `Solid_Mesenchymal_Neural`), which can widen intervals relative to global `M14` (`M22_SuperLineage_CalibBlend_CQR W/Marg = 0.9699` vs `M14 W/Marg = 0.9575`) and trade off Winkler efficiency for worst-stratum coverage.
- **Asymmetric online regime caveat (`M11a_Online_ACI_CQR_g002`):** `M11a` relies on immediate sequential ground-truth feedback `y_t` after every prediction and exhibits ordering variation across `20` lineage permutations; it cannot be deployed as a drop-in static batch conformal predictor.
- **Feature matrix fixed to pre-declared 31-gene panel:** The `31` pathway/context features were kept identical to `D147` (`28` pathway genes + `3` axes) rather than re-selected for the `12` fresh drugs; for drugs whose targets lie outside that panel (e.g., `Thapsigargin` SERCA, `Bleomycin` dsDNA break), predictive signal (`Ridge R²`) is modest and intervals remain closer to the no-model marginal band (`W/Marg` closer to `1.0`).

## Exploratory

- Pure exploratory conformal uncertainty quantification benchmark on public cBioPortal cell-line pharmacogenomics (`ccle_broad_2019`). Zero medical, clinical, therapeutic, or safety claims; zero NHANES access; all outputs `not human-checked`.

## Files opened

- `results/ext_d107_ccle_multiaxis_ml_conformal.json`
- `results/ext_d111_ccle_2gene_interactions_ml_conformal_summary.psv`
- `results/ext_d115_ccle_dedup_classes_actb20k_ml_summary.psv`
- `results/ext_d119_ccle_canonical_classes_conformal_ml_summary.psv`
- `results/ext_d123_ccle_cqr_weighted_conformal_efficiency_summary.psv`
- `results/ext_d127_ccle_localized_mondrian_lowdim_wcp_conformal_summary.psv`
- `results/ext_d131_ccle_aci_calib_jackknife_conformal_gpucb_summary.psv`
- `results/ext_d135_ccle_studentized_cqr_matern_gpucb_summary.psv`
- `results/ext_d139_ccle_sparse_cqr_qrf_gpucb_ablation_summary.psv`
- `results/ext_d143_ccle_crc_selective_huber_cqr_summary.psv`
- `results/ext_d147_ccle_lineage_conditional_conformal.json`
- `results/ext_d147_ccle_lineage_conditional_conformal_facts.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-07.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-08.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-09.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-10.md`
- `sim/ext_pr_check.py`
- `sim/writer_selfcheck.py`

## Search record

- Live cBioPortal REST API (`https://www.cbioportal.org/api`, `User-Agent: Python-urllib/3.11`): `/studies/ccle_broad_2019/clinical-data?clinicalDataType={SAMPLE,PATIENT}&pageSize=10000&pageNumber=*`, `/genes/fetch?geneIdType=HUGO_GENE_SYMBOL`, `/molecular-profiles/ccle_broad_2019_rna_seq_mrna/molecular-data/fetch`, `/generic-assay-meta/ccle_broad_2019_CCLE_drug_treatment_AUC`, and `/generic_assay_data/ccle_broad_2019_CCLE_drug_treatment_AUC/fetch`.
- Audited all prior CCLE conformal/ML drug lists on `origin/main` (`1714e351f5ed8e9c1e56b57890c645bd612fdcad`) across `D01`–`D149` (`D107`–`D147`) and read `REV-2026-12-06-01` from off-main `origin/feedback/REV-2026-12-06-01` (not listed under `Files opened` because it is not on `origin/main`).

## Corrections after review

*Added by the review session (a language model, Claude), round REV-2026-12-06-02. Not human-checked.*

- **`23-3` answered: the first conformal package scored on drugs no earlier package used.** I found none of the `12` drugs in any merged CCLE PSV.
- **Recomputed exactly** from the PSV (`is_control == false`, out-of-lineage, against `M2_CQR_QuantileGBR`, median Winkler `0.8919`, coverage `0.9035`, `W/Marg` `0.9585`):
  - `M14_CalibBlend_CQR_LinearGBR`: `10/12` wins, mean delta `-0.01323`;
  - `M22_SuperLineage_CalibBlend_CQR`: `10/12`, `-0.02427`, coverage `0.9234`;
  - `M19_SuperLineage_Mondrian_CQR`: `4/12`, `-0.00694`.
- **Reading note.** The pre-committed `M14` held up on fresh drugs: `10/12` wins, though `q_BH = 0.154`. The new arm `M22` has `q_BH = 0.073`, above `0.05`. It covers more (`0.923` against `0.904`) and is slightly wider relative to the no-model band (`0.970` against `0.959`), so its Winkler gain is partly a coverage gain.
- Live values: `ccle_broad_2019` clinical rows `40978` and `5506`, unchanged since REV-2026-12-05-09. The script (sha256 verified) only reads from `www.cbioportal.org`.
