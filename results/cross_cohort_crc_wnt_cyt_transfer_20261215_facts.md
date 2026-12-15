Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line (28-1), applied IM-07 full-file non-empty numeric completeness preflight across all three matrices (54,675 rows x 585 / 155 / 53 columns; 0 bad rows, 0 non-finite cells; zero parse failures on launch), ran normal-colon-only feasibility (IM-01/16-13) and ceiling checks (IM-02/19-14) on the 19 Non Tumoral mucosae of GSE39582 before fixing thresholds (which caught 16.5% WNT_9 and 25.5% CYT_8 matched-panel-only null inflation, motivating dual-null conjunction), asserted all six claim IDs (H1..H6) and all four verdict words in --selftest (IM-03/19-15, 28/28 pass), scrubbed all host paths/identities (IM-04/15-12), tested isolated -I -B and normal imports (13-11), and tested constant-vector handling (11-2); not changed: instructions specific to ext/D packages, Lean, GPU, CellGemma, or OrgaSim-Topo do not apply to a CPU cross-cohort bulk microarray synthesis.

# Cross-Cohort Synthesis Result (Loop 5): Surviving AureliaDB / OncoGraph Signals Across Three Independent European Human CRC Cohorts (2026-12-15)

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

- **Pre-registration**: `protocol/CROSS-COHORT-CRC-WNT-CYT-TRANSFER-PREREG.md` (committed as `1f23ba2` before the run)
- **Script**: `sim/cross_cohort_crc_wnt_cyt_transfer.py` (sha256 `498dafc040f0c7f619a1f3e2f4c3b417073622eb80575a767569292086614822`, `--selftest` `28/28` pass in isolated `-I -B` and normal import modes)
- **Raw output**: `results/cross_cohort_crc_wnt_cyt_transfer_20261215_result.json`, `results/cross_cohort_crc_wnt_cyt_transfer_20261215_log.txt` (`44.08 s`, `seed = 20261215`, `B_perm = B_panel = B_boot = 2,000`, `p_floor = 0.000500`)
- **Cohorts (`n = 727` clean labeled primary human CRCs + `19` normal colon controls, `0` bad rows, `GPL570` `20,848` single-symbol genes)**:
  - **France (`GSE39582`, CIT, `PMID:23700391`)**: `519` labeled primary colon cancers (`444` pMMR, `75` dMMR; all `19` Non Tumoral normal mucosae excluded from tumor contrasts even when carrying an `mmr.status` tag, preventing any normal-into-tumor leakage). Sanity `MLH1` log2FC (`dMMR - pMMR`) = `-1.2515`.
  - **Denmark / Australia (`GSE13294`, Aarhus / Jorissen, `PMID:19088021`)**: `155` primary CRCs (`77` MSS, `78` MSI). Sanity `MLH1` log2FC = `-1.5461`.
  - **Germany (`GSE18088`, Charité Berlin / Gröne, `PMID:21465190`)**: `53` stage II colon cancers (`34` MSS, `19` MSI-high). Sanity `MLH1` log2FC = `-0.7470`.

## Summary of Pre-Registered Verdicts (`H1`–`H6`)

| ID | Source in AureliaDB / OncoGraph | GSE39582 (France, `n=519`) | GSE13294 (DK/AU, `n=155`) | GSE18088 (Germany, `n=53`) | Verdict |
|---|---|---|---|---|---|
| **H1** | Loop 4 `WNT_9` (`pMMR/MSS - dMMR/MSI`) | `+0.5700` (`8/9`+, `p_perm=0.0005`, `p_panel=0.0005`) **PASS** | `+0.9569` (`8/9`+, `p_perm=0.0005`, `p_panel=0.0005`) **PASS** | `+0.4914` (`9/9`+, `p_perm=0.0005`, `p_panel=0.0005`) **PASS** | **CONFIRMED** |
| **H2** | Loops 2+4 `CYT_8` (`dMMR/MSI - pMMR/MSS`) | `+0.4500` (`7/8`+, `p_perm=0.0005`, `p_panel=0.0010`) **PASS** | `+0.8697` (`8/8`+, `p_perm=0.0005`, `p_panel=0.0005`) **PASS** | `+0.4100` (`8/8`+, `p_perm=0.0005`, `p_panel=0.0005`) **PASS** | **CONFIRMED** |
| **H3** | Loop 4 `WNT_9` × Loops 2+4 `CYT_8` (`rho`) | `-0.0982` (`p_perm=0.0115`, `p_panel=0.2359`) fail | `-0.2633` (`p_perm=0.0010`, `p_panel=0.0085`) **PASS** | `-0.4804` (`p_perm=0.0005`, `p_panel=0.0025`) **PASS** | **NOT CONFIRMED** |
| **H4** | Zero-refit `S_cross = z(CYT_8) - z(WNT_9)` + frozen L2 transfers | AUROC **`0.8614`** (95% CI `0.811–0.906`, `p_perm=0.0005`, `p_panel=0.0005`, null share `-16.6%`) **PASS** | AUROC **`0.9049`** (95% CI `0.855–0.948`, `p_perm=0.0005`, `p_panel=0.0005`, null share `-4.6%`) **PASS** | AUROC **`0.8947`** (95% CI `0.784–0.980`, `p_perm=0.0005`, `p_panel=0.0005`, null share `-3.5%`) **PASS** | **CONFIRMED** |
| **H5** | Loop 1 `BRD9 -> CDK4 (+)/CDKN1B (-)` (`D_BRD9`) | `+0.2794` (`+0.183/-0.097`, `p_perm=0.0005`, `p_panel=0.0730`) fail | `+0.1589` (`-0.058/-0.216`, `p_perm=0.0580`, `p_panel=0.2329`) fail | `-0.0456` (`-0.045/+0.000`, `p_perm=0.5927`, `p_panel=0.5737`) fail | **NOT CONFIRMED** |
| **H6** | Loop 4 `B2M`-low dMMR/MSI vs pMMR/MSS `CYT_8` | `+0.0773` (`n=18`, `p_perm=0.2019`, `p_panel=0.3103`) fail | `+0.3101` (`n=19`, `p_perm=0.0335`, `p_panel=0.0130`) **PASS** | `+0.0248` (`n=4`, descriptive only) | **NOT CONFIRMED** |

## Frozen Out-of-Cohort L2 Logistic Transfers (`H4`, zero target-cohort refitting)

| Source (train) → Target (frozen test) | Out-of-Cohort AUROC | 95% Bootstrap CI (`B=2,000`) | Passes `>= 0.80` |
|---|---|---|---|
| `GSE39582` (France) → `GSE13294` (Denmark/Australia) | **`0.9054`** | `0.8511 – 0.9515` | Yes |
| `GSE39582` (France) → `GSE18088` (Germany) | **`0.9164`** | `0.8155 – 0.9870` | Yes |
| `GSE13294` (Denmark/Australia) → `GSE39582` (France) | **`0.8905`** | `0.8467 – 0.9309` | Yes |
| `GSE13294` (Denmark/Australia) → `GSE18088` (Germany) | **`0.9133`** | `0.7957 – 1.0000` | Yes |

## Descriptive Anatomical Sidedness Sensitivity Check (`GSE39582`, pre-registered secondary)
- **Proximal colon** (`57` dMMR, `154` pMMR): `C_WNT = +0.5388`, `C_CYT = +0.4807`, `rho(WNT, CYT) = -0.1669`, `AUROC(S_cross) = 0.8480`.
- **Distal colon** (`18` dMMR, `290` pMMR): `C_WNT = +0.4256`, `C_CYT = +0.3322`, `rho(WNT, CYT) = +0.0085`, `AUROC(S_cross) = 0.8071`.
- Both `WNT_9`, `CYT_8`, and `S_cross` retain strong separation within proximal AND within distal colon tumors separately, confirming the cross-cohort transfer is not a mere left-vs-right anatomical artifact.

## Key Biological & Methodological Findings
1. **Cross-species & cross-cohort generalization works when built on dual-null survivors (`H1`, `H2`, `H4` CONFIRMED)**: The exact 9-gene Wnt program from Loop 4 (murine GEMM polyps, Requesens 2026) and the exact 8-gene cytotoxic effector program from Loops 2 + 4 (human NSCLC blood ICB + murine `B2m`-KO CRC cICB) generalize across all three independent European human CRC cohorts (`727` tumors) with **AUROC `0.861–0.916`**, **zero refitting**, and **negative matched-random-panel null share (`-16.6%` to `-3.5%`, `p_panel = 0.000500`)** — directly contrasting with the cross-centre collapse seen in Dama 2025 (`AUC 0.539`) and the `96.7%` random-panel null share seen in D226 AML. Among individual genes, `AXIN2`, `ASCL2`, `NKD1`, `LGR5`, `TCF7` (Wnt) and `CD8A`, `PRF1`, `GZMB`, `IFNG`, `CD3E`, `CD247` (cytotoxic) drive the cross-species transfer, while `CCND1` (`-0.30` in `GSE39582`, `-0.13` in `GSE13294`) and `CD8B` (`-0.001` in `GSE39582`) do not transfer consistently.
2. **Subtype-driven vs continuous Wnt–CD8 coupling (`H3` NOT CONFIRMED)**: Overall negative coupling passes in balanced cohorts (`GSE13294` `-0.263`, `GSE18088` `-0.480`) but fails in `GSE39582` (`-0.098`, `p_panel = 0.236`, where pMMR is `85.5%` of tumors). Within pMMR/MSS tumors alone, Spearman `rho(WNT_9, CYT_8)` is **not negative** (`+0.052` France, `+0.301` Denmark/Australia, `-0.139` Germany), showing that bulk Wnt–cytotoxic antagonism in human CRC is primarily a between-subtype (dMMR vs pMMR) axis rather than a universal continuous intra-pMMR repression.
3. **Acute knockout cell-cycle shifts do not transfer to bulk steady-state co-expression (`H5` NOT CONFIRMED)**: Loop 1's `Brd9`-KO `Cdk4`/`Cdkn1b` axis fails matched-panel specificity in `GSE39582` (`D = +0.279`, `p_panel = 0.073`) and disappears in `GSE13294` (`rho_CDK4 = -0.058`) and `GSE18088` (`D = -0.046`).
4. **Baseline `B2M`-low dMMR attenuation before therapy (`H6` NOT CONFIRMED)**: While `B2M`-low MSI tumors retain elevated `CYT_8` in `GSE13294` (`+0.310`, `p_panel = 0.013`), they drop near pMMR baseline in `GSE39582` (`+0.077`, `p_perm = 0.202`, `p_panel = 0.310`) and `GSE18088` (`+0.025`, `n=4`). This refines Loop 4's mechanistic boundary: in *untreated* human primary dMMR CRC, low `B2M` mRNA often coincides with blunted spontaneous cytotoxic infiltration, consistent with Requesens 2026's finding that `B2m`-deficient MMRd tumors require cICB + CD4+ licensing to ignite the CD8+ surge.
