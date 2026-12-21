# Loop 13 Facts — Randomized Phase 2 Metastatic NSCLC Trial of Pembrolizumab ± Vorinostat (`GSE343570` / `NCT02638090`)

not human-checked
Writer: Antigravity (Gemini) | Date: 2026-12-20 | Script version: `1.0.0`
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
> **Feedback read:** REV-2026-12-14-07 — changed: 100% programmatic JSON-to-Markdown parity, patient-level deduplication (`P125` on-treatment averaged), exact paired sign-flip + 2,000 expression-decile-matched random-panel dual nulls, plain `CD274` baseline as null (`max(0.50, AUROC_CD274)`), same-anatomic-site sensitivity (`n = 17`), and library-complexity audit; not changed: zero-peeking single-run lock and IM-03 4-word verdicts.

Across `45` NSCLC patients (`67` biopsies; `21` paired) in `GSE343570` (`NCT02638090`), `2/10` claims are CONFIRMED, `8/10` NOT CONFIRMED, and `0/10` REFUTED. Vorinostat add-on interaction on `CYT_8`/`LICENSE_4` is `+0.307`/`+0.472` (paired `V2b`: `NOT CONFIRMED`).

## Provenance & Clinical Context
- **Frozen script:** `sim/nsclc_pembro_vorinostat_rct_replay.py` (SHA-256 `48d5ca561deb4fa960da4c2cdd06c7d85fdf271d60fbb397ab970d32aaeb04ce`).
- **Input matrix:** `GSE343570_batch01.rsem.count.txt.gz` (SHA-256 `086131c655d60546e3a307ace98eb249b6fc37ee4ae8f01811b9b859ae39655d`, match=`True`, `60627` rows × `67` libraries, `0` bad rows).
- **Cohort structure:** `45` unique patients (`21` paired Pre→On: `10` Arm A Pembrolizumab, `11` Arm B Pembrolizumab + Vorinostat; `17` same-anatomic-site pairs: `8` Arm A, `9` Arm B; `33` unique Pre-Tx, `33` unique On-Tx after averaging `P125`'s two Cycle-1 lung biopsies).
- **Background random-panel pool:** `18229` unique non-MT expressed genes (mean `log2(CPM+1) >= 0.5`) across `10` equal-count expression deciles; `2000` matched random panels per test; `10000` permutations / exact `2^10`/`2^11` sign-flips; `10000` bootstrap draws.
- **Trial clinical endpoints (`NCT02638090`, ClinicalTrials.gov API v2):** Arm A Pembrolizumab ORR `28%`, median PFS `4.5` mo (`2.1–9.3`); Arm B Pembrolizumab + Vorinostat ORR `41%`, median PFS `4.3` mo (`2.8–9.4`). Prior Phase I/Ib: Gray et al. *Clin. Cancer Res.* 2019 (`PMID:31409616`). Companion Zenodo (`2026-09`): `10.5281/zenodo.22944774`, `10.5281/zenodo.23048035`.
- **Verdict tally (`10` claims):** `2` CONFIRMED, `8` NOT CONFIRMED, `0` REFUTED, `0` INCONCLUSIVE. Runtime: `70.26 s`.

## Pre-Registered Verdicts (`V0`–`V6`)

| Claim | Verdict | Summary Rationale |
| :--- | :--- | :--- |
| `V0` | **CONFIRMED** | sha256_match=True, libs=67/67, pts=45 (paired=21: ArmA=10, ArmB=11; pre=33, on=33), panels_100pct=True, bad_rows=0. |
| `V1a` | **NOT CONFIRMED** | Pooled paired n=21: CYT_8 delta=+0.9783 (p_perm=0.0005, p_panel=0.0004998, samesite=+0.9545); LICENSE_4 delta=+0.3766 (p_perm=0.09699, p_panel=0.003498, samesite=+0.2037). |
| `V1b` | **CONFIRMED** | ISG_IFN_12 delta=+0.5306 (p_perm=0.0106, p_panel=0.0004998); MHCI_APM_6 delta=+0.3274 (p_perm=0.0427, p_panel=0.0004998); MHCII_6 delta=+0.6101 (p_perm=0.06409, p_panel=0.0004998). |
| `V2a` | **NOT CONFIRMED** | HDAC_PD_8 ArmB-ArmA interaction=+0.3058 (ArmB=+0.0235, ArmA=-0.2823, p_perm=0.1196, p_panel=0.5757). |
| `V2b` | **NOT CONFIRMED** | ArmB-ArmA immune/APM pos_hits=1/5, neg_hits=0/5; CYT_8=+0.3065 (p=0.557/0.16), LICENSE_4=+0.4715 (p=0.347/0.134), ISG_IFN_12=+0.4659 (p=0.234/0.045), MHCI_APM_6=+0.6292 (p=0.0258/0.0395), MHCII_6=+0.9247 (p=0.174/0.0005). |
| `V3` | **NOT CONFIRMED** | CTA_DEMETH_8 ArmB delta=-0.2023 (p_perm=0.4082, p_panel=0.05897); ArmB-ArmA interaction=-0.0566 (p_perm=0.9429, p_panel=0.936). |
| `V4a` | **NOT CONFIRMED** | response_pre_pr (15 PR vs 18 SD+PD; CD274 AUROC=0.6704): CYT_8 AUROC=0.6074 (p_perm=0.301, p_panel=0.08146, delta_vs_max05_CD274=-0.0630 CI95 [-0.292593, 0.144444]); LICENSE_4 AUROC=0.6667 (p_perm=0.1137, p_panel=0.03098, delta_vs_max05_CD274=-0.0037 CI95 [-0.188889, 0.17037]). |
| `V4b` | **NOT CONFIRMED** | response_on_pr (10 PR vs 23 SD+PD; CD274 AUROC=0.6174): LICENSE_4 AUROC=0.6435 (p_perm=0.2039, p_panel=0.08046, delta_vs_max05_CD274=+0.0261 CI95 [-0.226087, 0.243478]); CYT_8 AUROC=0.7087 (p_perm=0.06219, p_panel=0.01249, delta_vs_max05_CD274=+0.0913 CI95 [-0.152174, 0.3]). |
| `V5` | **NOT CONFIRMED** | CYT_8 diff_PR_nonPR=+0.2794 (p_perm=0.6014, p_panel=0.04248); LICENSE_4 diff_PR_nonPR=+0.0742 (p_perm=0.8973, p_panel=0.3448); ISG_IFN_12 diff_PR_nonPR=-0.0916 (p_perm=0.8298, p_panel=0.6777). |
| `V6` | **NOT CONFIRMED** | Pre_STROMA_6 AUROC(PR)=0.4444 (nonPR=0.5556, p_perm=0.605, p_panel=0.946); Pre_WNT_9 AUROC(PR)=0.4963 (nonPR=0.5037, p_perm=0.9877, p_panel=0.6722); On_STROMA_6 AUROC(PR)=0.3609 (nonPR=0.6391, p_perm=0.224, p_panel=0.6842); On_WNT_9 AUROC(PR)=0.4826 (nonPR=0.5174, p_perm=0.8879, p_panel=0.5972). |

## V1 / V2 / V3 — Paired Pre→On Remodeling (`n = 21`) & Arm B − Arm A Interaction (`11` vs `10`)

| Panel | Pooled Δ (`n=21`) | Pooled `p_perm` / `p_panel` | Same-Site Δ (`n=17`) | Arm A Δ (`n=10`, exact) | Arm B Δ (`n=11`, exact) | Interaction `Δ_B − Δ_A` (95% CI) | Int `p_perm` / `p_panel` | Null Share |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- | ---: |
| `LICENSE_4` | `+0.3766` (`13/21`) | `0.0970` / `0.0035` | `+0.2037` | `+0.1296` (`0.5664`) | `+0.6011` (`0.1055`) | `+0.4715` (`[-0.283, +1.325]`) | `0.3470` / `0.1344` | `+41.5%` |
| `CYT_8` | `+0.9783` (`16/21`) | `5.00e-04` / `5.00e-04` | `+0.9545` | `+0.8178` (`0.0176`) | `+1.1243` (`0.0137`) | `+0.3065` (`[-0.550, +1.254]`) | `0.5572` / `0.1604` | `+25.1%` |
| `ISG_IFN_12` | `+0.5306` (`15/21`) | `0.0106` / `5.00e-04` | `+0.6185` | `+0.2865` (`0.2480`) | `+0.7524` (`0.0254`) | `+0.4659` (`[-0.227, +1.188]`) | `0.2336` / `0.0450` | `+55.0%` |
| `MHCI_APM_6` | `+0.3274` (`17/21`) | `0.0427` / `5.00e-04` | `+0.4184` | `-0.0022` (`0.9941`) | `+0.6270` (`0.0020`) | `+0.6292` (`[+0.146, +1.176]`) | `0.0258` / `0.0395` | `+52.6%` |
| `MHCII_6` | `+0.6101` (`16/21`) | `0.0641` / `5.00e-04` | `+0.4455` | `+0.1258` (`0.7324`) | `+1.0504` (`0.0166`) | `+0.9247` (`[-0.136, +2.218]`) | `0.1744` / `5.00e-04` | `+35.6%` |
| `STROMA_6` | `+0.2148` (`10/21`) | `0.7024` / `0.0065` | `-0.0398` | `-0.3655` (`0.5137`) | `+0.7423` (`0.3906`) | `+1.1078` (`[-0.319, +2.925]`) | `0.2572` / `5.00e-04` | `+28.7%` |
| `WNT_9` | `-0.2247` (`9/21`) | `0.1820` / `0.0105` | `-0.0812` | `-0.2716` (`0.1641`) | `-0.1821` (`0.6387`) | `+0.0895` (`[-0.550, +0.646]`) | `0.8100` / `0.3423` | `+236.7%` |
| `CTA_DEMETH_8` | `-0.1754` (`8/21`) | `0.0661` / `0.0115` | `-0.2228` | `-0.1457` (`0.2500`) | `-0.2023` (`0.4082`) | `-0.0566` (`[-0.517, +0.261]`) | `0.9429` / `0.9360` | `+127.4%` |
| `HDAC_PD_8` | `-0.1221` (`7/21`) | `0.2319` / `0.2324` | `-0.1318` | `-0.2823` (`0.0273`) | `+0.0235` (`0.8652`) | `+0.3058` (`[-0.023, +0.671]`) | `0.1196` / `0.5757` | `+78.4%` |
| `CHECKPOINT_5` | `+0.6358` (`18/21`) | `0.0012` / `5.00e-04` | `+0.5689` | `+0.5278` (`0.0508`) | `+0.7341` (`0.0137`) | `+0.2063` (`[-0.477, +0.942]`) | `0.5972` / `0.3773` | `+11.5%` |

### Same-Anatomic-Site Sensitivity for Arm B − Arm A Interaction (`n = 17`: `9` Arm B vs `8` Arm A)

| Panel | Same-Site Arm A Δ (`n=8`) | Same-Site Arm B Δ (`n=9`) | Same-Site `Δ_B − Δ_A` | `p_perm` |
| :--- | ---: | ---: | ---: | ---: |
| `LICENSE_4` | `+0.0728` | `+0.3201` | `+0.2474` | `0.4513` |
| `CYT_8` | `+0.9939` | `+0.9194` | `-0.0745` | `0.8588` |
| `ISG_IFN_12` | `+0.5142` | `+0.7112` | `+0.1970` | `0.5627` |
| `MHCI_APM_6` | `+0.1731` | `+0.6365` | `+0.4634` | `0.0760` |
| `MHCII_6` | `+0.2220` | `+0.6441` | `+0.4220` | `0.2593` |
| `STROMA_6` | `-0.0747` | `-0.0086` | `+0.0661` | `0.8916` |
| `WNT_9` | `-0.2281` | `+0.0494` | `+0.2775` | `0.2749` |
| `CTA_DEMETH_8` | `-0.1902` | `-0.2518` | `-0.0616` | `0.9516` |
| `HDAC_PD_8` | `-0.1680` | `-0.0997` | `+0.0683` | `0.6148` |
| `CHECKPOINT_5` | `+0.5982` | `+0.5429` | `-0.0553` | `0.8709` |

## V4 / V6 — Objective Response Separation (`PR` vs `SD+PD`) Against Plain `CD274` Baseline & Matched Random Panels
- **Plain single-gene `CD274` (PD-L1 mRNA) baseline AUROC (`PR` vs `SD+PD`):** Pre-Tx = `0.6704` (`15 PR` vs `18 SD+PD`), On-Tx = `0.6174` (`10 PR` vs `23 SD+PD`).

| Panel | Pre-Tx AUROC (95% CI) | Pre `p_perm` / `p_panel` | Pre `Δ vs max(0.5,CD274)` (95% CI) | On-Tx AUROC (95% CI) | On `p_perm` / `p_panel` | On `Δ vs max(0.5,CD274)` (95% CI) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `LICENSE_4` | `0.6667` (`[0.470, 0.848]`) | `0.1137` / `0.0310` | `-0.0037` (`[-0.189, +0.170]`) | `0.6435` (`[0.426, 0.839]`) | `0.2039` / `0.0805` | `+0.0261` (`[-0.226, +0.243]`) |
| `CYT_8` | `0.6074` (`[0.400, 0.793]`) | `0.3010` / `0.0815` | `-0.0630` (`[-0.293, +0.144]`) | `0.7087` (`[0.504, 0.878]`) | `0.0622` / `0.0125` | `+0.0913` (`[-0.152, +0.300]`) |
| `ISG_IFN_12` | `0.6296` (`[0.426, 0.815]`) | `0.2130` / `0.0465` | `-0.0407` (`[-0.207, +0.115]`) | `0.5913` (`[0.374, 0.796]`) | `0.4319` / `0.0810` | `-0.0261` (`[-0.200, +0.113]`) |
| `MHCI_APM_6` | `0.7222` (`[0.530, 0.893]`) | `0.0304` / `0.0025` | `+0.0519` (`[-0.156, +0.244]`) | `0.5696` (`[0.343, 0.783]`) | `0.5470` / `0.1154` | `-0.0478` (`[-0.283, +0.157]`) |
| `MHCII_6` | `0.6667` (`[0.467, 0.852]`) | `0.1091` / `0.0140` | `-0.0037` (`[-0.207, +0.193]`) | `0.7043` (`[0.491, 0.883]`) | `0.0657` / `0.0075` | `+0.0870` (`[-0.165, +0.296]`) |
| `STROMA_6` | `0.4444` (`[0.241, 0.656]`) | `0.6050` / `0.9460` | `-0.2259` (`[-0.496, +0.041]`) | `0.3609` (`[0.135, 0.613]`) | `0.2240` / `0.6842` | `-0.2565` (`[-0.530, +0.030]`) |
| `WNT_9` | `0.4963` (`[0.300, 0.704]`) | `0.9877` / `0.6722` | `-0.1741` (`[-0.485, +0.130]`) | `0.4826` (`[0.265, 0.709]`) | `0.8879` / `0.5972` | `-0.1348` (`[-0.439, +0.139]`) |
| `CTA_DEMETH_8` | `0.5315` (`[0.337, 0.722]`) | `0.7662` / `0.3258` | `-0.1389` (`[-0.393, +0.111]`) | `0.5217` (`[0.313, 0.730]`) | `0.8615` / `0.5792` | `-0.0957` (`[-0.404, +0.165]`) |
| `HDAC_PD_8` | `0.3000` (`[0.126, 0.500]`) | `0.0520` / `0.0785` | `-0.3704` (`[-0.559, -0.189]`) | `0.3739` (`[0.157, 0.613]`) | `0.2730` / `0.6367` | `-0.2435` (`[-0.474, -0.039]`) |
| `CHECKPOINT_5` | `0.6778` (`[0.467, 0.870]`) | `0.0854` / `0.0130` | `+0.0074` (`[-0.133, +0.141]`) | `0.6870` (`[0.474, 0.870]`) | `0.0966` / `0.0335` | `+0.0696` (`[-0.157, +0.278]`) |

## V5 — Dynamic Pre→On Expansion in Responders (`8 PR`) vs Non-Responders (`13 SD+PD`)

| Panel | PR Δ (`n=8`) | SD+PD Δ (`n=13`) | `Δ_PR − Δ_nonPR` (95% CI) | `p_perm` / `p_panel` | Null Share |
| :--- | ---: | ---: | :--- | :--- | ---: |
| `LICENSE_4` | `+0.4225` | `+0.3483` | `+0.0742` (`[-0.826, +1.193]`) | `0.8973` / `0.3448` | `-143.9%` |
| `CYT_8` | `+1.1513` | `+0.8719` | `+0.2794` (`[-0.762, +1.410]`) | `0.6014` / `0.0425` | `-18.0%` |
| `ISG_IFN_12` | `+0.4739` | `+0.5655` | `-0.0916` (`[-0.945, +0.813]`) | `0.8298` / `0.6777` | `+149.0%` |
| `MHCI_APM_6` | `+0.1811` | `+0.4174` | `-0.2363` (`[-0.963, +0.437]`) | `0.4809` / `0.6827` | `+77.3%` |
| `MHCII_6` | `+0.7196` | `+0.5427` | `+0.1769` (`[-1.225, +1.899]`) | `0.8165` / `0.0155` | `-107.5%` |
| `STROMA_6` | `+0.2443` | `+0.1967` | `+0.0476` (`[-1.804, +2.412]`) | `0.9634` / `0.1534` | `-379.5%` |
| `WNT_9` | `-0.4952` | `-0.0583` | `-0.4369` (`[-1.181, +0.178]`) | `0.2037` / `0.0140` | `+26.0%` |
| `CTA_DEMETH_8` | `-0.1317` | `-0.2023` | `+0.0707` (`[-0.229, +0.479]`) | `0.8938` / `0.8481` | `+73.2%` |
| `HDAC_PD_8` | `-0.0966` | `-0.1379` | `+0.0413` (`[-0.434, +0.500]`) | `0.8436` / `0.1929` | `-306.9%` |
| `CHECKPOINT_5` | `+0.6242` | `+0.6430` | `-0.0188` (`[-0.775, +0.858]`) | `0.9641` / `0.9570` | `+126.7%` |

## Exploratory Diagnostics (Non-Confirmatory)

### Alternative RECIST Cutoffs & Arm-Stratified Response AUROCs (`LICENSE_4`, `CYT_8`, `ISG_IFN_12`, `HDAC_PD_8`, `STROMA_6`, `WNT_9`)

| Panel | Pre `PR vs PD` | On `PR vs PD` | Pre `DCR vs PD` | On `DCR vs PD` | Pre Arm A (`PR`) | Pre Arm B (`PR`) | On Arm A (`PR`) | On Arm B (`PR`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `LICENSE_4` | `0.7583` (`0.0470`) | `0.6909` (`0.1435`) | `0.7100` | `0.6405` | `0.8000` | `0.5833` | `0.5556` | `0.7045` |
| `CYT_8` | `0.6583` (`0.2398`) | `0.8455` (`0.0059`) | `0.6200` | `0.7810` | `0.7833` | `0.4722` | `0.6389` | `0.8182` |
| `ISG_IFN_12` | `0.7500` (`0.0536`) | `0.6273` (`0.3492`) | `0.7250` | `0.6116` | `0.7833` | `0.5556` | `0.6111` | `0.6818` |
| `MHCI_APM_6` | `0.8500` (`0.0051`) | `0.7182` (`0.1038`) | `0.7750` | `0.7438` | `0.8833` | `0.6389` | `0.5278` | `0.5455` |
| `MHCII_6` | `0.7917` (`0.0245`) | `0.7545` (`0.0545`) | `0.7600` | `0.6818` | `0.7333` | `0.6111` | `0.5833` | `0.8636` |
| `HDAC_PD_8` | `0.2583` (`0.0674`) | `0.2545` (`0.0604`) | `0.2950` | `0.2231` | `0.5833` | `0.1111` | `0.4167` | `0.3182` |
| `STROMA_6` | `0.4417` (`0.6778`) | `0.3909` (`0.4274`) | `0.4700` | `0.5000` | `0.4333` | `0.5000` | `0.2361` | `0.5227` |
| `WNT_9` | `0.5417` (`0.7759`) | `0.4727` (`0.8634`) | `0.5100` | `0.4752` | `0.4500` | `0.5556` | `0.3194` | `0.6591` |

### Loop 8 `I3a` Continuation — Pre-Tx `B2M`-Low Tertile (`n = 7` vs `n = 14` paired patients, cutoff `B2M <= 9.715`)
- `LICENSE_4` Pre→On Δ: `B2M`-low = `+0.4608` vs `B2M`-high = `+0.3345` (diff `+0.1263`, `p_perm = 0.8272`).
- `CYT_8` Pre→On Δ: `B2M`-low = `+0.8850` vs `B2M`-high = `+1.0250` (diff `-0.1401`, `p_perm = 0.7987`).

### Single-Gene Pharmacodynamic & Epigenetic Regulator Shifts (Paired Pre→On `n = 21` & Arm B − Arm A)

| Gene | Pooled Δ (`n=21`) | `p_perm` | Arm A Δ (`n=10`) | Arm B Δ (`n=11`) | `Δ_B − Δ_A` | Int `p_perm` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `CD274` | `-0.0214` | `0.9261` | `-0.4006` | `+0.3234` | `+0.7240` | `0.1139` |
| `PDCD1` | `+0.7397` | `5.00e-04` | `+0.6115` | `+0.8562` | `+0.2448` | `0.5749` |
| `CTLA4` | `+0.6776` | `0.0015` | `+0.7143` | `+0.6442` | `-0.0701` | `0.8700` |
| `IFNG` | `+0.4942` | `0.0046` | `+0.4338` | `+0.5490` | `+0.1152` | `0.7222` |
| `CD8A` | `+0.9707` | `7.00e-04` | `+0.9714` | `+0.9701` | `-0.0013` | `0.9985` |
| `CD40` | `+0.3602` | `0.0905` | `+0.2470` | `+0.4631` | `+0.2160` | `0.6368` |
| `CD40LG` | `+0.1735` | `0.3647` | `+0.2374` | `+0.1155` | `-0.1218` | `0.7533` |
| `B2M` | `+0.4049` | `0.0048` | `+0.2167` | `+0.5760` | `+0.3593` | `0.1615` |
| `HLA-DRA` | `+0.5981` | `0.0975` | `+0.0309` | `+1.1137` | `+1.0828` | `0.1254` |
| `CDKN1A` | `+0.0589` | `0.8316` | `-0.5297` | `+0.5941` | `+1.1238` | `0.0127` |
| `DHRS2` | `-0.1371` | `0.5855` | `+0.3058` | `-0.5397` | `-0.8455` | `0.0509` |
| `HDAC1` | `-0.1005` | `0.5003` | `-0.2781` | `+0.0610` | `+0.3392` | `0.2703` |
| `HDAC2` | `-0.1765` | `0.0165` | `-0.2874` | `-0.0757` | `+0.2117` | `0.1512` |
| `HDAC3` | `-0.0136` | `0.8609` | `-0.1428` | `+0.1038` | `+0.2466` | `0.0986` |
| `HDAC6` | `-0.0505` | `0.6155` | `-0.0752` | `-0.0280` | `+0.0471` | `0.8192` |
| `EZH2` | `-0.0389` | `0.8620` | `-0.4624` | `+0.3461` | `+0.8085` | `0.0561` |
| `DNMT1` | `-0.1241` | `0.4707` | `-0.3499` | `+0.0811` | `+0.4311` | `0.1526` |
| `UHRF1` | `-0.2217` | `0.5131` | `-1.0415` | `+0.5236` | `+1.5651` | `0.0093` |
| `BRD9` | `-0.1986` | `0.0086` | `-0.1009` | `-0.2874` | `-0.1864` | `0.1788` |
| `MBD2` | `+0.0407` | `0.6553` | `-0.0672` | `+0.1388` | `+0.2060` | `0.2549` |
| `TMEM173` | `+0.2139` | `0.4441` | `-0.2513` | `+0.6367` | `+0.8880` | `0.0201` |
| `CGAS` | `-0.2038` | `0.1831` | `-0.5074` | `+0.0722` | `+0.5795` | `0.0524` |

### Library-Complexity Confound Audit (Total Raw Counts & Detected Genes `>= 1`)
- **Pre-Tx `PR` vs `SD+PD`:** total counts AUROC = `0.6111` (`p = 0.2939`), detected genes AUROC = `0.5185` (`p = 0.8714`).
- **On-Tx `PR` vs `SD+PD`:** total counts AUROC = `0.6696` (`p = 0.1358`), detected genes AUROC = `0.3696` (`p = 0.2529`).
- **Paired Pre→On shift in detected genes:** Arm A = `+700.9`, Arm B = `+208.8`, Arm B − Arm A = `-492.1` (`p = 0.7063`).

## Opposite Findings, Limitations & Scope
- `V1a` **NOT CONFIRMED** — Pooled paired n=21: CYT_8 delta=+0.9783 (p_perm=0.0005, p_panel=0.0004998, samesite=+0.9545); LICENSE_4 delta=+0.3766 (p_perm=0.09699, p_panel=0.003498, samesite=+0.2037).
- `V2a` **NOT CONFIRMED** — HDAC_PD_8 ArmB-ArmA interaction=+0.3058 (ArmB=+0.0235, ArmA=-0.2823, p_perm=0.1196, p_panel=0.5757).
- `V2b` **NOT CONFIRMED** — ArmB-ArmA immune/APM pos_hits=1/5, neg_hits=0/5; CYT_8=+0.3065 (p=0.557/0.16), LICENSE_4=+0.4715 (p=0.347/0.134), ISG_IFN_12=+0.4659 (p=0.234/0.045), MHCI_APM_6=+0.6292 (p=0.0258/0.0395), MHCII_6=+0.9247 (p=0.174/0.0005).
- `V3` **NOT CONFIRMED** — CTA_DEMETH_8 ArmB delta=-0.2023 (p_perm=0.4082, p_panel=0.05897); ArmB-ArmA interaction=-0.0566 (p_perm=0.9429, p_panel=0.936).
- `V4a` **NOT CONFIRMED** — response_pre_pr (15 PR vs 18 SD+PD; CD274 AUROC=0.6704): CYT_8 AUROC=0.6074 (p_perm=0.301, p_panel=0.08146, delta_vs_max05_CD274=-0.0630 CI95 [-0.292593, 0.144444]); LICENSE_4 AUROC=0.6667 (p_perm=0.1137, p_panel=0.03098, delta_vs_max05_CD274=-0.0037 CI95 [-0.188889, 0.17037]).
- `V4b` **NOT CONFIRMED** — response_on_pr (10 PR vs 23 SD+PD; CD274 AUROC=0.6174): LICENSE_4 AUROC=0.6435 (p_perm=0.2039, p_panel=0.08046, delta_vs_max05_CD274=+0.0261 CI95 [-0.226087, 0.243478]); CYT_8 AUROC=0.7087 (p_perm=0.06219, p_panel=0.01249, delta_vs_max05_CD274=+0.0913 CI95 [-0.152174, 0.3]).
- `V5` **NOT CONFIRMED** — CYT_8 diff_PR_nonPR=+0.2794 (p_perm=0.6014, p_panel=0.04248); LICENSE_4 diff_PR_nonPR=+0.0742 (p_perm=0.8973, p_panel=0.3448); ISG_IFN_12 diff_PR_nonPR=-0.0916 (p_perm=0.8298, p_panel=0.6777).
- `V6` **NOT CONFIRMED** — Pre_STROMA_6 AUROC(PR)=0.4444 (nonPR=0.5556, p_perm=0.605, p_panel=0.946); Pre_WNT_9 AUROC(PR)=0.4963 (nonPR=0.5037, p_perm=0.9877, p_panel=0.6722); On_STROMA_6 AUROC(PR)=0.3609 (nonPR=0.6391, p_perm=0.224, p_panel=0.6842); On_WNT_9 AUROC(PR)=0.4826 (nonPR=0.5174, p_perm=0.8879, p_panel=0.5972).
- **Modest randomized sample sizes:** `n = 21` paired patients (`10` Arm A, `11` Arm B) and `n = 33` per timepoint limit power for small interaction or response effects; null verdicts do not prove biological equivalence.
- **Biopsy-site heterogeneity:** `4/21` paired patients switched anatomic biopsy site between Pre-Tx and On-Tx (`P65`, `P74`, `P112`, `P127`); same-site sensitivity (`n = 17`) is reported alongside every primary paired contrast.
- **Bulk RNA-seq & missing clinical covariates:** `GSE343570` provides bulk tumor RNA-seq, randomized arm, timepoint, biopsy tissue, and RECIST response (`PR/SD/PD`), but does not release individual PFS/OS times, PD-L1 TPS percentages, TMB, or driver mutations (`KRAS/STK11/KEAP1/EGFR`) in GEO metadata.
- **Cycle-1 timing (days 14–21):** transcriptional shifts reflect early on-treatment remodeling rather than long-term acquired resistance; clinical PFS (`4.3` vs `4.5` mo on ClinicalTrials.gov) is cited strictly as published trial context, not re-estimated from RNA-seq.
