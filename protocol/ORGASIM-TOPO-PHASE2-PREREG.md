# OrgaSim-Topo phase 2: geometric methods against their plain baselines, on three untouched cohorts (pre-registration)

*Registered on 2026-12-10, on the owner's word « enregistre les 2, même un faible gain est bon car on fera évoluer ». Written by a language model (Claude) from package `D234` (merged, PR #341). Not human-checked.*

## Status
- **Registered, not run.** No outcome of the three cohorts has been read; `D234` read their metadata only (sample counts, modalities).
- Source of the specification: `results/ext_d234_orgasim_topo_phase2_baseline_null_split_prereg.json`, key `phase2_protocol_spec`, frozen below byte for byte. sha256 of `json.dumps(spec, sort_keys=True, separators=(',', ':'))` = `22cc2dcc6698fb62ada3f480df2aa236607d54b02fa7287e6816855b29029d32`.

## Why
Four packages (`D230` to `D233`) showed no gain of curvature, flow, sheaf or transport over a plain baseline. `D234` showed by simulation that `D232`'s passes came from choosing and testing edges on the same graph (Type I `1.000` unsplit, `<= 0.030` with a 50/50 split). This test asks the question once, properly: on fresh cohorts, with the baseline as the null and selection separated from evaluation.

## Frozen specification
```json
{
 "human_outcomes_evaluated": 0,
 "protocol_id": "ORGASIM-TOPO-PHASE2-PREREG-D234",
 "status": "PROSPECTIVE_PROPOSAL_AWAITING_OWNER_APPROVAL_INTO_PROTOCOL",
 "target_cohorts": [
  "bll_target_gdc",
  "coadread_dfci_2016",
  "ccrcc_sjuh_2023"
 ],
 "test_p1_counterfactual_50_50_split": {
  "d232_retrospective_disclosure": "D232 ranked unweighted MI-k5 edges ascending by (ORC, BF, edge) and removed top k=3 on the full graph.",
  "k_remove": 3,
  "pass_rule": "One-sided Half B patient bootstrap p <= 0.05 (95% CI of Drop_ORC - Drop_EB > 0) AND BH-FDR q <= 0.05.",
  "primary_metric": "Delta_ORC_vs_UnweightedBetweenness = delta_lam2(ORC_HalfA -> HalfB) - delta_lam2(UnweightedEdgeBetweenness_HalfA -> HalfB)",
  "secondary_metrics": [
   "delta_surv_orc_HalfB",
   "B=200 degree-sum-matched random 3-edge null on Half B"
  ],
  "split_rule": "Deterministic 50/50 split on sorted PATIENT_ID within stratum (even index -> Half A selection, odd index -> Half B evaluation)."
 },
 "test_p2_boundary_sheaf_and_random_panel": {
  "p2a_ricci_flow": "RicciFlow_Cut - ExprDissim_Cut directly on same data (boundary recall, boundary AUROC, Fiedler ARI at q=20%).",
  "p2b_sheaf": "O(d)_Sheaf - Scalar_Laplacian (E_lap - E_sheaf and K=3 diffusion contrast) fit on Half A, tested on Half B.",
  "p2c_ll16_random_30gene_panel": "Curated 30-gene panel vs B=200 quantile-bin expression/frequency-matched random 30-gene panels (#335 flag >= 50.0%)."
 },
 "test_p3_conformal_delta": {
  "pass_rule": "Paired 5-fold/bootstrap 95% CI strictly < 0 AND Winkler(Topo) < Winkler(Binary_NoTopo).",
  "primary_metric": "Delta_matched_W_over_Marg = W/Marg(Topo) - W/Marg(Binary_NoTopo) at exact matched cov=0.900 (C0 width denominator)"
 }
}
```

## Decisions fixed here, before any outcome is read (they complete the specification; they do not change it)
- **Primary tests:** `P1` (`Delta_ORC_vs_UnweightedBetweenness`, 50/50 split) and `P3` (`Delta_matched_W_over_Marg`), in each cohort where the modality exists. Family: these primary tests over the three cohorts; BH-FDR `q <= 0.05` across the family, as `P1`'s rule states, and the same family for `P3`.
- **`P2a`, `P2b`, `P2c` are descriptive**, reported with their nulls, not pass criteria.
- **A pass is a gain over the baseline, however small**, if its interval excludes zero and it survives the family correction. The owner's word: a small gain is welcome and will be developed, so the size is reported, not thresholded.
- **Power reservation (from `D234`'s simulation, planted effects, not external):** power `0.92` at `n = 1,000` for `P1`; `0.74` at `n = 600`. `coadread_dfci_2016` (`619` samples) is the weakest cohort. A null there is "not shown", not "absent".
- Seed and split: as in the specification (deterministic split on sorted `PATIENT_ID`). Code: a run script in `sim/` with a `--selftest`, committed before the run; its sha256 is written into `protocol/AMENDMENTS.md` before the first outcome is read.

## Limits
Simulated power only; the planted effect size is the writer's choice, not a published estimate. Three cohorts of different modalities; a pass in one is a lead for the next cohort, not a claim.
