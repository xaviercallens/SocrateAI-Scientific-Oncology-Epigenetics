Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line (28-1), applied IM-07 full-file non-empty numeric completeness preflight on all 55,335 rows x 12 columns (0 bad rows; zero parse failures on launch), ran control-only feasibility (IM-01/16-13) and ceiling checks (IM-02/19-14) across 18 balanced mixed-control splits before fixing thresholds, asserted every claim ID (R0, R1, R2, R3, R4a, R4b) and every verdict word in --selftest (IM-03/19-15, 22/22), scrubbed all host paths/identities (IM-04/15-12), disclosed exact C(6,3)=20 permutation p_floor=0.0500 in advance, tested isolated -I -B and normal imports (13-11), and tested constant-gene handling (11-2); not changed: instructions specific to ext/D packages, Lean, GPU, CellGemma, or OrgaSim-Topo do not apply to a CPU bulk RNA-seq article replay.

# Replay of a 2026 epigenetic-reader paper (Mahmood, Szyf, Rabbani et al., Transl Oncol Dec 2026, GSE317591): siMbd2 knockdown (rank #1), KCC-07 7-gene marker program (7/7, matched panels p 0.0005), genome-wide KCC-07 vs siMbd2 divergence (Spearman rho +0.046), and Fig. 5D 5/5 directional pattern are confirmed (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Rules `protocol/MBD2-KCC07-BREAST-REPLAY-PREREG.md` (sha256 `e329448f34097a24e2f39c1793e5e6d899b93df60e4bcd547bbd8d56675d83d9`) and `protocol/AMENDMENTS.md` committed before the run (`f1243c0`); script `sim/mbd2_kcc07_breast_replay.py` (sha256 `ac5728881bb2ed736b3f876ccdd2365f46fa5edf6c7c4706b9f8090e3ce3b3f1`, self-test `22/22`); input `GSE317591_Genes.RawCounts.csv.gz` (sha256 `57f4ca726716c8eca9e2ccdf518b6474e33e16c2c0495bf84af57425576a90e1`, `55,335` rows x `12` libraries in murine `PyMT-R221A` breast cancer cells: 3 DMSO, 3 KCC-07, 3 Scramble, 3 siMbd2; `IM-07` preflight `0` bad rows). One run, one analysis, CPU-only. Paper: Mahmood N, Dumas O, Arakelian A, Szyf M, Rabbani SA, Translational Oncology 2026 (Dec 2, 2026; 103137), PMID 43125741, PMC13852938, [doi 10.1016/j.tranon.2026.103137](https://doi.org/10.1016/j.tranon.2026.103137).*

## Verdicts (rule written before the run)
Normalisation: `log2(CPM + 1)` across `12,710` expressed genes (control mean CPM >= 1.0; matched-panel universe = `12,700`). Differential expression: empirical-Bayes moderated t (`d0 = 4.0`, BH FDR across expressed genes). Null controls for R2: `2,000` expression-matched random 7-gene panels (`p_floor = 0.000500`) and exact `C(6,3) = 20` sample-label permutations (`p_floor = 0.0500`, disclosed before the run). Control-only pre-run null DEG ceiling = `0.0` (max `0`); R2 null full-rule pass rate = `0.000`, planted `0.50` power = `1.000`.

| Claim (paper's words, place) | Verdict | Key numbers (`log2(CPM + 1)` scale) |
|---|---|---|
| **R0** `siMbd2` knocks down `Mbd2` ("most significantly downregulated gene") and `Plau` (`log2FC = -0.74`) (Fig. 5C, Table S5) | **CONFIRMED** | **`Mbd2` rank #1 genome-wide** (`log2FC = -1.1446`, `mod_p = 7.79e-07`, `mod_q = 0.00668`); `Plau` `log2FC = -0.6489` (`mod_p = 0.00443`) |
| **R1** `KCC-07` vs DMSO yields net upregulation (`768` up vs `333` down = `69.8%`, Fig. 2B) | **NOT CONFIRMED** | Direction/share match (`41` up vs `16` down = **`71.93%` up**, binomial `p = 0.00126`), but `n_deg = 57` sits below our pre-registered `200` cutoff under conservative `log2(CPM+1)` moderated-t (`d0 = 4`) |
| **R2** `KCC-07` 7-gene marker program (`+Polk, +Cdk18, +Plk3, +Xdh, +Cnnm2, +Mx2, -Postn`; Fig. 3D, 5A, 5D) | **CONFIRMED** | composite **`+0.9591`**, **`7/7` direction-matched**; matched random panels `p = 0.000500` (`0/2000`, on floor; null mean `+0.0370`, q95 `+0.2594`, max `+0.6328`); exact `C(6,3)` perm `p = 0.0500` (`1/20`, on floor) |
| **R3** `siMbd2` vs Scramble yields ~2x more downregulated than upregulated DEGs (`44` DEGs, Fig. 5C) | **NOT CONFIRMED** | `38` DEGs (`20` down vs `18` up = `52.63%` down, binomial `p = 0.871`); at nominal `p < 0.01`, `41` down vs `50` up |
| **R4a** `KCC-07` and `siMbd2` induce distinct transcriptional signatures (Fig. 5D) | **CONFIRMED** | Across all `12,710` expressed genes, continuous **Spearman `rho = +0.0459`** (`Pearson r = +0.0628`), `0` shared DEGs at moderated `q < 0.05` & `|log2FC| > 0.5` |
| **R4b** Fig. 5D 5-gene exact directional pattern (`Xdh, Cnnm2, Mx2` up in both; `Hook1, Mest` opposite) | **CONFIRMED** | **`5/5` exact match** (`Xdh +0.532 / +0.534`; `Cnnm2 +0.493 / +0.891`; `Mx2 +0.745 / +1.844`; `Hook1 +0.578 / -0.510`; `Mest +1.016 / -0.834`) |

## Per-gene table (all 11 named genes across `KCC-07` vs DMSO and `siMbd2` vs Scramble)
| Gene | Role in paper | `KCC-07 vs DMSO` `log2FC` (`mod_p`, `mod_q`) | `siMbd2 vs Scramble` `log2FC` (`mod_p`, `mod_q`) |
|---|---|---:|---:|
| `Mbd2` | siRNA target (R0) | — | **`-1.1446`** (`7.79e-07`, `0.00668`, rank #1) |
| `Plau` | MBD2-activated target (R0) | — | **`-0.6489`** (`0.00443`, `0.120`) |
| `Postn` | Shared down target (R2, Fig. 5A) | **`-2.7589`** (`9.76e-05`, `0.0400`) | — |
| `Plk3` | KCC-07 DNA-damage/p53 marker (R2, Fig. 3D) | **`+1.1425`** (`0.00940`, `0.211`) | — |
| `Polk` | KCC-07 replication-stress marker (R2, Fig. 3D) | **`+0.5280`** (`0.0228`, `0.276`) | — |
| `Cdk18` | KCC-07 replication-stress marker (R2, Fig. 3D) | **`+0.5152`** (`0.0280`, `0.295`) | — |
| `Xdh` | Fig. 5D concordant up (R2, R4b) | **`+0.5320`** (`0.0131`, `0.236`) | **`+0.5337`** (`0.000177`, `0.0449`) |
| `Cnnm2` | Fig. 5D concordant up (R2, R4b) | **`+0.4926`** (`0.0237`, `0.278`) | **`+0.8906`** (`9.40e-05`, `0.0362`) |
| `Mx2` | Fig. 5D concordant up (R2, R4b) | **`+0.7448`** (`0.00181`, `0.108`) | **`+1.8435`** (`0.00492`, `0.127`) |
| `Hook1` | Fig. 5D opposite directions (R4b) | **`+0.5782`** (`0.0146`, `0.243`) | **`-0.5104`** (`4.10e-05`, `0.0355`) |
| `Mest` | Fig. 5D opposite directions (R4b) | **`+1.0163`** (`0.000648`, `0.0717`) | **`-0.8338`** (`1.58e-06`, `0.00668`) |

## Reading
- **Four strong verified positive findings (`R0`, `R2`, `R4a`, `R4b`)**:
  1. Genetic `siMbd2` knockdown is cleanly verified (`R0`: `Mbd2` is rank #1 genome-wide at `-1.1446`, `q = 0.00668`; `Plau` drops `-0.6489`, `p = 0.00443`).
  2. The 7-gene `KCC-07` marker program (`R2`) matches direction on **7/7** genes (`composite = +0.9591`), crushing all `2,000` expression-matched random panels (`p_panel = 0.000500`, `0/2000`, null max `+0.6328`) and attaining exact `1/20` permutation rank, led by strong `Postn` repression (`-2.759`, `q = 0.040`) and `Plk3` induction (`+1.143`).
  3. Crucially for epigenetic drug discovery, **`R4a` confirms that `KCC-07` and `siMbd2` diverge transcriptome-wide even continuously without any DEG threshold (`Spearman rho = +0.0459`, `Pearson r = +0.0628` across `12,710` genes)**, and **`R4b` confirms all `5/5` Fig. 5D directional relations** (`Xdh, Cnnm2, Mx2` up in both; `Hook1, Mest` up in `KCC-07` yet sharply down in `siMbd2`).
- **Two honest non-confirmations (`R1`, `R3`)**:
  - Under `R1`, the upregulated proportion (`41/57 = 71.93%`, `p = 0.00126`) closely tracks the paper's `69.8%` (`768/1101`), so the `NOT CONFIRMED` verdict reflects our stricter DEG count cutoff (`>= 200`) under conservative `log2(CPM+1)` moderated-t vs DESeq2 negative-binomial shrinkage — NOT a contradiction of the upregulation bias.
  - Under `R3`, however, `siMbd2` shows a near-50/50 balance (`20` down vs `18` up, `52.6%`, `p = 0.871`; nominal `p < 0.01`: `41` down vs `50` up), so the paper's "nearly twice as many downregulated" claim does not reproduce under `log2(CPM+1)` moderated-t.

## What was not checked
In vitro proliferation/invasion/cell-cycle/apoptosis assays, MBD2 Western blot, BioPlex PPI network, `MMTV-PyMT` germline KO primary tumors (ref [9]), Fischer 343-gene p53 enrichment list, and in vivo mouse tumor growth/metastasis/biochemistry (none in `GSE317591`).

## Limits
Small sample size (`n = 3` per group) puts the exact permutation floor at `p_floor = 0.0500` (`1/20`); empirical-Bayes `log2(CPM+1)` moderated-t (`d0 = 4`) is more conservative than DESeq2 on `n = 3` vs `3`; `DMSO` vs `Scramble` vehicle controls alone differ by `869` DEGs (making within-vehicle contrasts mandatory); single murine breast cancer cell line (`PyMT-R221A`).

## Improvement-loop assessment (Loop 3, `REV-2026-12-14-07` / `IM-01..IM-07`)
- **`IM-07` (full-file non-empty numeric completeness preflight)**: **HELD** — verified all `55,335 x 12` numeric cells (`0` bad rows) BEFORE writing the rule; script succeeded on first launch with zero parse errors.
- **`IM-01`..`IM-04`**: all **HELD** (control-only feasibility `1.000` power / `0.000` null rate; `22/22` selftest covering every claim ID and every verdict word; `0` private strings).
- **Methodological lesson carried into Loop 4**: On `n = 3 vs 3`, `log2(CPM+1)` moderated-t finds far fewer global DEGs (`57`) than DESeq2 (`1,101`) while matching the direction ratio (`71.9%` vs `69.8%`); therefore in Loop 4 (`GSE330748`, `n = 28` samples across paired normal/polyp/tumour tissues!), calibrate DEG-count thresholds conservatively or prefer scale-invariant directional composites & exact/Monte Carlo permutation tests with larger `n`.
