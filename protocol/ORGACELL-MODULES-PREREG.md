# Pre-registration: fresh spleen sections, then knockdown signatures against known gene modules (OrgaCell x CellGemma loop 5)

Written 2026-12-07 by a language model (Claude), before any fit on the fresh sections. Not human-checked.
Research only. No clinical claim. Proposal: `docs/PROPOSITIONS-MODELES.md`, section 14 (improvement loop).

## Why this loop
Loop 3 (`results/orgacell_tissue_match_20261207_facts.md`) read "generic": measured knockdown signature sets beat
their gene-relabelled copies in spleen and liver, with no advantage for the cell line that matches the tissue.
The proposal's rule for that case, written before loop 3, is to compare with known gene modules. Loop 3's spleen
effects were also tiny and near the threshold, so the first step is to see them again on sections never read.

## What has been read so far
- Loop 3's result on other sections (MPN1, MPN2, the two control spleens, marrow, liver).
- Sizes of five fresh myelofibrosis spleen sections: spots, genes, depth. No fit, no target value, no result.
- The run code `sim/orgacell_modules_run.py` (sha256 `05b2c766…`), the engine `sim/orgacell_tissue_match.py`
  (sha256 `be259d8c…`) and the module reader `sim/gene_modules.py` (sha256 `94a021f8…`) were written and
  self-tested on synthetic sections before this file. They have not been run on a real section.

## Data, fixed
| tissue | sections (public Visium, filtered matrices) | usable spots | median genes per spot | role |
|---|---|---|---|---|
| `spleen_mpn_fresh` | GEO GSE332563: MPN3, MPN5, MPN6 (myelofibrosis) | 4,866 / 4,860 / 4,989 | 1,972 / 1,554 / 1,130 | primary; never read before |
| `liver_metastasis` | Zenodo 18306028: A_0069226, B_0069229 | 1,182 / 1,814 | 4,176 / 1,165 | secondary; used in loops 1 to 3 |

- **Section rule, fixed before the sizes were used for anything else** (`protocol/AMENDMENTS.md`, 2026-12-07): the
  first three fresh sections in GEO order with a median of at least 1,000 genes per usable spot. MPN4 (636 genes
  per spot) is left out. MPN7 and CTRL3 stay unread as a reserve.
- Spots, values and gene symbols as in loop 3: under tissue, at least 100 counts, log1p of counts per 10,000,
  upper-case symbols, first of duplicates kept.
- sha256 of every file is in `SHA256SUMS.txt` beside the data and is copied into the result file. GEO publishes no
  checksum and no explicit licence for this series; use is local.

## Signatures and modules, fixed
- `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`), unchanged: 152 knockdowns × 6,449 genes; measured `k562_obs`,
  `hepg2_obs`, `jurkat_obs`; and `k562_cellgemma` (MODEL PREDICTION, probably in training). 6,129 of the 6,449
  genes are present in the fresh sections.
- **Known modules:** the 50 MSigDB Hallmark gene sets, release 2023.2.Hs (file sha256 `8ff1f036…`, CC BY 4.0;
  Liberzon et al. 2015). 4,384 genes, 32 to 200 per set; 4,182 are present in the fresh sections. A set is used as
  a 0/1 membership vector over all its genes.

## Method, fixed
The test of loop 3, unchanged (same engine constants, same seeds): for every ordered pair of sections, the 10
top-variance genes of the source section are targets; a ridge model fitted on the source section predicts each
target in the destination section; the gain of a signature set is the R² with baseline + signature features minus
the R² with the baseline alone; the statistic is the mean gain over the 60 cells (6 ordered pairs × 10 targets);
the null is 199 copies of the set with gene names permuted once per copy (seeds 20261208 + j);
p = (1 + number of copies with a statistic at least as large) / 200.

Two baselines:
- **plain**: 50 top-variance genes and their spatially smoothed values, as in loop 3;
- **with modules**: the same, plus the 50 Hallmark scores (projection of the spot's z-scored expression on each
  set's membership vector, target gene removed, z-scored). The module scores are in the baseline for the real set
  and for every copy alike.

## Primary questions, in this order
**Question 1, replication (3 tests, Bonferroni).** `k562_obs`, `hepg2_obs` and `jurkat_obs` in `spleen_mpn_fresh`,
plain baseline. A source **replicates** if p ≤ 0.05 / 3 = 0.0167 (the real set is among the 3 best of 200).
- Reading "replicated on fresh sections": at least one source replicates.
- Reading "not replicated on fresh sections": none does.

**Question 2, beyond known modules (gated).** Only for a source that replicated: the same test with the modules in
the baseline, at the same threshold 0.0167. Testing question 2 for a source only after its question 1 passed keeps
the chance of any false pass at 0.05 or less over both questions.
- "information beyond the Hallmark modules": every replicated source passes;
- "no evidence beyond the Hallmark modules": no replicated source passes;
- "mixed": some do;
- "not opened": no source replicated.

A pass in question 2 reads: "these knockdown signatures carry gene-specific information about spatial expression
that the 50 Hallmark scores do not already give". It is not a claim about treatment or patients.

## Secondary readings, descriptive
- The **lead** of a set: its statistic minus the mean statistic of its copies. For the three measured sources:
  lead with the plain baseline, lead with modules, the share kept, and the per-cell change with a bootstrap
  interval over cells (10,000 draws, seed 0; cells share sections, so the interval is too narrow).
- The module steps are run and reported for all three measured sources, also when the gate is closed; a closed
  gate makes them descriptive.
- **Yardstick:** the Hallmark sets themselves as a source (50 sets against 199 relabelled copies, plain baseline)
  in fresh spleen and in liver. If known modules do not beat their copies on these sections, a null for
  knockdown signatures says little.
- **CellGemma:** `k562_cellgemma` in fresh spleen, plain baseline. Loop 3 found no signal in four tissues.
- **Liver, sections already used:** the three measured sources with modules in the baseline. Loop 3 gave, with the
  plain baseline, p = 0.005 (K562), 0.015 (HepG2) and 0.085 (Jurkat). This question was chosen after seeing those
  numbers, on the same two sections: it is a description, not a test.

## Preflight
`sim/orgacell_modules_preflight.py`; rule and result in `protocol/AMENDMENTS.md` (2026-12-07): **REGISTRABLE**.
On simulated tissue, with the 50 module scores in the baseline, 199 copies and the threshold 0.0167:
- no false pass in 5 worlds without any programme;
- no pass in 5 worlds where the programme is one of the module scores already in the baseline;
- a programme carrying 10 % of each target's variance along one signature is detected in 5 worlds of 5.

The plain test of question 1 is the test of loop 3; its preflight (same file, earlier entry) detected 10 % in 5
worlds of 5 and 3 % in 3 of 5, with no false pass in 5 null worlds.

Question 2 therefore answers about signature effects of about 10 % or more that are not module scores. A null
leaves smaller effects open. The worlds have two sections of 1,200 and 1,900 spots and no real gene-gene
co-expression; the run has three sections of about 4,900 spots. The figures are a guide, not a guarantee.

## Limits
- "Beyond Hallmark" is not "beyond all known biology": cell-type marker programmes (for example antibody genes in
  spleen) are not Hallmark sets.
- Loop 3's spleen effects were about 0.002 to 0.004 of R²: a replication would confirm a real but very small effect.
- The fresh sections are thinner than MPN1 and MPN2 (1,130 to 1,972 genes per spot against 2,698 and 3,866).
- The 152 knockdowns are essential genes; many have a similar, generic effect.
- Three sections of one study: a pass does not extend to other tissues or platforms.

## Order
1. This file is committed alone.
2. One run: `python3 -I -B sim/orgacell_modules_run.py --run <out dir> [workers]`. Steps are checkpointed; a rerun
   after a crash only finishes the missing steps with the same seeds.
3. The facts file is written whatever the result; intermediates (every cell's gain for the real set and each copy,
   for every step) are stored on the data disk with their sha256.
4. Next loop, by this rule:
   - not replicated: the spleen signal of loop 3 is not established; blood-like tissue is closed for this bridge
     (marrow null, spleen not replicated), and the liver signal needs fresh liver sections before any other step;
   - replicated, no evidence beyond modules: in tissue, knockdown signatures add nothing to known modules; the
     bridge uses modules, and CellGemma is kept for cell-level predictions only;
   - replicated and beyond modules: repeat on the reserve section and on fresh liver sections, with a wider module
     collection, and put CellGemma's HepG2 predictions (loop 4) through the same two questions.
