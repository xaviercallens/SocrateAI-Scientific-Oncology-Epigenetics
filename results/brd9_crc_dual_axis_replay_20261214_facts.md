Feedback read: REV-2026-12-14-04 — changed: opened with Feedback read line (25-1), ran WT-only planted-signal feasibility (IM-01/16-13) and matched-control null/ceiling calibration (IM-02/19-14) before fixing thresholds, asserted every claim ID (R0–R5) and every verdict word in --selftest (IM-03/19-15, 25/25), scrubbed all host paths/identities from code/logs/JSON (IM-04/15-12), tested isolated -I -B and normal imports (13-11), tested constant-vector handling (11-2); not changed: instructions specific to ext/D packages, Lean, GPU, CellGemma, or OrgaSim-Topo do not apply to a CPU bulk RNA-seq article replay.

# Replay of a 2026 chromatin-remodelling paper (Qian et al., Clin Transl Med 2026, GSE324386): Brd9 knockdown and knockout specificity over Limch1/Rad51d-KO are confirmed (driven by Cdk4 and Cdkn1b), while the full MYC/cell-cycle, STAT1/IRF1/PD-L1, and JAK1/JAK2 mRNA claims are not confirmed in the deposited bulk RNA-seq (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Rules `protocol/BRD9-CRC-DUAL-AXIS-REPLAY-PREREG.md` (sha256 `9298e5812f8cf33b165191b75e3507e2bfe579f1e5e702f78fb469b1e15729f1`) and `protocol/AMENDMENTS.md` committed before the run (`ae238c9`); script `sim/brd9_crc_dual_axis_replay.py` (sha256 `a4c5fa0ca18e39a2a5c13d08974b179becadf8dc6dfb6ecbbbd5fc992f04e919`, self-test `25/25`); input `GSE324386_raw_count_matrix.csv.gz` (sha256 `142c712a7dabd2dacc64fe820efc9b2028373132c384bfac76053cc0c6658a5a`, 51,826 genes x 29 MC38 batch1 samples: 4 BKO, 18 WT, 4 LKO, 3 RKO). One run, one analysis, CPU-only. Paper: Qian C, Fu G, Fu Y, Li F, Shi X, et al., Clinical and Translational Medicine 2026 (Dec 2026), PMID 43159214, PMC13850867, [doi 10.1002/ctm2.70944](https://doi.org/10.1002/ctm2.70944).*

## Verdicts (rule written before the run)
Normalisation: `log2(CPM + 1)` across 51,826 genes (12,087 expressed in WT at mean CPM >= 1.0; matched-panel universe = 12,074 non-target expressed genes). Null controls: exact sample-label permutation (`C(22,4) = 7,315`, `p_floor = 0.000137`) and 2,000 expression-matched random gene panels (seed `20261214`, `p_floor = 0.000500`).

| Claim (paper's words, place) | Verdict | Key numbers (`log2(CPM + 1)` scale) |
|---|---|---|
| **R0** `Brd9` knockdown check (Fig. 1D) | **CONFIRMED** | `log2FC = -1.0504` (BKO `4.8475` vs WT `5.8979`), exact perm `p = 0.000137` (`1/7315`, on floor); Welch `p = 0.0855` |
| **R1** MYC/cell-cycle 6-gene axis: `-Myc, -Ccnd1, -Cdk4, -Cdk6, +Cdkn1a, +Cdkn1b` (Section 3.4, Fig. 3, Fig. S15C) | **NOT CONFIRMED** | composite `+0.2728` (threshold `+0.30`), `4/6` direction-matched; exact perm `p = 0.006152` (`45/7315`); matched random panels `p = 0.1344` (`268/2000`, null mean `+0.0355`, q95 `+0.3941`); WT planted power at `0.50` = `0.952` |
| **R2** STAT1/IRF1/PD-L1 3-gene axis: `-Stat1, -Irf1, -Cd274` (Sections 3.3 & 3.5, Fig. 2B, Fig. 4C/K, Fig. S20) | **NOT CONFIRMED** | composite `+0.0715` (threshold `+0.30`), `2/3` direction-matched; exact perm `p = 0.2872` (`2101/7315`); matched random panels `p = 0.4113` (`822/2000`, null mean `+0.0053`, q95 `+0.4635`); WT planted power at `0.50` = `0.940` |
| **R3** Combined 9-gene dual-axis composite (Abstract & Section 5, excluding `Brd9`) | **NOT CONFIRMED** | composite `+0.2057` (threshold `+0.30`), `6/9` direction-matched; exact perm `p = 0.013671` (`100/7315`); matched random panels `p = 0.1629` (`325/2000`, null mean `+0.0346`, q95 `+0.3171`); WT planted power at `0.50` = `0.996` |
| **R4** `Jak1` and `Jak2` mRNA largely unchanged (Section 3.5, Fig. 4F/I) | **NOT CONFIRMED** | `Jak1` `log2FC = +0.1508` (Welch `p = 0.4765`, within `|0.50|`); **`Jak2` `log2FC = +0.8017` (Welch `p = 0.001416`, outside `|0.50|`)** |
| **R5** Knockout specificity of `BKO` vs batch-matched `Limch1`-KO (`n=4`) and `Rad51d`-KO (`n=3`) on R3 composite | **CONFIRMED** | `BKO = +0.2057` vs `LKO = -0.0091` (`delta = +0.2148`, exact `p = 0.014286`, `1/70` on floor) and `RKO = -0.0273` (`delta = +0.2330`, exact `p = 0.028571`, `1/35` on floor); neither `LKO` (`p = 0.534`) nor `RKO` (`p = 0.591`) differs from `WT` |

## Per-gene table (all 9 primary targets, BH FDR across 9 genes)
| Gene | Expected sign | BKO vs WT `log2FC` | Matches direction | Welch `p` | 9-gene BH `q` | LKO vs WT `log2FC` | RKO vs WT `log2FC` |
|---|---:|---:|---|---:|---:|---:|---:|
| `Cdk4` | `-1` | `-0.7121` | yes | `0.000761` | `0.006849` | `+0.3355` | `+0.2428` |
| `Cdkn1b` | `+1` | `+0.8512` | yes | `0.021421` | `0.096395` | `-0.0741` | `-0.5421` |
| `Ccnd1` | `-1` | `-0.2466` | yes | `0.061093` | `0.157962` | `-0.1722` | `+0.1138` |
| `Cdk6` | `-1` | `-0.1287` | yes | `0.070205` | `0.157962` | `+0.0279` | `+0.2334` |
| `Cd274` | `-1` | `+0.2453` | **no** | `0.121976` | `0.219558` | `+0.0813` | `+0.2905` |
| `Myc` | `-1` | `+0.2244` | **no** | `0.151487` | `0.227230` | `-0.6830` | `-0.1664` |
| `Stat1` | `-1` | `-0.3859` | yes | `0.315098` | `0.405126` | `+0.1079` | `+0.5442` |
| `Irf1` | `-1` | `-0.0739` | yes | `0.605228` | `0.680882` | `+0.6289` | `+0.0082` |
| `Cdkn1a` | `+1` | `-0.0774` | **no** | `0.843547` | `0.843547` | `+0.3180` | `+1.5633` |

Comparator target checks: `Rad51d` in `RKO` vs `WT` `log2FC = -0.6506` (Welch `p = 0.0278`, knockdown confirmed); `Limch1` in `LKO` vs `WT` `log2FC = +0.0726` (Welch `p = 0.2073`, WT mean `0.0398` — unexpressed in WT as disclosed before the run).

## Reading
- **Verified positive findings (what holds in `GSE324386`)**: `Brd9` mRNA knockdown is strongly confirmed (`R0`, `log2FC = -1.0504`, exact `p = 0.000137`). Across the 9-gene dual-axis panel, `BKO` produces a real sample-level shift relative to `WT` (`R1` exact `p = 0.006152`, `R3` exact `p = 0.013671`) that is **specific to `Brd9` loss** and absent in both batch-matched CRISPR-Cas9 comparator knockouts (`R5` CONFIRMED: `BKO +0.2057` vs `LKO -0.0091` [`p = 0.0143`] and `RKO -0.0273` [`p = 0.0286`]). At the single-gene level, **`Cdk4` downregulation (`-0.7121`, BH `q = 0.00685`)** and **`Cdkn1b` (p27) upregulation (`+0.8512`, Welch `p = 0.0214`)** are strong, opposite in direction to `LKO`/`RKO`, and carry the cell-cycle signal.
- **Honest non-confirmations and opposite findings (what does NOT hold in `GSE324386`)**:
  1. Neither `Myc` (`+0.2244`, `p = 0.151`) nor `Cd274` / PD-L1 (`+0.2453`, `p = 0.122`) decreases in the deposited basal MC38 bulk RNA-seq; both trend slightly upward in `BKO`.
  2. Consequently, the `STAT1/IRF1/PD-L1` composite (`R2`, `+0.0715`) is null against both exact permutation (`p = 0.287`) and matched random panels (`p = 0.411`).
  3. Even on `R1` (`+0.2728`) and `R3` (`+0.2057`), the observed composites do **not** exceed 2,000 expression-matched random gene panels (`p_panel = 0.134` and `0.163`, null q95 = `+0.394` and `+0.317`): `Brd9` loss induces widespread transcriptome-scale shifts of similar magnitude across random expressed genes, so the 9-gene panel is not uniquely enriched over genome-wide background in this basal RNA-seq dataset.
  4. `Jak2` mRNA increases substantially in `BKO` (`+0.8017`, Welch `p = 0.00142`), contradicting "largely unchanged" (`R4` NOT CONFIRMED; `Jak1` alone stays within `|0.50|` at `+0.1508`).
- **Pre-run feasibility & control ceilings (`IM-01`, `IM-02`)**: WT-only `plant = 0.00` full-rule pass rate = `0.000` across R1–R3; WT-only `plant = 0.50` full-rule power = `0.952` (R1), `0.940` (R2), `0.996` (R3). Thus the `NOT CONFIRMED` verdicts on R1–R3 are NOT artefacts of underpowering for `>= 0.50` log2FC effects.

## What was not checked
Protein abundance (Western blots), phosphorylation ratios (`p-STAT1/STAT1`, `p-Rb/Rb`), surface PD-L1 flow cytometry, IFN-γ-stimulated transcriptional responses, ChIP-qPCR at `Myc`/`Stat1` promoters, human CRC TMA / TCGA-COAD analyses, CT26/HCT116 lines, FHD-609 / AMX-883 degraders, and in vivo mouse anti-PD-1 efficacy (none deposited in `GSE324386`).

## Limits
Small knockout group (`n = 4` BKO, `4` LKO, `3` RKO vs `18` WT); R5 exact permutation floors sit at `0.0143` (`1/70`) and `0.0286` (`1/35`), both attained on the floor so finer ranking is impossible; `Limch1` is essentially unexpressed in WT MC38 (`mean log2(CPM+1) = 0.040`), making `LKO` closer to a CRISPR editing control than a loss-of-function perturbation; basal unstimulated cells may under-represent IFN-γ-inducible `Stat1`/`Cd274` transcripts; bulk `log2(CPM + 1)` Welch/permutation contrasts differ from DESeq2 negative-binomial shrinkage.

## Improvement-loop assessment (Loop 1, `LL-47` / `IM-01..IM-06`)
- `IM-01` (feasibility before threshold): held (`WT`-only pilot gave power `0.94–0.996` at `0.50` log2FC and caught in advance that per-gene all-9-BH would have had only `0.09` power).
- `IM-02` (control ceiling before run): held (`WT`-only null pilot caught that matched random panels alone are slightly anti-conservative at `0.116` on co-regulated cell-cycle genes, motivating conjunction with exact permutation where full-rule null rate = `0.000`).
- `IM-03` (every claim ID & verdict word in `--selftest`): held (`25/25` assertions covering `R0..R5` and all four verdict words; caught a subtle bug in the constant-vector test before the run).
- `IM-04` (zero private paths/identities): checked across script, log, JSON, and facts file (`0` hits).
- **Methodological takeaway carried into Loop 2**: `GSE324386` shows why running **both** sample-label permutation (`p_exact = 0.006–0.014`) and expression-matched random gene panels (`p_panel = 0.134–0.163`) is indispensable: in a broad chromatin-remodeller knockout (`Brd9`), sample permutation proves a real perturbation happened while matched random panels test whether the authors' *specific named gene set* stands out above transcriptome-wide drift. Carry both dual-null controls + explicit `p_floor` disclosure into Loop 2.
