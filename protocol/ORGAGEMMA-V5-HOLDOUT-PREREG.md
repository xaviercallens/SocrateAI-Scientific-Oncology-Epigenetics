# OrgaGemma v5: the instability-only model on the 4,675 held-out MSK-MET patients (pre-registration)

*Registered on 2026-12-10, on the owner's word « enregistre les 2, même un faible gain est bon car on fera évoluer ». Written by a language model (Claude) from package `D235` (merged, PR #342). Not human-checked.*

## Status
- **Registered, not run.** `0` of the `4,675` held-out patients have been read for this question. The split is the one of `#285` (`msk_met_2021`, `25,775` samples, `10,655` training, `4,675` held-out; `D235` checked `0` cell-count discrepancies against `results/orgagemma_v4_subtype_20261208.json`).
- Source: `results/ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit.json`, key `holdout_protocol_spec`, frozen below. sha256 of `json.dumps(spec, sort_keys=True, separators=(',', ':'))` = `9c0f3715fb44299068fa2e3019ff138e185335675a09a02619890ad4b24eea41`.

## Why
Inside the training patients, a model with no genes (TMB, FGA and MSI, ranked within primary site, and MSI status) did better than the curated 65-gene panel, and matched random 65-gene panels kept `72.8 %` of the curated gain. The held-out patients answer whether the instability model beats the current baseline (`H00_OrgaGemma_v4_Subtype_EB20`) on patients never used.

## Frozen specification
```json
{
 "baseline_comparator": "H00_OrgaGemma_v4_Subtype_EB20",
 "bootstrap": {
  "draws": 10000,
  "n_patients": 4675,
  "seed": 20261209
 },
 "curated_65_vs_instability_only_status": "REJECTED_DOMINATED_IN_TRAIN",
 "hyperparameters": {
  "cal_fraction": 0.25,
  "lam_pan": 6.0,
  "lam_prim": 10.0,
  "temp_grid": [
   0.05,
   1.25,
   25
  ]
 },
 "joint_pass_criteria": {
  "auroc": "delta_within_auroc > 0 and bootstrap_95ci_lo > 0",
  "brier": "delta_mean6_brier < 0 and bootstrap_95ci_hi < 0",
  "reliability_guard": "delta_reliability <= 0.25 * max(delta_resolution, 0)"
 },
 "n_curated_genes_selected": 0,
 "n_holdout_evaluated_here": 0,
 "protocol_id": "ORGAGEMMA-V5-HOLDOUT-PREREG-D235",
 "rejected_curated_65_panel_reference": [
  "ACVR2A",
  "AKT1",
  "ALK",
  "APC",
  "AR",
  "ARID1A",
  "ATM",
  "AXIN1",
  "BAP1",
  "BRAF",
  "CCND1",
  "CCNE1",
  "CDK4",
  "CDK6",
  "CDKN2A",
  "CHEK2",
  "CTNNB1",
  "CUL3",
  "EGFR",
  "ERBB2",
  "ESR1",
  "FAT1",
  "FBXW7",
  "FGFR1",
  "FGFR2",
  "FGFR3",
  "HRAS",
  "IDH1",
  "KEAP1",
  "KMT2D",
  "KRAS",
  "LATS1",
  "LATS2",
  "MDM2",
  "MDM4",
  "MET",
  "MTOR",
  "MYC",
  "MYCN",
  "NF1",
  "NF2",
  "NFE2L2",
  "NOTCH1",
  "NOTCH2",
  "NOTCH3",
  "NRAS",
  "PBRM1",
  "PIK3CA",
  "PIK3R1",
  "PTEN",
  "RB1",
  "RET",
  "RNF43",
  "SETD2",
  "SMAD2",
  "SMAD3",
  "SMAD4",
  "STK11",
  "TCF7L2",
  "TGFBR2",
  "TP53",
  "TSC1",
  "TSC2",
  "VHL",
  "YAP1"
 ],
 "secondary_diagnostic": "Compare Curated_65_H20 minus Instability_Only_H20 on the same bootstrap to test whether adding Curated_65 remains detrimental or null out-of-sample.",
 "selected_instability_covariates": [
  "Q_TMB_within_primary",
  "Q_FGA_within_primary",
  "Q_MSI_within_primary",
  "MSI_Instable"
 ],
 "selected_single_model": "Instability_Only_H20",
 "status": "PROSPECTIVE_PROPOSAL_AWAITING_OWNER_APPROVAL_INTO_PROTOCOL"
}
```

## Decisions fixed here, before any outcome is read
- **One primary verdict:** the joint pass criteria above (AUROC gain with bootstrap lower bound above 0, Brier gain with upper bound below 0, reliability guard), `10,000` draws, seed `20261209`, `4,675` patients.
- **A small gain counts.** The owner's word: any gain whose interval excludes zero is a pass and will be developed; the size is reported as it is.
- **Secondary, descriptive:** curated 65 minus instability-only on the same bootstrap.
- **Preflight (`D235`, inside training, `200` subsamples of `4,675`):** expected AUROC gain `+0.0429` (SE `0.0052`, MDE80 `+0.0145`), joint power `0.995`. Training estimates are optimistic; the held-out gain may be smaller.
- Code: a run script in `sim/` with a `--selftest`, committed before the run; its sha256 goes into `protocol/AMENDMENTS.md` before the first held-out outcome is read.

## Limits
One institution (MSK), one panel family (IMPACT). Instability measures predict metastatic patterns partly through cancer type; the comparison is within primary site, as in `#285`.
