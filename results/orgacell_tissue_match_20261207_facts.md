# OrgaCell x CellGemma loop 3: measured knockdown signatures carry gene-specific information in spleen and liver, but not more for the matched cell line; CellGemma's K562 signatures show none

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only. No clinical claim.

- Rules: `protocol/ORGACELL-TISSUE-MATCH-PREREG.md` (`c375742`), committed before any fit on a real section.
- Preflight: REGISTRABLE; the test detects a programme of about 10 % of a target's variance
  (`protocol/AMENDMENTS.md`, 2026-12-07).
- Code: `sim/orgacell_tissue_match_run.py` (sha256 `cbb084ee…`), engine `sim/orgacell_tissue_match.py`
  (sha256 `aa0b593c…`). Run once, 2026-12-07 20:59 to 22:06 UTC.
- Result: `orgacell_tissue_match_20261207_result.json`; log `orgacell_tissue_match_20261207_log.txt`.
- 152 knockdowns × 6,449 genes per source; 199 gene-relabelled copies per source; seed 20261208.

## 1. Primary tests (threshold 0.05 / 3 = 0.0167): 1 of 3 passes

| matched pair | cells | p | z against the copies | verdict |
|---|---|---|---|---|
| measured K562 in healthy marrow | 60 | 0.830 | −0.92 | FAIL |
| measured K562 in myelofibrosis spleen | 20 | 0.020 | +2.51 | FAIL (narrowly) |
| measured HepG2 in liver metastasis | 20 | 0.015 | +1.80 | **PASS** |

## 2. Named reading: "generic", not "tissue-specific"
- **Not tissue-specific.** In the liver, the pair that passes is not led by its matched line: measured K562 does
  better there (p = 0.005, no copy above it) than measured HepG2 (2 copies of 199 above it).
- **Generic.** Lines that do not match the tissue reach p ≤ 0.05 as well: K562 in liver (0.005), HepG2 in both
  spleens (0.010 and 0.020), K562 in control spleen (0.005).
- **Match contrast** (matched measured line minus another measured line, per-cell gain, bootstrap over cells;
  descriptive, cells share sections):

| tissue | contrast | mean | 95 % interval | wins |
|---|---|---|---|---|
| marrow | K562 − HepG2 | −0.0024 | [−0.0045, −0.0002] | 21 / 60 |
| marrow | K562 − Jurkat | −0.0022 | [−0.0050, +0.0004] | 24 / 60 |
| spleen, myelofibrosis | K562 − HepG2 | −0.0016 | [−0.0040, +0.0011] | 6 / 20 |
| spleen, myelofibrosis | K562 − Jurkat | +0.0002 | [−0.0029, +0.0036] | 9 / 20 |
| spleen, control | Jurkat − K562 | −0.0036 | [−0.0066, −0.0011] | 6 / 20 |
| spleen, control | Jurkat − HepG2 | −0.0023 | [−0.0049, −0.0003] | 7 / 20 |
| liver metastasis | HepG2 − K562 | −0.0083 | [−0.0205, +0.0021] | 9 / 20 |
| liver metastasis | HepG2 − Jurkat | +0.0064 | [−0.0047, +0.0211] | 10 / 20 |

  The matched line is never ahead with an interval above 0; in three contrasts it is behind.

## 3. All 16 source × tissue results (uncorrected, descriptive)

| tissue (baseline R² median) | source | p | z | mean gain, real set | mean gain, copies | cells above the median copy |
|---|---|---|---|---|---|---|
| marrow (0.02) | K562 measured | 0.830 | −0.92 | +0.0023 | +0.0032 | 28 / 60 |
| | HepG2 measured | 0.100 | +1.24 | +0.0047 | +0.0034 | 34 / 60 |
| | Jurkat measured | 0.125 | +1.21 | +0.0045 | +0.0032 | 33 / 60 |
| | K562 CellGemma | 0.925 | −1.52 | −0.0001 | +0.0015 | 28 / 60 |
| spleen, myelofibrosis (0.15) | K562 measured | 0.020 | +2.51 | −0.0003 | −0.0025 | 15 / 20 |
| | HepG2 measured | 0.010 | +4.07 | +0.0013 | −0.0024 | 16 / 20 |
| | Jurkat measured | 0.030 | +2.18 | −0.0005 | −0.0025 | 15 / 20 |
| | K562 CellGemma | 0.625 | −0.28 | +0.0010 | +0.0013 | 14 / 20 |
| spleen, control (0.01) | K562 measured | 0.005 | +3.54 | +0.0016 | −0.0015 | 14 / 20 |
| | HepG2 measured | 0.020 | +2.08 | +0.0002 | −0.0017 | 15 / 20 |
| | Jurkat measured | 0.680 | −0.52 | −0.0021 | −0.0016 | 10 / 20 |
| | K562 CellGemma | 0.950 | −1.77 | −0.0008 | −0.0000 | 8 / 20 |
| liver metastasis (0.42) | K562 measured | 0.005 | +3.30 | +0.1367 | +0.1089 | 14 / 20 |
| | HepG2 measured | 0.015 | +1.80 | +0.1284 | +0.1150 | 17 / 20 |
| | Jurkat measured | 0.085 | +1.33 | +0.1221 | +0.1113 | 13 / 20 |
| | K562 CellGemma | 0.105 | +1.31 | +0.1115 | +0.1041 | 16 / 20 |

- Measured signatures reach p ≤ 0.05 in 7 of 12 source × tissue pairs (chance would give about 0.6). These 12
  share cells and copies, so they are not independent tests.
- **CellGemma's K562 signatures: no evidence in any tissue** (p = 0.925, 0.625, 0.950, 0.105).
- The smallest possible p is 0.005; two results sit on that floor.

## 4. Sizes of the effects
- **Liver.** Any 152 projections add much to the 50-gene baseline (copies: +0.10 to +0.12 of R²). The real
  measured sets add 0.011 to 0.028 more than their copies.
- **Spleen.** The gains are tiny (about ±0.002 of R²). The real sets pass because their copies lose slightly
  (about −0.002) and the real sets lose less or nothing. Statistically visible, practically negligible.
- **Marrow.** The cross-section task itself barely works (baseline R² median 0.02; sections of 420 to 790
  genes per spot). No signal for any source.

## 5. Targets chosen by the rule (examples)
- Marrow, hHBM1 as source: IGKC, HBA2, TMSB4X, HBD, S100A8, IGHA1, AZU1, FOS, VIM, TMSB10.
- Spleen, myelofibrosis, MPN1 as source: IGHG3, IGHG1, IGHA1, IGHM, COL1A1, JCHAIN, COL3A1, IGKC, PLTP, TPM2.
- Liver metastasis, section A as source: SERPINA1, ALB, ESR1, HPX, S100A9, IGHG1, FGB, CD24, APOA2, FGG.

## 6. What changed since loops 1 and 2
- Loops 1 and 2 read "measured K562 signatures do not beat random signatures in liver". That control permuted
  each signature separately and was too hard (LL-21), and the targets were 3 hand-picked genes.
- With copies that keep the set's structure and 10 rule-chosen targets, measured K562 signatures do beat their
  copies in the same liver sections (p = 0.005). The reading for CellGemma's predictions is unchanged: no
  evidence.

## 7. Limits
- One of three primary tests passes, at p = 0.015 against 0.0167: a narrow pass.
- The information is not tied to the matched line, so it may come from gene modules shared by all three screens
  (the 152 knockdowns are essential genes with similar, generic effects).
- The preflight's minimal detectable effect (about 10 %) came from 5 simulated worlds per level.
- GEO series without explicit licence or checksums; sha256 recorded locally.

## Stored intermediate data
`orgacell_bridge_runs/loop3_c375742/tissue_match_intermediate.npz` (sha256 `d490ffb5…`): the gain of every cell
for the real set and each of its 199 copies, per source and tissue.

## Next loop, by the rule written in the proposal
- Every measured line passes alike where anything passes, so the next comparison is against known gene modules
  (same number of sets, same test), to learn whether knockdown signatures add anything beyond them.
- The HepG2 signatures predicted by CellGemma (GPU run in progress) are added to this test as a secondary
  source when the run ends.
- Marrow needs richer sections before another try.
