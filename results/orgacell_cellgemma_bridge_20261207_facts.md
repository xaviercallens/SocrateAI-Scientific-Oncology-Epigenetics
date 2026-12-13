# First OrgaCell x CellGemma x OrgaGemma loop: plumbing works, no evidence of transfer (as expected)

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

- Rules: `protocol/ORGACELL-CELLGEMMA-BRIDGE-PREREG.md` (`f6cbfb7`, committed before download).
- Code: `sim/orgacell_cellgemma_bridge.py` (`e9d27a5`, self-test 10/10), run once.
- Result: `orgacell_cellgemma_bridge_20261207_result.json`.
- Data: Zenodo 18306028 (CC BY 4.0), 10x Visium breast cancer liver metastasis. Sections
  `A_0069226` (1,184 in-tissue spots) and `B_0069229` (1,869 spots), 18,082 genes. All 8 MD5s
  matched the record.
- CellGemma: signature bank v1 (`d840ec3`, sha `cd5c4ba4…`), 180 K562 knockdowns, average of 3
  decodes. MODEL PREDICTION, probably in training. 7,222 of its scored genes are in the Visium data.
- OrgaCell: kNN graph and Laplacian smoothing from Organon `aea878f` (MIT, vendored, sha-checked);
  the numpy version equals the reference in the self-test.
- Disclosure: the writer had read D126's result tables (same sections, same targets) before writing
  the rules.

**Descriptive only.** 6 cells (3 target genes x 2 directions). The smallest possible sign-test p is
1/64. Patterns to examine, not findings.

## Pre-registered reading: no evidence of transfer (the expected outcome)
CellGemma signatures minus random signatures of the same weights (arm 7 - arm 5):

| metric | mean | median | wins / 6 | complement | worst cell |
|---|---|---|---|---|---|
| R² | **−0.044** | −0.006 | 3 | 3 | ERBB2 A→B (−0.265) |
| Spearman | **−0.007** | −0.010 | 1 | 5 | CD8A B→A (−0.025) |

## Other contrasts (Spearman first: it ignores the level shift described below)

| contrast | Spearman mean (wins/6) | R² mean (wins/6) |
|---|---|---|
| CellGemma minus observed Replogle signatures | −0.002 (3) | −0.049 (1) |
| observed Replogle minus random signatures | −0.005 (3) | +0.005 (3) |
| spot + kNN-smoothed minus spot only | +0.004 (2) | −0.061 (2) |
| kNN-smoothed only minus spot only | +0.004 (1) | −0.130 (2) |

1. **Signatures carry nothing specific here.** CellGemma, observed K562 and random signatures do
   equally well. This is consistent with the tissue mismatch: K562 knockdown responses say nothing
   specific about liver-metastasis spots.
2. **Rival structure found: any 180 genome-wide projections help ERBB2.** Adding 180 signature scores
   of any kind raises ERBB2's Spearman from about 0.47 to 0.49–0.59. Random signatures do as well as
   CellGemma's. The gain comes from extra genome-wide summary features, not from the knockdown
   content. Any later claim that "signatures help" must beat random signatures.
3. **The kNN smoothing adds nothing in this setting.** Note that with OrgaCell's step 0.5, the
   smoothed feature keeps half of the spot's own value, so arm 2 is not purely context.
4. **R² is dominated by a level shift between sections.** Even the no-model arm has R² down to
   −1.26 (ALB A→B), because ALB and ERBB2 are expressed at different levels in the two sections
   (ALB detected in 43 % vs 84 % of spots). A cross-section level correction would be a design change
   for a later loop, not a fix to this one.
5. **CD8A is nearly empty** (1 % and 9 % of spots detected); every arm is near 0.

## OrgaGemma v2 (annotation only)
Breast primary to liver: 0.347 of metastases in MSK-MET. Both sections are already liver
metastases, so this loop cannot test it.

## Stored intermediate data
`orgacell_bridge_runs/run_e9d27a5/bridge_intermediate.npz` on the data disk (sha256
`1e26cd32…`, 52 arrays): coordinates, kNN degree per spot, the three 180-signature score matrices per
section, and every arm's predictions per cell. These are the inputs for the next loop.

## Next loop (proposal, not run)
- Use a cell context that matches CellGemma: a blood or K562-like tissue, or signatures recomputed
  for liver cells, before expecting any transfer.
- Always keep the random-signature arm.
- Add a per-section level correction, fixed in advance.
