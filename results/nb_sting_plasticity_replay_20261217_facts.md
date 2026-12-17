# Facts: Loop 11 replay — ADRN/MES cell-state plasticity, DNMT1 inhibition (GSK-3484862), and cGAS-STING (diABZI) competence in neuroblastoma (GSE316865)

*Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Feedback read: REV-2026-12-14-07.*

## Provenance
- **Article**: Di Giulio S, Schirano R, Salerno D, Manfredi C, Sibilio P, ..., Thiele CJ, Veschi V, Giannini G (32 authors), *EMBO Reports* 2026 (online 2026-12-05), "Cell state plasticity defines STING pathway competence in neuroblastoma". PMID `43143519`, `doi:10.1038/s44319-026-01001-1`.
- **Dataset**: GEO `GSE316865` (`PRJNA1405377`, public 2026-12-11, Illumina NovaSeq 6000 `GPL24676`, Salmon v1.10.1, GRCh38 rel. 109), `40` libraries (`10` arms × `4` biological replicates) across `LAN-1`, parental `SK-N-SH`, and isogenic `SK-N-MYC`.
- **Pre-run lock commit**: `73f6402c2189388d38036fee61d3d0b4df187a8c` (rule + frozen script committed before execution; zero rule changes).
- **Preregistration**: [`protocol/NB-STING-PLASTICITY-REPLAY-PREREG.md`](../protocol/NB-STING-PLASTICITY-REPLAY-PREREG.md) (SHA-256 `7064976df4748ab5239272cfb0915c65ae4537dcf4df1173e49a2e44a5697e05`).
- **Frozen script**: [`sim/nb_sting_plasticity_replay.py`](../sim/nb_sting_plasticity_replay.py) (SHA-256 `bb0421d290466d247cf01b3c629df56af3e9670089f60830056a835c7efdda55`, `--selftest` `180/180` checks).
- **Machine-readable output & log**: [`results/nb_sting_plasticity_replay_20261217_result.json`](nb_sting_plasticity_replay_20261217_result.json), [`results/nb_sting_plasticity_replay_20261217_log.txt`](nb_sting_plasticity_replay_20261217_log.txt).
- **Pinned input SHA-256s** (all verified by script):
  - `GSE316865_raw_counts.txt.gz`: `cc715017eba72fecb1e0d730b19f2b53b32b93a1654b29cf100c09a50dad8939`
  - `GSE316865_series_matrix.txt.gz`: `a10b62e8df438ba5e52e5b5e0f65da4d93599155caeb684afba6f34043c6defc`
  - `hgnc_complete_set.txt`: `40c6b8be5076a51627fad2ce94a7d3b454d02eeae29a235548b1d73834bca4ea`
- **`IM-07` integrity**: `62,330` rows × `40` columns, `0` bad rows, `0` duplicates, `19,205` HGNC-approved protein-coding genes (`94.86%–97.71%` of reads; total library size `17,743,910`–`27,261,938`, median `20,901,178`), `13,231` pooled `mean CPM >= 1.0`, `17,793` nonzero. Zero-count target gene (disclosed pre-run): `SYCP1`.
- **Single-run disclosure**: executed once; no parameter, gene list, threshold, or normalization changed after viewing results.

## Pre-registered verdicts summary (`9/10 CONFIRMED`, `1/10 NOT CONFIRMED`, `0 REFUTED`, `0 INCONCLUSIVE`)

All effects are in `log2(CPM + 1)` units (`n = 4` replicates/arm; `seed = 20261217`). Exact 4v4 permutation has `C(8,4) = 70` partitions (`p_floor = 0.01429`); exact `2×2` within-stratum interaction permutation has `4,900` partitions (`p_floor = 0.000204`). Matched-panel null uses `B = 2,000` distinct expression-matched protein-coding panels (`p_floor = 0.00050`).

| Claim | Test / primary contrast | Primary estimate (`95%` boot CI) | Rival 1 (`p_exact`) | Rival 2 (`p_panel`, `random_share`) | Rival 3 / notes | Verdict |
|---|---|---|---|---|---|---|
| **R0a** | Construct checks: `STING1(S3-S1)` & `MYCN(S7-S5)` | `STING1 +7.988` (`0.00 → 7.99`, `q=3.33e-13`); `MYCN +8.287` (`0.00 → 8.29`, `q=1.11e-16`) | `0.01429` & `0.01429` | n/a (single-gene) | `MYCN(S1-S5) = +10.472` | **CONFIRMED** |
| **R0b** | Baseline `MES_MINUS_ADRN_20` (`S5-S1` & `S5-S7`) | `+8.5627` `[+8.5132,+8.6121]`; `+6.7692` `[+6.7143,+6.8206]` | `0.01429` & `0.01429` | `0.0005` (`-0.17%`); `0.0005` (`-1.37%`) | `gmean -0.1475`, `-0.2260` | **CONFIRMED** |
| **R0c** | `GSK-3484862` PD: `CTA_DEMETH_8(S9-S7)` | `+1.8362` `[+1.6994,+1.9547]` (`CTA7 +2.0986`) | `0.01429` | `0.0005` (`+9.40%`) | `HK -0.0994`, `WRONG -0.0555` | **CONFIRMED** |
| **R1** | Baseline `STING1` & `PROXIMAL_STING_2` (`S5-S1` & `S5-S7`) | `STING1 +5.616` (`q=2.91e-16`) & `+4.980` (`q=6.22e-14`); `PROX2 +2.6924` & `+2.4696` | `0.01429` (all 4) | `PROX2` `0.0230` (`-1.45%`) & `0.0040` (`-7.47%`) | `CGAS` flat/opposite (`-0.23`, `-0.04`) — see nuance below | **CONFIRMED** |
| **R2** | MES `diABZI` `ISG_IFN_12`: `S6-S5` & 2×2 interactions vs `LAN-1`, `SK-N-MYC` | `S6-S5 +4.1431` `[+4.0973,+4.1847]`; `int_LAN1 +4.1464`; `int_MYC +4.1412` | `0.01429`; `0.00612` (`30/4900`); `0.00755` (`37/4900`) | `0.0005` (`+2.55%`, `+2.96%`, `+2.64%`) | `S2-S1 -0.0033`; `S8-S7 +0.0019`; `HK -0.1265`; `WRONG -0.0015`; margins `+4.017`, `+4.142` | **CONFIRMED** |
| **R3** | Strict ADRN refractoriness despite `STING1` OE (`ISG_IFN_12`, `S4-S3` vs `S6-S5`) | `S4-S3 +1.3832` `[+1.3643,+1.4041]` (`33.4%` of `SK-N-SH`); `SH - LAN1+ = +2.7599` | `S4-S3 0.01429`; `diff 0.04388` (`215/4900`); `int_OE 0.00612` (`30/4900`) | `S4-S3 0.0005` (`+0.43%`); `diff 0.0005` (`+3.61%`) | Fails `< +0.50` strict refractoriness bar **and** `>= 50%` robust-rescue bar (`33.4%`) → **partial rescue**; tonic `S3-S1 = +0.0342` | **NOT CONFIRMED** |
| **R4a** | `GSK-3484862` baseline `STING1(S9-S7)` | `+2.180` (`0.64 → 2.82`, `q=9.42e-10`) | `0.01429` | `PROX2 0.0065` (`+4.45%`) | `CGAS +0.336` (`q=0.035`); `MYCN -0.01` (`q=0.92`) | **CONFIRMED** |
| **R4b** | `GSK-3484862` × `diABZI` synergy on `ISG_IFN_12` `(S10-S9)-(S8-S7)` | `S10-S9 +4.3921` `[+4.3465,+4.4332]`; `int_GSK +4.3903` `[+4.3330,+4.4419]` (`106.0%` of `SK-N-SH`) | `0.01429`; `int 0.00755` (`37/4900`) | `0.0005` (`+1.22%`, `+1.30%`) | Basal `S9-S7 = +0.2899` (`p_panel=0.2279`, `rshare=+57.65%`); `S10-S7 = +4.6820`; `SH - GSK = -0.2491` | **CONFIRMED** |
| **R5** | Cross-loop `OncoGraph` `MHCI_APM_6` under `diABZI` | `S6-S5 +1.3096` `[+1.2525,+1.3619]`; `int_LAN1 +1.3178`; `int_MYC +1.2270` | `0.01429`; `0.00571`; `0.01429` | `0.0005` (`+3.53%`, `+4.39%`, `+4.45%`) | `S2-S1 -0.0083`, `S8-S7 +0.0826`; `S9-S7 +1.1661` (`p_panel=0.0035`); `S10-S9 +1.0858` (`p_panel=0.0040`; total `+2.2519`) | **CONFIRMED** |
| **R6** | Cross-loop `OncoGraph` frozen `STROMA_6` in pure tumor cells (`S5-S1` & `S5-S7`) | `+7.3039` `[+7.2784,+7.3338]`; `+4.3911` `[+4.3448,+4.4353]` | `0.01429` & `0.01429` | `0.0005` (`-2.61%`); `0.0005` (`-3.44%`) | `S9-S7 +1.2186` (`p_panel=0.0010`); `0` CAFs present | **CONFIRMED** |

*Note on exact `2×2` interaction p-values and bootstrap CIs:* Conditioning on the unique true partition (`1/70`) of the responding stratum (`S6-S5` or `S10-S9`), `da_obs - db >= da_obs - db_obs` holds whenever `db <= db_obs` (`30/70` partitions with `db <= -0.0033` for `S2-S1`; `37/70` with `db <= +0.0019` for `S8-S7`), yielding exact `p = 30/4900 = 0.00612` and `37/4900 = 0.00755`. When both strata share a nonzero main effect (e.g., `R3` `SH - LAN1+`), independent within-stratum permutation is conservative (testing the joint sharp null `delta_A = delta_B = 0`). Naive percentile bootstrap CIs at `n = 4`/arm summarize replicate spread (they do not gate any verdict).

## Locked secondary readouts & transcriptome-wide DEG counts

### Transcriptome-wide DEGs (`mean CPM >= 1.0`, `n = 13,231` protein-coding genes, EB moderated-t `q < 0.05`)
| Contrast | `|log2FC| > 1.0` (up / down / total) | `|log2FC| > 0.5` (up / down / total) |
|---|---|---|
| `S3 - S1` (`LAN-1 STING+ DMSO - STING- DMSO`) | `1 / 0 / 1` | `1 / 0 / 1` |
| `S2 - S1` (`LAN-1 diABZI - DMSO`) | `0 / 0 / 0` | `0 / 1 / 1` |
| `S4 - S3` (`LAN-1 STING+ diABZI - DMSO`) | `17 / 0 / 17` | `32 / 1 / 33` |
| `S6 - S5` (`SK-N-SH diABZI - DMSO`) | `174 / 49 / 223` | `601 / 332 / 933` |
| `S8 - S7` (`SK-N-MYC diABZI - DMSO`) | `0 / 0 / 0` | `3 / 0 / 3` |
| `S9 - S7` (`SK-N-MYC GSK348 - DMSO`) | `470 / 39 / 509` (`92.3%` up) | `1,079 / 548 / 1,627` |
| `S10 - S9` (`SK-N-MYC GSK348+diABZI - GSK348`) | `86 / 0 / 86` | `178 / 24 / 202` |
| `S10 - S7` (`SK-N-MYC GSK348+diABZI - DMSO`) | `606 / 75 / 681` | `1,277 / 754 / 2,031` |
| `S5 - S1` (`SK-N-SH - LAN-1`, DMSO) | `2,472 / 3,089 / 5,561` | `3,953 / 4,654 / 8,607` |
| `S5 - S7` (`SK-N-SH - SK-N-MYC`, DMSO) | `1,594 / 2,436 / 4,030` | `2,812 / 4,282 / 7,094` |

### `STING_IFN_CORE_4` (paper Fig. 2D: `IFNB1, CCL5, CXCL10, ISG15`)
- `S6 - S5`: `+2.3211` (`p_exact = 0.01429`, `p_panel = 0.0005`, `rshare = +2.54%`)
- `S2 - S1`: `+0.0243` (`p_exact = 0.21429`, `p_panel = 0.1819`)
- `S8 - S7`: `+0.1037` (`p_exact = 0.01429`, `p_panel = 0.0060`)
- `S4 - S3`: `+1.0588` (`p_exact = 0.01429`, `p_panel = 0.0005`, `45.6%` of `SK-N-SH`; `int_STING_oe = +1.0344`, `p_exact = 0.01143`) — carried almost entirely by `ISG15` (`+4.14`), while `IFNB1 (+0.00)`, `CCL5 (+0.08)`, and `CXCL10 (+0.01)` remain flat.
- `S9 - S7` (basal GSK348): `+0.5427` (`p_exact = 0.01429`, `p_panel = 0.0490`, `rshare = +21.75%`)
- `S10 - S9` (GSK348 + diABZI): `+2.5273` (`p_exact = 0.01429`, `p_panel = 0.0005`; `int_GSK = +2.4236`, `p_exact = 0.01429`).

### `MES_CORE_10` and `ADRN_CORE_10` decomposition (including `GSK-3484862` cell-state shift)
- `S5 - S1`: `MES_CORE_10 = +3.7310`, `ADRN_CORE_10 = -4.8316`.
- `S5 - S7`: `MES_CORE_10 = +2.1096`, `ADRN_CORE_10 = -4.6596`.
- `S9 - S7` (`GSK-3484862`): `MES_CORE_10 = +0.5508` (`p_panel = 0.0050`), `ADRN_CORE_10 = -0.2566` (`p_panel_ge = 0.9855`, downward tail `p_panel_le = 0.0150`), combined `MES_MINUS_ADRN_20 = +0.8074` (`11.9%` of the `6.7692` `SK-N-SH - SK-N-MYC` gap). `S3 - S1` (`STING1` OE): `MES +0.0057`, `ADRN -0.0221`.

### Negative-control panels (`HK_NEG_10` and `WRONG_OBJECT_10`)
- Within-line perturbation contrasts: `|HK_NEG_10| <= 0.1265` (`S6-S5 -0.1265`, `S9-S7 -0.0994`, `S2-S1 +0.0442`, `S4-S3 +0.0245`, `S10-S9 +0.0132`, `S8-S7 +0.0021`); `|WRONG_OBJECT_10| <= 0.0555` across all 6 perturbation contrasts.
- Between-line DMSO contrasts: `HK_NEG_10` `S5-S1 = +0.3593` and `S5-S7 = +0.3156` (small CPM compositional offset across unrelated/divergent lines; tiny relative to `MES-ADRN` `+8.56`/`+6.77` and `STROMA_6` `+7.30`/`+4.39`); `WRONG_OBJECT_10` `S5-S1 = -0.1311`, `S5-S7 = -0.0942`.

## Opposite findings, nuances, and exploratory single-gene observations

1. **`R3` (`NOT CONFIRMED`) — partial rescue in `LAN-1 STING+`, not complete refractoriness (exploratory decomposition of pre-logged genes)**:
   - The transfection itself is exceptionally clean (`S3 - S1`: `1 up / 0 down` DEG, `STING1 +7.988`, tonic `ISG_IFN_12 = +0.0342` `p_exact = 0.0571`, `STING_IFN_CORE_4 = +0.0590` `p_exact = 0.0429` — negligible tonic transfection baseline ceiling).
   - Upon `diABZI` (`S4 - S3`), `ISG_IFN_12` rises `+1.3832` (`p_exact = 0.01429`, `p_panel = 0.0005`, `rshare = +0.43%`, `17 up / 0 down` DEGs) — roughly one-third (`33.4%`) of `SK-N-SH` (`+4.1431`, gap `+2.7599`, `p_exact = 0.04388`, `p_panel = 0.0005`).
   - *Exploratory observation (not pre-registered):* among the 8 of 12 `ISG_IFN_12` genes pre-logged individually in `result.json`, `LAN-1 STING+` strongly induces canonical direct/early IRF3-responsive ISGs (`ISG15 +4.14`, `q = 9.0e-11`; `IFIT1 +3.84`, `q = 6.0e-11`), while the 4 unlogged `ISG_IFN_12` members (`IFIT2, IFIT3, MX2, OAS2`) jointly account for the remaining `+8.19` of the `12 × 1.3832 = +16.60` `log2FC` sum. By contrast, secondary STAT1/2-IRF7 amplification and chemokine genes stay flat (`STAT1 +0.01`, `STAT2 +0.07`, `IRF7 -0.13`, `OAS1 +0.00`, `RSAD2 +0.00`, `CCL5 +0.08`, `CXCL10 +0.01`, `MX1 +0.33`, `CD274 -0.04`, `IL6 +0.00`, `CXCL8 +0.00`), and `MHCI_APM_6` shows only a minimal (though nonzero) shift (`+0.0869` vs `SK-N-SH +1.3096`, `p_exact = 0.0429`, `p_panel = 0.0260`, led by `B2M +0.32`). This points to a testable downstream-amplification block hypothesis rather than total failure of exogenous STING1 engagement.
2. **`CGAS` is silent/opposite in `R1`**:
   - Untreated `CGAS` is near zero in all three lines (`S1 = 0.28`, `S5 = 0.05`, `S7 = 0.09` `log2(CPM+1)`): `S5 - S1 = -0.23` (`q = 1.1e-3`, opposite direction), `S5 - S7 = -0.04` (`q = 0.38`). `R1` is driven solely by `STING1` (`S1 = 0.00`, `S5 = 5.62`, `S7 = 0.64`), matching the authors' GEO `!Series_summary` caveat (*"STING, and occasionally also cGAS"*; quoted verbatim in locked `PREREG.md` under R1, where it was labeled next to the abstract claim). Note that `diABZI` activates `STING1` directly, bypassing `CGAS`.
3. **`ENPP1` and `NT5E` (`CD73`) co-express with MES (`SK-N-SH`) — cross-link to `D3_cGAS_STING_ENPP1_Paradox`**:
   - Baseline `ENPP1` (`S5 = 7.49` vs `S1 = 0.00`, `S7 = 0.00`, `q <= 1.3e-16`) and `NT5E` (`S5 = 9.56` vs `S1 = 0.41`, `S7 = 4.42`, `q <= 3.7e-15`) are massively elevated in `SK-N-SH` and barely changed by `GSK-3484862` (`ENPP1 +0.16`, `NT5E +0.29`). Because `diABZI` is a non-CDN STING agonist, it bypasses ENPP1-mediated cGAMP hydrolysis; endogenous cGAMP or CDN agonists could behave differently (exploratory observation).
4. **Confounded comparison between `STING1` OE (`LAN-1`) and `GSK-3484862` (`SK-N-MYC`)**:
   - `GSE316865` does **not** include `LAN-1 + GSK-3484862` or `SK-N-MYC + STING1` OE. Thus, comparing `106.0%` `ISG_IFN_12` restoration in `SK-N-MYC + GSK-3484862` against `33.4%` in `LAN-1 STING+` is confounded by genetic background (`SK-N-MYC` is an isogenic `SK-N-SH` derivative with higher baseline `STING1 = 0.64` vs `LAN-1 = 0.00`). Whether `GSK-3484862` restores full `diABZI` competence in `LAN-1` remains untested here.
   - Moreover, even inside `SK-N-MYC + GSK-3484862`, `S10 - S9` yields fewer total DEGs (`86 up / 0 down` at `|lfc| > 1`) than `SK-N-SH` `S6 - S5` (`174 up / 49 down`), and several proinflammatory/co-stimulatory genes show smaller acute `diABZI` induction (`IL6 +0.07` vs `+1.24`, `CD40 +0.01` vs `+0.50`, `CD274 +0.68` vs `+1.47` — though final post-treatment `CD274` in `S10` [`3.85`, from `S9 = 3.17`] slightly exceeds `S6` [`3.65`, from `S5 = 2.18`]), even though `ISG_IFN_12` (`+4.3921` vs `+4.1431`), `CCL5` (`+3.74` vs `+2.51`), `MX1` (`+7.86` vs `+1.49`), and `MHCI_APM_6` (`+1.0858` on top of `+1.1661` basal `= +2.2519`) match or exceed `SK-N-SH`.
   - Basal `GSK-3484862` (`S9 - S7`) produces strong derepression asymmetry (`470 up / 39 down`), restores `CTA_DEMETH_8` (`+1.8362`, e.g. `MAGEA4 +4.27`, `MAGEA1 +3.03`, `DAZL +2.91`, `MAEL +1.83`, `CTAG1B +1.49`), and does **not** silence `MYCN` (`-0.01`, `q = 0.92`) or fully convert `SK-N-MYC` to MES (`MES-ADRN +0.8074`, `11.9%` of gap). Its basal `ISG_IFN_12` shift (`+0.2899`) is **not** panel-specific (`p_panel = 0.2279`, `random_share = +57.65%`), distinguishing weak basal viral mimicry from the potent `diABZI` synergy (`+4.3903`, `p_panel = 0.0005`).
5. **`IFNB1` and `IFNL1` are near zero at 15 h**:
   - Even in `SK-N-SH` (`S6 - S5`), `IFNB1` moves from `0.00` to `0.13` and `IFNL1` `+0.12` (consistent with transient early-peak IFN-β kinetics prior to the 15 h harvest).
6. **`STROMA_6` is not purely CAF-restricted across malignancies (`R6`)**:
   - All 6 genes of the frozen Loops 7–10 `STROMA_6` panel are strongly higher in pure `SK-N-SH` vs `LAN-1` and `SK-N-MYC` (`POSTN +9.54/+9.54`, `FAP +7.01/+3.13`, `COL1A1 +8.36/+6.63`, `COL3A1 +9.43/+1.30`, `FN1 +5.97/+4.00`, `VIM +3.51/+1.75`) with **zero fibroblasts present**. In epithelial CRC (Loop 9), `STROMA_6` is largely stromal/CAF-associated; in neural-crest-derived neuroblastoma, it reflects the tumor-intrinsic MES lineage state and must not be interpreted as fibroblast fraction in bulk tumors without deconvolution.
7. **General limits**: in vitro bulk mRNA only (`3` cell lines, `n = 4/arm`, single 15 h `diABZI` timepoint); no DNA methylation sequencing, protein phosphorylation, NK-cell killing, or clinical outcome data are deposited in `GSE316865`. Research only.
