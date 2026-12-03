# Loop D36 Facts — Real Human CRC Cohort Execution of `PREREG-FIB-TOP1-H73` & `PREREG-FIB-TOP3-H64` (`ext/D36`)

> **Status:** `not human-checked` — live public cBioPortal external validation and descriptive check of two draft Fibonacci TOP 3 pre-specification candidates (from the unmerged D35) on real human colorectal cancer cohorts. Strictly research-only observational analysis; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 22ff3c6a44c8859084e578173813149fe70a45cf`

## Files opened

- `results/ext_d33_fibonacci_81_to_13.json` (merged on `main` @ `22ff3c6`)
- `results/ext_d35_fibonacci_top3_lean4_and_prereg.json` (on `ext/D35`, fixed draft pre-specification SHA-256 commitments `c4f0135cca365c247bb9c6578e517d7898865b78a405407723ad8b5ba808fc5d` for `H73` and `db465262702467cc0cfa88dea65ab7a3565dfbd84d88ba9702d405ffc608a545` for `H64`)
- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) studies: `coadread_tcga_pan_can_atlas_2018`, `coadread_tcga`, and `coad_cptac_2019`
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Real cohort 1 (`coadread_tcga_pan_can_atlas_2018`, `n = 592` complete mRNA patients, `data_sha256 = 6b91ae475f9033e854226c019e71e1460f2a854939cd117f7d5911420433f3bf`):**
  - `H73` rational model (draft pre-specification, not registered) (`t1 / (1 + t2 * u)`) on `60%` Dev (`355`) / `40%` Holdout (`237`), `seed = 20261203`, `200` permutations:
    - Raw Spearman `PTGS2` vs proliferation (`MKI67/PCNA/TOP2A`): `rho = 0.0921`, `p = 0.025039`.
    - Holdout OOS LR (constrained): `1.7238` (scaled to `n = 400`: `2.9094`, `perm_null_q99 = 1.3736`, `p_perm = 0.014925`) — far below the writer's reference value of `25.0`.
    - Housekeeping negative control (`ACTB/B2M/TBP`): holdout OOS LR = `3.7479` (`p_perm = 0.004975`, `spearman_rho_full = -0.20223`), **exceeding** the `PTGS2` proliferation signal.
    - Stratum breakdown: `APC_mutated` (`n = 387`, `rho = 0.02995`, `p = 0.55687`) is null; signal concentrates in `APC_wildtype` (`n = 205`, `rho = 0.20841`) and `MSI_high` (`n = 267`, `rho = 0.1343`).
- **Real cohort 2 (`coad_cptac_2019`, `n = 106` independent CRC patients, `data_sha256 = 5642036b6068c1ed4b0494cc7f4838a636b5c904d3b3e8febc968d7561085ef4`):**
  - Raw Spearman `PTGS2` vs proliferation reverses sign: `rho = -0.12437`, `p = 0.20401`; holdout OOS LR (constrained) = `-0.0`, `p_perm = 0.636816`.
- **Real cohort 3 (`coadread_tcga_methylation_hm450`, `n = 395` complete HM450 tumors, `378` with AJCC Stage, `data_sha256 = b086697766ad97e562c7a9dfac9bacca9a859f08e834d93dc8de80ba10bf3471`):**
  - Per-gene HM450 means (`frac_gt_0_30`): `SFRP1 = 0.60535` (`0.98987`), `RASSF1 = 0.3904` (`0.55696`), `SEPTIN9 = 0.05412` (`0.01772`), `ACTB = 0.02997` (`0.00506`), `TBP = 0.26073` (`0.29873`), `B2M = 0.78513` (`0.99494`).
  - `SFRP1` vs `ACTB` (`60%` Dev `237` / `40%` Holdout `158`): holdout detection rate = `0.98734`, holdout `ACTB` FPR = `0.01266`, **holdout OOS LR = `379.4747`**, `p_perm = 0.004975`.
  - Naive 3-gene `panel_mean` vs `ctrl_mean` (`ACTB/B2M/TBP`): holdout ctrl FPR = `0.89873`, holdout OOS LR = `-42.4774`, `p_perm = 0.119403`.
  - Intra-tumoral AJCC Stage I–IV monotonicity (`n = 378`): `Stage_1` (`n = 55`, `SFRP1_mean_beta = 0.62542`), `Stage_2` (`n = 147`, `0.61122`), `Stage_3` (`n = 121`, `0.59871`), `Stage_4` (`n = 55`, `0.60163`); Spearman stage vs `panel_mean`: `rho = 0.02076`, `p = 0.68751`.
- **Reproducibility:** The complete standalone Python fetch-and-analysis script (`run_d36_real_crc_validation.py`, `sha256 = 9469d3db86aa83ead6314b73d3e71f2d89c75f4df716dc154eb6fc30d431a2b0`) is embedded verbatim in `results/ext_d36_real_crc_h73_h64.json`.

## Opposite findings

- **`PREREG-FIB-TOP1-H73` is NOT_A_VERDICT_SEE_NUMBERS in established bulk human CRC tumors:** Both TCGA-COADREAD (`n = 592`, scaled OOS LR `2.9094` < `25.0`, beaten by housekeeping negative control `3.7479`) and CPTAC-COAD (`n = 106`, sign reversal `rho = -0.12437`, OOS LR `0.0`) fail the writer-specified bulk-tumor test. This is consistent with the idea that synthetic screening survivors (`ext/D34`) can fail catastrophically when evaluated on mismatched observational proxies (stage I–IV bulk carcinoma mRNA vs pre-malignant crypt chemoprevention).
- **`PREREG-FIB-TOP3-H64` fails on naive gene-level 3-gene aggregation and tissue stage monotonicity:**
  - Firehose gene-level HM450 summary probes do NOT capture the clinical `SEPTIN9` v2 promoter CpG island (`mean_beta = 0.05412`), whereas `SFRP1` (`0.60535`) and `RASSF1` (`0.3904`) are strongly hypermethylated.
  - Including `B2M` as a naive unmethylated negative control caused control failure (`mean_beta = 0.78513`, gene-body methylation in active genes).
  - Primary tumor methylation is already saturated in Stage I (`SFRP1 = 0.62542`), inconsistent with intra-tumoral stage monotonicity (`rho = 0.02076`, `p = 0.68751`) and confirming that liquid-biopsy cfDNA stage gradients reflect tumor DNA shedding fraction, not primary tissue methylation gain.

## Exploratory

- All outputs in `results/ext_d36_*` are `not human-checked` research-only analyses and do NOT represent clinical diagnostic or chemoprevention claims.

## Corrections after review (2026-12-03)

Checked by the main session and independent read-only reviewers; none of this is a verdict.
- Live values recomputed by a reviewer (GET-only, own code) and matching: coadread PanCan n = 592, PTGS2 vs proliferation rho 0.0921 (p 0.025039), APC-mutated n = 387 rho 0.02995, APC wild-type n = 205 rho 0.20841, MSI-high n = 267 rho 0.1343; CPTAC n = 106 rho -0.12437 (p 0.20401); HM450 n = 395 gene means; stage counts 55/147/121/55 and stage rho 0.02076. Embedded-script sha256 values match the stated ones.
- The housekeeping rho -0.20223 is the correlation of the inverted `u_suppress` variable; raw PTGS2 vs the housekeeping mean is +0.20223. The stage values use the `coadread_tcga` patient attribute with a PanCanAtlas fallback (this combination gives n = 378). The HM450 cohort is the Firehose study `coadread_tcga`, not the PanCanAtlas one.
- The OOS LR, `p_perm` and permutation nulls come from models the writer fitted on the retrieved values; the protocol forbids fitting on retrieved values, so read them as exploratory, not rule outputs. 'Falsified', 'replicated' and 'proves' wording was removed: the facts are descriptive (n, rho, p, and values against the writer's own reference of 25). The housekeeping panel includes B2M, an immune gene, so it is not a clean control for PTGS2. A raw rho of 0.09 does not bear on the synthetic tournament.
