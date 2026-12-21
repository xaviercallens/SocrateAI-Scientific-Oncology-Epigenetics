# Loop 15 Results — Formal & Epigenetic Proof of Alcohol Impact on Cancer (3 Human 450K Cohorts, n = 409)

*Generated deterministically by `sim/loop15_alcohol_epigenetics_formal_replay.py` against pre-registration `protocol/PREREG-LOOP15-ALCOHOL-EPIGENETICS-FORMAL-2026-12-21.md` (commit `e0f20de`). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

Overall verdict is **MIXED** (**3/10 CONFIRMED**) across three independent human Illumina 450K (`GPL13534`) cohorts (`GSE110043` n = `94` whole blood, `GSE57853` n = `92` lymphocytes incl. `26` paired pre/post-cessation, `GSE70977` n = `223` oral rinse OPSCC cases & controls; `19957` common genome-wide background CpGs) plus the 19-theorem numerical oracle for `lean/AlcoholCancerModel.lean`. Target CpG QC disclosure: `GSE110043` omits `cg13729116` (`12/13` present, so `M1` uses `7/8` `LIU_ALC_8` and `M3` uses `10/11` `ALC_UNION_11` with matched random-panel sizes); `GSE57853` has `13/13` (`1/92` sample NA on `cg09935388`, median-imputed); `GSE70977` has `13/13` (`0` NAs).

## 1. Pre-Registered Hypotheses Summary (M1–M10)

| ID | Hypothesis | Key Metric(s) | Permutation / Panel / Model p | Verdict |
|---|---|---|---|---|
| **M1** | Whole-blood alcohol DNAm (`GSE110043`, n=94, sex-adj.; 7/8 `LIU_ALC_8`) | `LIU_ALC_8` `r=0.6003`, `AUROC=0.8579` (`[0.7744, 0.9290]`); `ATS_4` `r=0.0967`, `AUROC=0.5686` | `LIU p_perm=0.0005`, `p_panel=0.0005`; `ATS p_perm=0.1664` | **NOT_CONFIRMED** |
| **M2** | Lymphocyte replication (`GSE57853` T1 vs Ctrl, n=66, sex-adj.; 8/8 `LIU_ALC_8`) | `LIU_ALC_8` `r=0.5318`, `AUROC=0.8246` (`[0.7144, 0.9189]`); `ATS_4` `r=0.2205`, `AUROC=0.6345` | `LIU p_perm=0.0005`, `p_panel=0.0015`; `ATS p_perm=0.0425` | **NOT_CONFIRMED** |
| **M3** | Zero-refit cross-cohort epigenetic transfer (`10` common CpGs, L2 frozen) | `110043->57853 AUROC=0.9265` (`[0.8557, 0.9770]`, null `0.5804`); `57853->110043 AUROC=0.9538` (`[0.9088, 0.9877]`, null `0.5598`) | `p_panel=0.0005` / `0.0005` | **CONFIRMED** |
| **M4** | Paired epigenetic reversibility after stopping alcohol (`GSE57853` T2−T1, n=26) | `LIU_ALC_8 delta=-0.0896` (`t=-1.63`); `ATS_4 delta=0.0590` (`t=1.42`); acute `cg07375256 delta=0.8135` | `LIU p_sf=0.0555, p_pan=0.2749`; `ATS p_sf=0.9260, p_pan=0.8091` | **NOT_CONFIRMED** |
| **M5** | Beach 2026 chronic (`ATS_4`) vs acute (`cg07375256`) contrast | `GSE110043 dAUROC=-0.2159` (`[-0.3773, -0.0559]`); `GSE57853 dAUROC=0.0551` (`[-0.1288, 0.2397]`) | Paired 2,000-draw bootstrap 95% CI | **NOT_CONFIRMED** |
| **M6** | OPSCC cancer odds: alcohol dose & alcohol × smoking synergy (`GSE70977`, n=214) | Alcohol ordinal `OR=2.0058` (`[1.1918, 3.3756]`); 2×2 `OR_10=1.728`, `OR_01=1.523`, `OR_11=3.740`, `RERI=1.488` | `p_Wald=0.0088`, `FL p_perm_1s=0.0055` (`packyrs/10 OR=1.045`, `p=0.4745`) | **CONFIRMED** |
| **M7** | Cross-tissue blood→oral-rinse alcohol DNAm (`GSE70977`, n=214, adj.) | `LIU_ALC_8 r=0.1275`; `ATS_4 r=0.0255` | `LIU p_perm=0.0350, p_pan=0.0305`; `ATS p_perm=0.3608, p_pan=0.4948` | **NOT_CONFIRMED** |
| **M8** | Oral-rinse alcohol DNAm → OPSCC beyond self-report (`GSE70977`, n=214, adj.) | `LIU_ALC_8 r=-0.0469`; `ATS_4 r=-0.0917` | `LIU p_perm=0.4983, p_pan=0.7256`; `ATS p_perm=0.1899, p_pan=0.5062` | **NOT_CONFIRMED** |
| **M9** | Specificity: `cg05575921` (*AHRR*) smoking vs alcohol (`GSE70977`, n=214, adj.) | `packyrs r=-0.3069` vs `alcohol r=-0.1837` | `smk p_perm_1s=0.0005`; `alc p_perm=0.0050` | **CONFIRMED** |
| **M10** | Preflight (strict 13/13 all-3-cohort gate), confounding & 19/19 Lean 4 oracle | All-3 targets `12/13` (`GSE110043` `12/13`, `GSE57853` `13/13`, `GSE70977` `13/13`); `r(alc,packyrs)=0.3413`; Lean `19/19` | `p_perm=0.0005` | **NOT_CONFIRMED** |

## 2. Exploratory Per-Probe Hypomethylation Readout (Non-Confirmatory)

| Probe | `GSE110043` WB hypo `r_part` | `GSE57853` LC T1 hypo `r_part` | `GSE57853` Paired `T2−T1` hypo delta |
|---|---:|---:|---:|
| `cg02583484` | `+0.6761` | `+0.6973` | `-0.2085` |
| `cg03523740` | `+0.3899` | `+0.4872` | `-0.1257` |
| `cg04583842` | `-0.5787` | `-0.4609` | `-0.0205` |
| `cg04987734` | `-0.6160` | `-0.5589` | `+0.6584` |
| `cg05575921` | `+0.8019` | `+0.5786` | `-0.1026` |
| `cg05593667` | `+0.3166` | `+0.1519` | `-0.0447` |
| `cg06690548` | `+0.4504` | `+0.4829` | `-0.1497` |
| `cg07375256` | `-0.5083` | `-0.1901` | `+0.8135` |
| `cg09935388` | `+0.6471` | `+0.6465` | `-0.1934` |
| `cg11194994` | `+0.2216` | `+0.1789` | `-0.2447` |
| `cg11376147` | `+0.3941` | `+0.3205` | `+0.2270` |
| `cg13729116` | `QC-absent` | `+0.1916` | `-0.0664` |
| `cg16246545` | `+0.3491` | `+0.4438` | `-0.1039` |

## 3. Data Provenance (NCBI GEO Official FTP — `GPL13534` Illumina 450K)

| Cohort | File | Samples | Matrix Rows | Bytes | SHA-256 |
|---|---|---:|---:|---:|---|
| `GSE110043` | `GSE110043_series_matrix.txt.gz` | `94` | `448694` | `346829912` | `3f556b8547ddc4b8f7653be8db454566622708fa552e3ef6c0e1980eceb4d22c` |
| `GSE57853` | `GSE57853_series_matrix.txt.gz` | `92` | `485577` | `126911571` | `07baafe29f2462a101981246dc166588b3e966019a39919d1400309df54338ea` |
| `GSE70977` | `GSE70977_series_matrix.txt.gz` | `223` | `418811` | `760326918` | `4ec28d1fade403edd9b44c8f3f9875efbfb2242910a9618670c0e5acef3f3e8d` |
