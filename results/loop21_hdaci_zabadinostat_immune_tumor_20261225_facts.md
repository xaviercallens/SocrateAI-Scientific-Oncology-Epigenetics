Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line, locked pre-registration (`f0b2ae5`) before computing any expression statistics + transparent v`1.1.0` Goldfish-audit amendments (`be19cb8c`, all 5 blocking + 2 non-blocking findings fixed), ran full `48`-library zero-drug calibration separately in PBMC (`28` ctrl libs: symmetric 6-pair `IM-02` dual FP=`0.0333`, paired-SD `0.187`, `+0.35` power=`0.9900`) and Tumor (`20` ctrl libs: `IM-02` dual FP=`0.0117`, paired-SD `0.275`, `+0.35` power=`0.9500`), matched inactive genes strictly to pool `-1` with active-only sensitivities, used exact trigonometric tail quadrature for Student-t, separated Scientific (`0/8` `H1–H8`), Robustness (`H9`), and Technical QC (`H10`), used explicit two-sided p-values in exploratory Tables 2–4, and rendered 100% of values programmatically from JSON; not changed: GPU/Lean/ext-D rules do not apply to a CPU GEO audit.

# Loop 21 Facts — Factorial 4-HDACi Audit of Zabadinostat vs Entinostat, Vorinostat & Panobinostat in Human PBMCs & Solid Tumor Lines (`GSE330106`, Scientific `NOT_CONFIRMED_SCIENTIFIC` `0/8` | Technical QC `H10` `CONFIRMED`)

*Written 2026-12-25 by a language model (Antigravity / Gemini). Not human-checked. Research only; zero clinical, diagnostic, prognostic, or therapeutic claims.*

- **Article**: Pitts SC, Celades C, Toney NJ, ..., Schlom J, Donahue RN, *"Immune potentiating effects of the HDAC inhibitor Zabadinostat on human immune and tumor cells"*, ***Molecular Oncology*** (2026-11-16, `PMID:43040962`, `PMC13774782`, `doi:10.1002/1878-0261.70358`).
- **Pre-registration**: `protocol/PREREG-LOOP21-HDACI-ZABADINOSTAT-IMMUNE-TUMOR.md` (locked `f0b2ae5` + v`1.1.0` Goldfish amendments) | **Script**: `sim/loop21_hdaci_zabadinostat_immune_tumor_replay.py` v`1.1.0` | **Seed**: `20261225` | **Exact sign-flips**: `128` (PBMC) / `32` (Tumor) | **`B_panel`**: `2000` | **Runtime**: `37.16 s`.
- **Provenance (`SHA-256 matched=True`)**: `GSE330106` (`144` libraries = `7` PBMC donors + `5` tumor lines × `12` conditions, complete 12×12 grid=`True`, series-matrix match=`True`, all-nonnegative=`True`, `60719` raw GENCODE rows -> `59471` unique symbols with `1248` duplicates summed, `0` bad rows, `0` non-finite; active `mean>=1`: `13584` PBMC / `13561` Tumor).
- **Zero-drug control calibration (`48` total ctrl libs; `b_panel_cal=1000`)**: PBMC (`28` ctrl / `21` DMSO, `600` symmetric 6-pair tests) `IM-02` dual FP (`0.05`/`0.025`) = `0.0333`/`0.0150`, paired SD=`0.187`, `IM-01` power (`0.8xSD`/`+0.15`/`+0.25`/`+0.35` @ `0.05`) = `0.54`/`0.52`/`0.92`/`0.99` (`@0.025` `+0.35`=`0.97`); Tumor (`20` ctrl / `15` DMSO, `600` tests) `IM-02` dual FP (`0.05`/`0.025`) = `0.0117`/`0.0050`, paired SD=`0.275`, `IM-01` power (`0.8xSD`/`+0.15`/`+0.25`/`+0.35` @ `0.05`) = `0.64`/`0.51`/`0.90`/`0.95`.
- **Summary verdicts**: **Scientific (`H1–H8`)**: **`NOT_CONFIRMED_SCIENTIFIC` (`0/8` confirmed)** | **Robustness (`H9`)**: **`NOT_CONFIRMED`** | **Technical QC (`H10`)**: **`CONFIRMED`** | Full tally: `{'NOT_CONFIRMED': 9, 'CONFIRMED': 1}`.

## Pre-Registered Hypothesis Scorecard (`H1–H10`, Pre-Registered One-Sided Tests)

| ID | Category | Hypothesis | Key Numeric Result | Verdict |
|---|---|---|---|---|
| **H1** | Scientific | `Z_Hi` pharmacodynamic control (`HDAC_PD_5`) + global shift | PBMC `Δ=+0.205` (`7/7` up, `4/5` act, `p=0.0078/0.0260`, `64.2%` UP); Tumor `Δ=-0.128` (`1/5` up, `5/5` act, `p=0.9062/0.9980`, `50.5%` UP) | **NOT_CONFIRMED** |
| **H2** | Scientific | `Z_Hi` PBMC Treg suppression (`TREG_SUPP_6`, `n=7`) | `Δ=+0.057` (`3/7` down, `6/6` act, `p_sign=0.7422`, `p_panel=0.2539`, `null=+0.123`) | **NOT_CONFIRMED** |
| **H3** | Scientific | `Z_Hi` PBMC T-stemness (`T_STEM_7`) + effector/NK (`CYT_8`/`NK_ACT_6`) | `T_STEM_7` `Δ=-0.027` (`p=0.7109/0.7256`); `CYT_8` `Δ=-0.144` (`p_up=0.9922/0.9985`, **opposite `p_dn=0.0156/0.0020`**); `NK_ACT_6` `Δ=-0.010` (`p=0.5859/0.8296`) | **NOT_CONFIRMED** |
| **H4** | Scientific | `Z_Hi` Tumor antigen visibility (`MHCI_APM_6`, `TUMOR_IMM_VIS_6`) & EMT reversion (`n=5`) | `MHCI_APM_6` `Δ=+0.050` (`4/5`, `p=0.1250/0.1294`); `TUMOR_IMM_VIS_6` `Δ=+0.074` (`p=0.1250/0.0525`); `EMT_REVERT` `Δ=+0.035` (`p=0.3438/0.3593`) | **NOT_CONFIRMED** |
| **H5** | Scientific | Loop 13 Vorinostat paradox: PBMC `ISG_IFN_12` suppression in BOTH `Z_Hi` & `V_Hi` | `Z_Hi` `Δ=-0.061` (`p_dn=0.3906/0.0060`, driven by `D_133`/`HD7`); `V_Hi` `Δ=-0.343` (`p_dn=0.0469/0.0010`) | **NOT_CONFIRMED** |
| **H6** | Scientific | Head-to-head PBMC "unique activity": `Z_Hi` vs `V_Hi` & `P_Hi` on `Z_IMM_SCORE` | `Z-V=-0.313` (`p_up=1.0000`, `p_dn=0.0078`), `Z-P=+0.838` (`p_up=0.0078`), `Z-E=-0.236` (`p_dn=0.0156`); `r(Z,E)=0.635`, `r(Z,V)=0.251`, `r(Z,P)=0.436` | **NOT_CONFIRMED** |
| **H7** | Scientific | Head-to-head Tumor `Z_Hi` vs `V_Hi` & `P_Hi` (`MHCI_APM_6` / `TUMOR_IMM_VIS_6`) | `MHCI` `Z-V=+0.193` (`p=0.0312`), `Z-P=-0.159` (`p=0.9062`); `IMM_VIS` `Z-V=+0.195` (`p=0.0312`), `Z-P=-0.323` (`p=1.0000`); `r(Z,E)=0.100`, `r(Z,V)=0.456`, `r(Z,P)=0.171` | **NOT_CONFIRMED** |
| **H8** | Scientific | Monotonic dose-response (`Z_Hi` vs `Z_Lo`) | PBMC `HDAC_PD_5` `Hi-Lo=+0.055` (`p=0.1094`), `r=0.753`; Tumor `Hi-Lo=+0.054` (`p=0.1875`), `r=0.683` | **NOT_CONFIRMED** |
| **H9** | Robustness | Normalization (`TMM`, `Quantile`) & vehicle (`D_120/125/133`, `No_Tr`) invariance (`B=2000`) | `TMM=True`, `Quantile=True`, indiv DMSO=`3/3` (`6/6` match); fails `<0.25` bar on `max |DMSO-No_Tr|=0.257` (`PBMC:T_STEM_7 (+0.257)`) | **NOT_CONFIRMED** |
| **H10** | Technical QC | Integrity (`8/8`), 48-lib PBMC+Tumor calibration & `Z_Hi`/`V_Hi` library-depth guard | gates=`8/8`, PBMC/Tumor `IM-02`=`0.0333`/`0.0117`, `+0.35` power=`0.99`/`0.95`, `Δlog10(lib)` PBMC=`+0.013` / Tumor=`+0.031`, lib-adj=`vacuous: 0 confirmed H1-H5 hits` | **CONFIRMED** |

## Head-to-Head 4-HDACi PBMC Matrix — All 15 Locked Panels (`n = 7` Donors, Explicit **Two-Sided** `p_sign_2s / p_panel_2s`)

| Panel (`act/tot`) | `Z_Lo` | `Z_Hi` (`p_s2/p_p2`) | `E_Lo` | `E_Hi` (`p_s2/p_p2`) | `V_Lo` | `V_Hi` (`p_s2/p_p2`) | `P_Lo` | `P_Hi` (`p_s2/p_p2`) |
|---|---:|---|---:|---|---:|---|---:|---|
| `HDAC_PD_5` (`4/5`) | `+0.150` | `+0.205` (`0.0156/0.0520`) | `+0.404` | `+0.630` (`0.0156/0.0030`) | `+0.113` | `+0.174` (`0.0625/0.0420`) | `+0.403` | `+0.252` (`0.0625/0.2239`) |
| `TREG_SUPP_6` (`6/6`) | `-0.021` | `+0.057` (`0.5312/0.5077`) | `-0.092` | `-0.062` (`0.5156/0.4718`) | `-0.105` | `-0.062` (`0.1094/0.7566`) | `-0.661` | `-0.904` (`0.0156/0.0420`) |
| `T_STEM_7` (`7/7`) | `-0.001` | `-0.027` (`0.5938/0.5497`) | `-0.272` | `+0.073` (`0.1250/0.2069`) | `+0.149` | `+0.179` (`0.0156/0.0280`) | `+0.052` | `-0.071` (`0.4688/0.3068`) |
| `CYT_8` (`8/8`) | `-0.037` | `-0.144` (`0.0312/0.0040`) | `-0.047` | `+0.080` (`0.1250/0.2219`) | `+0.048` | `+0.053` (`0.0781/0.2219`) | `-0.887` | `-1.333` (`0.0156/0.0100`) |
| `NK_ACT_6` (`6/6`) | `+0.023` | `-0.010` (`0.8438/0.3418`) | `+0.047` | `+0.007` (`0.9219/0.9305`) | `+0.006` | `-0.022` (`0.6719/0.9985`) | `-1.297` | `-1.765` (`0.0156/0.0020`) |
| `ISG_IFN_12` (`12/12`) | `-0.198` | `-0.061` (`0.7812/0.0120`) | `-0.394` | `-0.174` (`0.5938/0.1379`) | `-0.317` | `-0.343` (`0.0938/0.0020`) | `-0.333` | `-0.368` (`0.1562/0.3238`) |
| `MHCI_APM_6` (`6/6`) | `-0.029` | `-0.055` (`0.5312/0.4318`) | `-0.031` | `+0.056` (`0.5156/0.1119`) | `-0.040` | `-0.074` (`0.1719/0.5527`) | `-0.469` | `-0.589` (`0.0156/0.8586`) |
| `MHCII_5` (`5/5`) | `+0.186` | `+0.099` (`0.1250/0.0270`) | `+0.053` | `-0.123` (`0.4062/0.8916`) | `-0.108` | `-0.267` (`0.0312/0.0110`) | `-2.143` | `-3.435` (`0.0156/0.0010`) |
| `TUMOR_IMM_VIS_6` (`6/6`) | `+0.034` | `+0.025` (`0.7188/0.9525`) | `-0.011` | `+0.037` (`0.8125/0.4888`) | `-0.074` | `-0.095` (`0.2344/0.5347`) | `-0.710` | `-0.917` (`0.0156/0.2519`) |
| `EMT_EPI_5` (`2/5`) | `+0.170` | `+0.290` (`0.0156/0.0100`) | `+0.250` | `+0.554` (`0.0156/0.0080`) | `+0.018` | `+0.097` (`0.1406/0.1319`) | `+1.214` | `+0.686` (`0.0156/0.0270`) |
| `EMT_MES_6` (`3/6`) | `+0.151` | `+0.265` (`0.0156/0.0060`) | `-0.022` | `+0.209` (`0.1406/0.1299`) | `+0.182` | `+0.154` (`0.0312/0.0240`) | `-0.043` | `-0.419` (`0.0469/0.2409`) |
| `EMT_REVERT_DIFF` (`5/11`) | `+0.019` | `+0.025` (`0.5781/0.9495`) | `+0.272` | `+0.345` (`0.0781/0.1239`) | `-0.163` | `-0.057` (`0.0938/0.5797`) | `+1.257` | `+1.105` (`0.0312/0.0290`) |
| `PROLIF_10` (`10/10`) | `+0.089` | `+0.111` (`0.2031/0.5897`) | `-0.175` | `-0.265` (`0.0312/0.0060`) | `-0.132` | `-0.130` (`0.1250/0.0900`) | `-0.123` | `-0.580` (`0.0469/0.0140`) |
| `TLS_CXCL13_6` (`5/6`) | `-0.055` | `-0.054` (`0.0156/0.3028`) | `-0.139` | `-0.144` (`0.0469/0.6477`) | `+0.043` | `+0.069` (`0.0469/0.2619`) | `-0.860` | `-1.409` (`0.0156/0.0580`) |
| `WNT_9` (`7/9`) | `-0.001` | `+0.134` (`0.0469/0.3788`) | `+0.011` | `+0.255` (`0.0312/0.1729`) | `-0.005` | `+0.122` (`0.0156/0.0500`) | `+0.632` | `+0.495` (`0.0156/0.0850`) |
| **Active `% UP` (`mean Δ`, `>1 / <-1`)** | `60.6%` | `64.2%` (`+0.084`, `52/0`) | `40.5%` | `47.8%` (`+0.027`, `477/184`) | `45.8%` | `42.9%` (`-0.034`, `11/21`) | `45.1%` | `47.3%` (`-0.108`, `1419/1772`) |

## Head-to-Head 4-HDACi Solid Tumor Matrix — All 15 Locked Panels (`n = 5` Lines, Explicit **Two-Sided** `p_sign_2s / p_panel_2s`)

| Panel (`act/tot`) | `Z_Lo` | `Z_Hi` (`p_s2/p_p2`) | `E_Lo` | `E_Hi` (`p_s2/p_p2`) | `V_Lo` | `V_Hi` (`p_s2/p_p2`) | `P_Lo` | `P_Hi` (`p_s2/p_p2`) |
|---|---:|---|---:|---|---:|---|---:|---|
| `HDAC_PD_5` (`5/5`) | `-0.181` | `-0.128` (`0.2500/0.0050`) | `+0.777` | `+0.484` (`0.1250/0.0010`) | `+0.028` | `+0.013` (`0.8125/0.5157`) | `+0.732` | `+1.271` (`0.0625/0.0010`) |
| `TREG_SUPP_6` (`2/6`) | `-0.039` | `+0.003` (`0.8125/0.8706`) | `+0.175` | `+0.147` (`0.6250/0.2579`) | `-0.050` | `-0.041` (`0.8125/0.4708`) | `+0.123` | `+0.115` (`0.6875/0.8436`) |
| `T_STEM_7` (`5/7`) | `+0.001` | `+0.052` (`0.3125/0.1569`) | `+0.534` | `+0.271` (`0.1875/0.0720`) | `-0.043` | `+0.002` (`1.0000/0.4168`) | `+0.331` | `+0.410` (`0.0625/0.1519`) |
| `CYT_8` (`1/8`) | `+0.002` | `+0.031` (`0.0625/0.0860`) | `+0.121` | `+0.118` (`0.0625/0.1099`) | `-0.021` | `+0.015` (`0.4375/0.3098`) | `+0.137` | `+0.284` (`0.0625/0.0440`) |
| `NK_ACT_6` (`1/6`) | `+0.001` | `-0.001` (`0.8750/0.9985`) | `+0.275` | `+0.195` (`0.3750/0.0280`) | `-0.002` | `+0.020` (`0.6250/0.2969`) | `+0.182` | `+0.364` (`0.0625/0.0370`) |
| `ISG_IFN_12` (`10/12`) | `-0.116` | `-0.048` (`0.7500/0.1409`) | `-0.221` | `+0.064` (`0.8125/0.8736`) | `-0.190` | `-0.191` (`0.3125/0.0030`) | `-0.401` | `-0.550` (`0.0625/0.0010`) |
| `MHCI_APM_6` (`6/6`) | `-0.049` | `+0.050` (`0.2500/0.2589`) | `+0.338` | `+0.250` (`0.0625/0.0050`) | `-0.131` | `-0.143` (`0.0625/0.0220`) | `+0.253` | `+0.210` (`0.1875/0.0540`) |
| `MHCII_5` (`3/5`) | `+0.053` | `+0.062` (`0.1250/0.0930`) | `+2.069` | `+1.195` (`0.1250/0.0010`) | `+0.039` | `+0.074` (`0.0625/0.0560`) | `+1.433` | `+1.834` (`0.0625/0.0010`) |
| `TUMOR_IMM_VIS_6` (`6/6`) | `-0.064` | `+0.074` (`0.2500/0.1049`) | `+0.495` | `+0.374` (`0.0625/0.0080`) | `-0.086` | `-0.121` (`0.0625/0.1199`) | `+0.381` | `+0.398` (`0.0625/0.0810`) |
| `EMT_EPI_5` (`5/5`) | `-0.034` | `+0.030` (`0.6875/0.6657`) | `+0.730` | `+0.224` (`0.0625/0.0310`) | `-0.023` | `-0.056` (`0.6875/0.3498`) | `+0.246` | `+0.235` (`0.5625/0.1019`) |
| `EMT_MES_6` (`6/6`) | `-0.037` | `-0.006` (`0.9375/0.9425`) | `+0.737` | `+0.399` (`0.0625/0.0320`) | `-0.015` | `-0.013` (`0.9375/0.4388`) | `+0.654` | `+0.934` (`0.0625/0.0040`) |
| `EMT_REVERT_DIFF` (`11/11`) | `+0.004` | `+0.035` (`0.6875/0.7186`) | `-0.007` | `-0.175` (`0.3125/0.7146`) | `-0.007` | `-0.043` (`0.6875/0.2519`) | `-0.408` | `-0.699` (`0.1250/0.1709`) |
| `PROLIF_10` (`10/10`) | `+0.107` | `+0.056` (`0.4375/0.1099`) | `-0.615` | `-0.464` (`0.0625/0.0010`) | `+0.098` | `+0.110` (`0.3750/0.0060`) | `-0.579` | `-1.325` (`0.1250/0.0010`) |
| `TLS_CXCL13_6` (`2/6`) | `-0.035` | `-0.004` (`0.9375/0.9465`) | `+0.447` | `+0.234` (`0.0625/0.0580`) | `-0.045` | `-0.058` (`0.1250/0.2619`) | `+0.320` | `+0.449` (`0.0625/0.0610`) |
| `WNT_9` (`8/9`) | `+0.030` | `+0.097` (`0.0625/0.0080`) | `+0.475` | `+0.203` (`0.1250/0.0880`) | `-0.013` | `+0.004` (`1.0000/0.3188`) | `-0.001` | `+0.121` (`0.6250/0.5887`) |
| **Active `% UP` (`mean Δ`, `>1 / <-1`)** | `46.3%` | `50.5%` (`+0.000`, `1/0`) | `52.0%` | `50.7%` (`+0.045`, `101/2`) | `38.4%` | `38.3%` (`-0.045`, `1/1`) | `49.6%` | `48.8%` (`+0.022`, `745/431`) |

## Single-Gene Comparators (`High` Dose vs `DMSO_POOL`, Two-Sided `p_sign_2s / p_dec_2s`; `N/A` = Inactive `mean < 1.0`)

| Gene (Tier) | PBMC `Z_Hi` (`p_s2/p_d2`) | PBMC `E_Hi` | PBMC `V_Hi` | PBMC `P_Hi` | Tumor `Z_Hi` (`p_s2/p_d2`) | Tumor `E_Hi` | Tumor `V_Hi` | Tumor `P_Hi` |
|---|---|---|---|---|---|---|---|---|
| `CDKN1A` (prereg) | `+0.076` (`0.4844/0.5641`) | `+0.333` | `+0.074` | `-1.567` | `-0.119` (`0.5000/0.1003`) | `+0.817` | `-0.255` | `+1.149` |
| `B2M` (prereg) | `-0.031` (`0.8750/0.9411`) | `+0.181` | `-0.089` | `-0.602` | `+0.064` (`0.2500/0.5206`) | `+0.187` | `+0.016` | `+0.502` |
| `CD274` (prereg) | `+0.250` (`0.1875/0.4860`) | `+0.332` | `-0.184` | `-0.029` | `+0.100` (`0.2500/0.3687`) | `+0.817` | `-0.096` | `+1.022` |
| `FAS` (prereg) | `-0.072` (`0.6094/0.3034`) | `-0.022` | `-0.376` | `-0.610` | `+0.064` (`0.6875/0.4631`) | `+0.090` | `-0.164` | `-0.318` |
| `ICAM1` (prereg) | `+0.011` (`0.8750/0.8624`) | `-0.377` | `-0.087` | `-3.014` | `-0.015` (`0.8750/0.9558`) | `+0.060` | `-0.209` | `-0.362` |
| `FOXP3` (prereg) | `-0.168` (`0.1562/0.1383`) | `-1.253` | `-0.067` | `-1.987` | `-0.047` (`N/A (inactive)`) | `-0.162` | `-0.019` | `-0.297` |
| `IKZF2` (prereg) | `+0.013` (`0.9062/0.7888`) | `-0.481` | `+0.075` | `-0.491` | `-0.065` (`0.6875/0.6283`) | `+0.199` | `-0.160` | `+0.329` |
| `TCF7L2` (prereg) | `+0.413` (`0.0156/0.3267`) | `+0.326` | `-0.234` | `+0.771` | `+0.026` (`0.7500/0.7802`) | `+0.155` | `-0.048` | `+0.186` |
| `BCL2A1` (prereg) | `+0.179` (`0.0469/0.3004`) | `-0.457` | `-0.489` | `-2.649` | `-0.053` (`N/A (inactive)`) | `-0.003` | `-0.134` | `-0.177` |
| `KLRK1` (prereg) | `-0.072` (`0.4688/0.4197`) | `+0.163` | `-0.012` | `-0.749` | `+0.031` (`N/A (inactive)`) | `+0.057` | `+0.019` | `+0.533` |
| `IFNG` (prereg) | `+0.187` (`0.3125/0.7712`) | `+1.318` | `+0.360` | `+0.076` | `+0.000` (`N/A (inactive)`) | `+0.011` | `+0.009` | `+0.009` |
| `HLA-A` (expl) | `+0.028` (`0.8281/0.6392`) | `+0.176` | `+0.092` | `-0.520` | `+0.060` (`0.4375/0.5590`) | `+0.191` | `-0.069` | `+0.484` |
| `HLA-B` (expl) | `-0.032` (`0.9531/0.9249`) | `-0.068` | `+0.077` | `-0.726` | `+0.173` (`0.1875/0.0457`) | `+0.900` | `-0.202` | `+1.058` |
| `HLA-C` (expl) | `-0.033` (`0.8438/0.9175`) | `-0.170` | `+0.071` | `-0.877` | `+0.020` (`0.7500/0.9720`) | `+0.260` | `-0.219` | `+0.310` |
| `CDH1` (expl) | `+0.123` (`N/A (inactive)`) | `+0.052` | `+0.115` | `-0.128` | `+0.084` (`0.8750/0.3717`) | `+0.452` | `-0.233` | `+0.990` |
| `VIM` (expl) | `+0.076` (`0.1562/0.3402`) | `-0.639` | `-0.081` | `-2.587` | `-0.075` (`0.5000/0.4012`) | `+0.141` | `+0.020` | `+1.057` |
| `IL2RA` (expl) | `+0.095` (`0.3438/0.8742`) | `+0.264` | `-0.102` | `-0.873` | `+0.017` (`N/A (inactive)`) | `+0.111` | `+0.060` | `+0.034` |
| `TCF7` (expl) | `-0.190` (`0.0156/0.1635`) | `-0.018` | `+0.230` | `+0.204` | `+0.087` (`0.5000/0.3437`) | `+0.253` | `+0.017` | `+0.004` |
| `GZMB` (expl) | `-0.578` (`0.0312/0.0029`) | `-0.005` | `-0.153` | `-2.995` | `+0.070` (`N/A (inactive)`) | `-0.016` | `+0.031` | `+0.676` |
| `ISG15` (expl) | `-0.396` (`0.0156/0.0103`) | `-0.078` | `-0.409` | `-0.362` | `+0.040` (`0.9375/0.6431`) | `+0.139` | `-0.038` | `+0.015` |
| `CXCL10` (expl) | `-0.256` (`0.7344/0.0780`) | `-0.619` | `-0.328` | `-1.160` | `+0.023` (`N/A (inactive)`) | `-0.163` | `-0.124` | `-0.429` |

## Forensic DMSO Vehicle Heterogeneity (`D_120`, `D_125`, `D_133` Relative to `No_Tr`, Zero-Drug Controls)

| Compartment : Panel | `D_120 - No_Tr` | `D_125 - No_Tr` | `D_133 - No_Tr` | `DMSO_POOL - No_Tr` | Max DMSO Spread |
|---|---:|---:|---:|---:|---:|
| `PBMC:HDAC_PD_5` | `-0.083` | `-0.136` | `-0.068` | `-0.096` | `0.068` |
| `PBMC:TREG_SUPP_6` | `+0.056` | `+0.222` | `+0.167` | `+0.148` | `0.166` |
| `PBMC:T_STEM_7` | `+0.048` | `+0.406` | `+0.315` | `+0.257` | `0.358` |
| `PBMC:CYT_8` | `-0.017` | `+0.042` | `+0.067` | `+0.031` | `0.084` |
| `PBMC:NK_ACT_6` | `+0.056` | `+0.155` | `+0.180` | `+0.130` | `0.123` |
| `PBMC:ISG_IFN_12` | `+0.084` | `+0.059` | `+0.571` | `+0.238` | `0.512` |
| `Tumor:HDAC_PD_5` | `+0.107` | `-0.225` | `-0.266` | `-0.128` | `0.372` |
| `Tumor:MHCI_APM_6` | `-0.007` | `-0.215` | `-0.244` | `-0.156` | `0.237` |
| `Tumor:TUMOR_IMM_VIS_6` | `+0.034` | `-0.110` | `-0.137` | `-0.071` | `0.172` |
| `Tumor:EMT_REVERT_DIFF` | `+0.046` | `+0.058` | `+0.072` | `+0.059` | `0.026` |

## Normalization (`TMM`, `Quantile`) & Individual Vehicle Invariance (`H9`, `B_panel = 2000`)

| Specification | `H1` | `H2` | `H3` | `H4` | `H5` | Exact 5/5 Match |
|---|---|---|---|---|---|---|
| `Plain_DMSO_POOL` (Primary) | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | Primary |
| `TMM_DMSO_POOL` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |
| `Quantile_DMSO_POOL` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |
| `Plain_D_120` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |
| `Plain_D_125` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |
| `Plain_D_133` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |
| `Plain_No_Tr` | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | NOT_CONFIRMED | `True` |

## Key Forensic Diagnostics, Anomalies & Mandatory Scope Disclosures
- **Forensic Sample-QC Anomaly (`TU1_E_Hi` & `TU4_E_Hi` vehicle-like libraries)**: While zero column pairs are bit-for-bit duplicates across `10,296` pairs, `TU1_E_Hi` (`r=0.9973`, `rms=0.172` vs `TU1_D_120` — closer than `D_120 vs D_125` `0.248`, vs `rms=0.988` to `TU1_E_Lo`) and `TU4_E_Hi` (`r=0.9972`, `rms=0.175` vs `TU4_D_120` — closer than `D_120 vs D_125` `0.259`, vs `rms=0.627` to `TU4_E_Lo`) show complete absence of Entinostat pharmacodynamics despite strong `E_Lo` responses, driving inverted Tumor Entinostat dose-scaling (`E=0.61x`, vs `TU2/TU3/TU5` `rms(E_Hi,D_120)=0.43/0.62/0.73`).
- **Dose scaling (`SD(Hi)/SD(Lo)` across active genes)**: PBMC `Z=1.60x` (`r=0.753`), `E=1.93x` (`r=0.761`), `V=1.49x` (`r=0.873`), `P=1.29x` (`r=0.971`); Tumor `Z=1.02x` (`r=0.683`), `E=0.61x` (`r=0.901`), `V=1.03x` (`r=0.854`), `P=1.43x` (`r=0.951`).
- **Opposite-direction & internal cancellation signals under `Z_Hi`**: (a) PBMC `CYT_8` is suppressed (`Δ=-0.144`, `6/7` donors down, `p_sign_2s=0.0312`, `p_panel_2s=0.0040`, deepening to `-0.245` under TMM; driven by `GZMB=-0.578`); (b) inside PBMC `T_STEM_7`, `TCF7` drops in `7/7` donors (`-0.190`) while `TCF7L2` rises in `7/7` (`+0.413`); (c) Tumor `WNT_9` (`+0.097`, `5/5`, `p_2s=0.0625/0.0080`) is the only dual-significant `Z_Hi` Tumor panel; (d) in `H5` PBMC `ISG_IFN_12`, Donor `HD7` accounts for strong leverage (`Z_Hi=-0.785`, `V_Hi=-1.223`) and `Z_Hi` is negative only relative to `D_133` (`+0.571` above `No_Tr`), while positive vs `D_120`/`D_125`/`No_Tr`.
- **Composition shift (`TMM` factor diagnostics)**: PBMC TMM factors span `[0.613, 1.675]` (means: `No_Tr=0.962`, `D_120=0.982`, `Z_Hi=1.083`, `E_Hi=1.086`, `V_Hi=0.988`, `P_Hi=1.102`); Tumor TMM factors span `[0.894, 1.108]`. Under TMM, PBMC `Z_Hi` panels shift `~ -0.09..-0.11 log2` relative to Plain (`TREG_SUPP_6` `+0.057 -> -0.039`), indicating Plain's `64.2% UP` PBMC `Z_Hi` drift reflects composition scaling.
- **Exploratory `TU1..TU5` baseline lineage markers (`No_Tr` `log2(CPM+1)`)**: TU1(CDX2=0.0/TP63=0.6/CDH1=3.2/VIM=0.0), TU2(CDX2=0.0/TP63=6.7/CDH1=8.7/VIM=9.2), TU3(CDX2=4.6/TP63=0.1/CDH1=6.5/VIM=3.7), TU4(CDX2=1.1/TP63=0.1/CDH1=8.7/VIM=0.6), TU5(CDX2=2.0/TP63=0.0/CDH1=7.0/VIM=8.3).
- **Mandatory limitations**: (1) In vitro 5 h/day × 2 days intermittent washout exposure with single biological replicate per donor/line×condition (`n=7` PBMC donors, `n=5` tumor lines); (2) GEO omits explicit drug-to-DMSO dilution mapping (`D_120/D_125/D_133`) and `TU1..TU5` cell-line names (mitigated via primary `DMSO_POOL` + all-individual-vehicle sensitivities in `H9` + Table 5); (3) `panel_decile_null` and random-panel `IM-02` assume inter-gene independence (mitigated by the paired exact sign-flip gate, which accounts for gene-gene correlation within donors/lines); (4) Bulk PBMC RNA-seq mixes immune lineages; (5) Strictly non-clinical research audit.
