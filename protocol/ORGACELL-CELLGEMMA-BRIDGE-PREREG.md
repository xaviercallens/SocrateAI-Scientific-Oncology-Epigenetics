# Pre-registration: first OrgaCell x CellGemma x OrgaGemma loop on liver-metastasis Visium

Written 2026-12-07 by a language model (Claude), before any count matrix of the dataset below was
downloaded. Not human-checked. The owner asked: « integre deja le resultat meilleur, store les
donnees intermediaires et integre dans OrgaCell pour une premiere boucle ».

## What this loop is for
It is a **plumbing and rival-structure test**, not a discovery claim.
- CellGemma's signatures predict K562 (leukaemia) knockdown responses. The tissue here is breast
  cancer that has spread to the liver. There is no biological reason these signatures should help
  predict liver-metastasis spot expression. **A null result is the expected one.**
- OrgaGemma v2 makes no testable claim here: both sections are already liver metastases. Its
  breast-to-liver probability is written as an **annotation only**.
- Disclosure: the writer has read the result tables of D126 (`origin/main`, same two sections,
  same three target genes). These rules reuse D126's targets and cross-section design on purpose,
  so the arms below can be compared with it.

## Data
Zenodo record 18306028 (DOI 10.5281/zenodo.18306028, CC BY 4.0), 10x Visium human breast cancer
liver metastasis, sections `A_0069226` and `B_0069229`: `matrix.mtx.gz`, `features.tsv.gz`,
`barcodes.tsv.gz`, `tissue_positions.csv`. Only the metadata (licence, file names, sizes, MD5) was
read before these rules. Files go to an isolated directory; MD5s are checked against the record;
parsing runs with `python3 -I`.

Preprocessing, fixed: in-tissue spots only; counts per spot scaled to 10,000, then log1p. Genes
matched by symbol. Spot coordinates = array row/column in `tissue_positions.csv`.

## Cells (6)
Targets `ALB`, `ERBB2`, `CD8A`, each in both directions (`A -> B`, `B -> A`): fit on the source
section, predict the destination section.

## Leakage rules
- The target gene is removed from every predictor gene list and from every signature.
- Features are z-scored within each section separately (features only; the target is never scaled
  with destination information).
- No destination target value enters any feature or any fitting step.

## Arms (named after what they execute), all ridge regression, alpha chosen by 5-fold CV on the
source section from `logspace(-2, 4, 13)`
1. `NoModel_SourceMean`: predict the source mean everywhere.
2. `kNNLaplacianSmooth_HVG50_Ridge` (context only): the 50 most variable source genes (target
   excluded), each smoothed once on the spot kNN graph (k = 6, Gaussian weights, step 0.5), own
   spot value not added back.
3. `Spot_HVG50_Ridge`: the same 50 genes, raw.
4. `Spot_plus_kNNLaplacian_HVG50_Ridge`: arms 2 and 3 together (OrgaCell's spot + graph scale).
5. `Spot_kNN_plus_RandomSig180_Ridge`: arm 4 plus 180 scores from **random signatures**: each
   CellGemma signature with its gene weights permuted (seed fixed per knockdown).
6. `Spot_kNN_plus_ReplogleObsSig180_Ridge`: arm 4 plus 180 scores from the **observed** Replogle
   2022 K562 deltas of the same 180 knockdowns.
7. `Spot_kNN_plus_CellGemmaSig180_Ridge`: arm 4 plus 180 scores from the **CellGemma** signature
   bank v1 (`d840ec3`, sha256 `cd5c4ba4...`), each the average of its first 3 decodes (as in the
   verdict).

Signature score of spot s for knockdown k: sum over shared genes g of z(s, g) x w(k, g) / ||w(k)||,
where z is the within-section z-score of log expression and w the signature over CellGemma's scored
genes (target excluded).

The kNN graph and Laplacian follow OrgaCell's `spatial_pipeline_spec.py` (Organon commit `aea878f`,
MIT, sha256 `e1cfe90f...`), vendored with its attribution. A numpy version is used for speed and
must equal the vendored reference on a small random input in the self-test.

GUDHI topology and FGW transport are not in this first loop.

## Metrics and reporting
- Per cell: R² and Spearman rho on the destination section.
- Contrasts, in this order:
  1. CellGemma minus random signatures (arm 7 - arm 5).
  2. CellGemma minus observed signatures (arm 7 - arm 6).
  3. Observed minus random (arm 6 - arm 5).
  4. Arm 4 minus arm 3, and arm 2 minus arm 3.
- For each: mean and median difference, wins out of 6, the complement, and the worst cell.
- **Descriptive only.** With 6 cells, the smallest possible exact sign-test p is 1/2^6 = 0.016;
  no claim of significance is made, and these are patterns to examine, not findings.
- **Reading fixed in advance:** CellGemma signatures "carry information beyond their gene content"
  only if arm 7 beats arm 5 in at least 5 of 6 cells **and** in mean R². Anything else is reported
  as no evidence of transfer, which is the expected outcome.

## Stored intermediate data
The run writes to the data disk, with a manifest (sha256, shapes) committed to the repo:
- per section: the spot x gene log matrix restricted to used genes, coordinates, the kNN graph;
- the 3 x 180 signature score matrices per section;
- per cell and arm: predictions on the destination section.

## Order
1. This file is committed alone.
2. Code `sim/orgacell_cellgemma_bridge.py` with a synthetic self-test is committed.
3. Data are downloaded and MD5-checked.
4. One run. The facts file is written whatever the result.
