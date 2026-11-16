Follow-up to the v3.0.0 negative result. Instruments the three open directions
plus a fourth the results called for. All findings from simulation.

## The question moved

v3 asked whether persistent homology is more **powerful** than a topology-free
baseline. It is not. The follow-up asked whether it is more **specific**.

| Single-cell condition | H₁ (TDA) | PC1–2 variance (baseline) |
|---|---|---|
| No structure (null) | 0.07 | 0.03 |
| **Linear gradient** — structure, **no loop** | **0.03** | **1.00** |
| Cycle, strong | **0.97** | 1.00 |

Specificity index (cycle minus gradient): **0.93 for H₁, 0.00 for the baseline.**
The baseline measures *some structure*; H₁ measures *a loop*.

## Direction status

- **D1 Mapper — closed.** 0.295 vs 0.470 for spectral clustering on the flare
  geometry Mapper claims (SE 0.040). But fabricates far less structure in noise:
  silhouette −0.04 vs +0.30.
- **D2 single cell — lands.** See above.
- **D3 multiparameter — open.** Software not stable enough for an honest test.
- **D4 generality — confirmed, widened.** 3 of 4 topology-free statistics also
  break under a non-exchangeable null. It is a simulation-design rule, not a TDA
  fragility.

Both completed directions converge: topological methods here **detect less, and
are wrong less often about what they detect**.

## Five flaws in our own protocols

Caught by the controls v3 mandates, all documented:

1. D2's first null destroyed depth-driven covariation as well as the signal —
   the v3 failure mode repeating in a one-sample design (FPR 1.00). The invalid
   script is kept in the repository because it documents the mode.
2. Mapper: DBSCAN ε at 2–3 where typical distances are 24.
3. Mapper: `projection=[0]` in KeplerMapper selects column 0 — an arbitrary
   gene — not PC1.
4. Mapper: connected components instead of community detection; the subgroup is
   a *branch*, not a separate component.
5. Mapper: 60 % of samples left uncovered were dumped into a catch-all group,
   destroying a partition whose nodes were perfectly pure.

Without the positive control we would have published a negative result caused by
our own code, four times over.

## Gate G0′

G0 required superiority **in power**; it remains uncleared and this study does
not clear it. But it was mis-specified.

> **G0′.** Establish a regime in which a topological descriptor distinguishes
> *two forms of structure* that a correlational statistic conflates, with
> verified calibration and a positive control.

The follow-up supplies one — loop against monotone gradient. Confirmation on
real annotated data is still required before any claim.

## Still pre-release

The three reasons from v3.0.0 stand: Lean proofs uncompiled, Dr Maurin's
sign-off pending, declarations incomplete.
