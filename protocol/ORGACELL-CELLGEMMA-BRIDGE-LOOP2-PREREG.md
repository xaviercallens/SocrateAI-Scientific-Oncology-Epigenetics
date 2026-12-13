# Pre-registration: second OrgaCell x CellGemma loop, with a level correction and a stronger random control

Written 2026-12-07 by a language model (Claude), before any loop-2 computation. Not human-checked.
The owner chose « deuxième boucle OrgaCell, avec une correction du niveau entre les deux coupes et en gardant
le témoin au hasard ».

## Same as loop 1 (`protocol/ORGACELL-CELLGEMMA-BRIDGE-PREREG.md`, result `8a839fd`)
These are unchanged from loop 1:
- the data (Zenodo 18306028, sections `A_0069226` and `B_0069229`, the same MD5s);
- the preprocessing;
- the 6 cells: ALB, ERBB2 and CD8A, each in both directions;
- the leakage rules;
- the spot, kNN and signature features;
- the signature bank v1 (sha `cd5c4ba4…`, 3-decode average);
- ridge regression with 5-fold CV on the source section.

The writer has seen loop 1's results. Loop 2 is therefore a second look at the same data, not an independent
test.

## Change 1: level correction, fixed in advance
- **What it does:** in each section, the target gene's log expression is z-scored separately, in the source
  section for training and in the destination section for scoring.
  - Models learn and predict the z-scored target.
  - The z-scoring parameters of the destination target are used **only to score**, never in any feature or fit.
- **What it means:** loop 1's R² was dominated by the difference in level between sections; this removes it.
  The loop now asks whether the *spatial pattern* of the target is predicted, not its level.
- **Primary metric:** R² on the z-scored destination target (`R2z`). Spearman is reported too.

## Change 2: a stronger random control
- 20 random-signature sets, instead of 1. Each is the CellGemma signatures with their gene weights permuted,
  with seeds 20261207 + 1000·j + i for set j and knockdown i.
- Each set gives one arm, `Spot_kNN_plus_RandomSig180_set{j}`.
- The rank of the CellGemma arm among the 21 values (CellGemma plus the 20 random sets) is computed per cell.

## Arms
1. `NoModel_ZeroZ` (predicts 0, the source mean in z units).
2. `Spot_HVG50_Ridge`.
3. `Spot_plus_kNNLaplacian_HVG50_Ridge`.
4. The 20 random-signature arms.
5. `Spot_kNN_plus_ReplogleObsSig180_Ridge`.
6. `Spot_kNN_plus_CellGemmaSig180_Ridge`.

## Reading, fixed in advance (descriptive only, 6 cells)
- **"CellGemma signatures carry information beyond their gene content"** only if the CellGemma arm ranks in the
  top 2 of the 21 (`R2z`) in at least 5 of 6 cells. Otherwise: **no evidence of transfer**, the expected
  outcome because of the tissue mismatch (K562 vs liver metastasis).
- **"Signature projections help"** (any kind) if the median of the 20 random arms beats arm 3 in at least 5 of
  6 cells.
- For each contrast: the mean, median, wins out of 6, the complement, and the worst cell. The smallest sign-test
  p is 1/64, so these are patterns, not findings.

## Order
1. These rules are committed alone.
2. The code `sim/orgacell_cellgemma_bridge_loop2.py`, with a self-test, is committed.
3. One run on the already-downloaded, MD5-checked files.
4. The facts file is written whatever the result. Intermediates (predictions and ranks) are stored on the
   data disk with their sha.
