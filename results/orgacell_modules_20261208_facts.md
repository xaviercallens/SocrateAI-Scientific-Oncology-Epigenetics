# OrgaCell x CellGemma loop 5: the spleen signal is seen again on three fresh sections; most of it is already given by the 50 Hallmark gene modules (one source of three keeps a lead)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.

- Rules: `protocol/ORGACELL-MODULES-PREREG.md` (`eed40b2`), committed before any fit on the fresh sections.
- Preflight: REGISTRABLE (`protocol/AMENDMENTS.md`, 2026-12-07, loop 5 entries).
- Code: `sim/orgacell_modules_run.py` (sha256 `05b2c766…`), engine `sim/orgacell_tissue_match.py` (sha256
  `be259d8c…`), modules `sim/gene_modules.py` (sha256 `94a021f8…`). Run once, 2026-12-07 23:53 to 2026-12-08
  03:17 UTC, 6 workers at low priority; no restart.
- Result: `orgacell_modules_20261208_result.json`; log `orgacell_modules_20261208_log.txt`.
- 152 knockdowns × 6,449 genes per signature source; 50 Hallmark sets on 4,384 genes; 199 gene-relabelled copies
  per source; seed 20261208.
- Fresh sections: myelofibrosis spleen MPN3, MPN5, MPN6 of GEO GSE332563 (4,866 / 4,860 / 4,989 usable spots),
  6 ordered pairs × 10 targets = 60 cells.

## 1. Question 1, replication on fresh sections (threshold 0.05 / 3 = 0.0167): 3 of 3 pass

| measured source | p | z against the copies | copies at or above the real set | verdict |
|---|---|---|---|---|
| K562 | 0.005 | +4.12 | 0 of 199 | **PASS** |
| HepG2 | 0.005 | +5.44 | 0 of 199 | **PASS** |
| Jurkat | 0.010 | +3.41 | 1 of 199 | **PASS** |

- **Named reading: "replicated on fresh sections".**
- The lead of the real set over its copies is the same size as in loop 3: +0.0029, +0.0034 and +0.0023 of R²
  here, against +0.0022, +0.0037 and +0.0020 on MPN1 and MPN2.

## 2. Question 2, with the 50 Hallmark scores already in the baseline (same threshold): 1 of 3 passes

| measured source | p | z | lead, plain baseline | lead, with modules | share of the lead kept |
|---|---|---|---|---|---|
| K562 | 0.120 | +1.08 | +0.0029 | +0.0007 | 24 % |
| HepG2 | 0.065 | +1.47 | +0.0034 | +0.0010 | 30 % |
| Jurkat | 0.010 | +2.69 | +0.0023 | +0.0018 | 81 % |

- **Named reading: "mixed: beyond the Hallmark modules for some sources only".**
- For K562 and HepG2, about three quarters of the lead disappears once the module scores are in the baseline, and
  what is left is not distinguishable from the copies.
- The Jurkat set keeps most of its lead and passes, narrowly (1 copy of 199 at or above it).
- Per-cell change of the lead when the modules are added (bootstrap over cells, descriptive): K562 −0.0026
  [−0.0043, −0.0011]; HepG2 −0.0028 [−0.0043, −0.0015]; Jurkat −0.0009 [−0.0019, −0.0001].

## 3. Sizes: the effects are real and very small
- Baseline R² on the destination section: median 0.08.
- With the plain baseline, no measured set improves the prediction: mean gains are −0.0015 (K562), −0.0008
  (HepG2) and −0.0020 (Jurkat). The copies lose more (−0.0041 to −0.0043). "Passing" here means "hurting less than
  a relabelled copy".
- With the modules in the baseline, the real sets add +0.0002 to +0.0013 and the copies about −0.0005.
- **Yardstick, the Hallmark sets themselves as a source:** p = 0.005, z = +12.1; they add +0.0023 where their
  relabelled copies lose −0.0036 (lead +0.0058). Fifty known modules carry about twice the lead of 152 knockdown
  signatures, and their own gain is positive, unlike the measured sets'.

## 4. Secondary readings, descriptive
- **CellGemma's K562 signatures, fresh spleen, plain baseline:** p = 0.035, z = +2.02 (6 copies of 199 at or
  above); gain +0.0011 against −0.0003 for the copies. One uncorrected test: a hint, not a result. Loop 3 gave
  p = 0.93, 0.63, 0.95 and 0.11 in four tissues.
- **Liver metastasis, the two sections already used, modules in the baseline** (question chosen after seeing
  loop 3):

| source | p, plain (loop 3) | p, with modules | lead, plain | lead, with modules | share kept |
|---|---|---|---|---|---|
| K562 measured | 0.005 | 0.005 | +0.0278 | +0.0137 | 49 % |
| HepG2 measured | 0.015 | 0.045 | +0.0134 | +0.0057 | 43 % |
| Jurkat measured | 0.085 | 0.045 | +0.0107 | +0.0065 | 61 % |
| Hallmark sets | 0.005 (z +2.46) | | +0.0205 | | |

  In liver about half of the lead stays when the modules are given first, and the measured K562 set stays on the
  floor of the test (no copy above it). With the plain baseline the leads are about 4 to 10 times larger than in
  spleen.

## 5. Targets chosen by the rule
- MPN3 as source: IGKC, PPBP, IGHM, CD74, LTB, GP1BB, HBD, SLC4A1, CD5L, AIF1L.
- MPN5 as source: COL3A1, TPM2, COL4A2, COL1A1, TPM1, HBD, SLC4A1, AHSP, HBA2, HIST1H1B.
- MPN6 as source: S100A8, CPLX3, TPM2, CXCR4, COL3A1, LIMS2, SAT1, VIM, TFRC, STOM.

## 6. What can be said
- Knockdown signature sets measured in cell lines do carry gene-specific information about spatial expression in
  myelofibrosis spleen. It has now been seen on two separate groups of sections of one study (5 sections in all).
- That information is small, does not improve prediction over a plain baseline, and for two of the three cell
  lines it is mostly what the Hallmark modules already give.
- Known modules do the job better and cheaper in spleen.
- A possible reason for the Jurkat result, written after seeing it: Jurkat is a T-cell line and spleen is rich in
  lymphocytes. This is a hypothesis. In loop 3 the Jurkat set showed nothing in control spleen (p = 0.68, plain).

## 7. Limits
- The Jurkat pass is narrow (p = 0.010 against 0.0167) and is one of three gated tests.
- "Beyond Hallmark" is not "beyond all known biology": cell-type marker programmes are not Hallmark sets.
- The preflight's power figure (10 % of a target's variance) came from 5 simulated worlds per kind, without real
  gene-gene co-expression. A null in question 2 leaves smaller effects open.
- The liver lines are descriptions on sections used three times before.
- Three sections of one study and one platform. GEO series without explicit licence or checksums; sha256 recorded.

## Stored intermediate data
`orgacell_bridge_runs/loop5_eed40b2/modules_intermediate.npz` (sha256 `c8a43da74518…`): the gain of every cell for
the real set and each of its 199 copies, for all 12 steps. Checkpoints of every step: `steps.jsonl` beside it.

## Next loop
- The pre-registration named what follows "not replicated", "replicated, no evidence beyond modules" and
  "replicated and beyond modules". It did not name what follows "mixed". The result sits between the last two.
- Reading kept: for K562 and HepG2 in spleen the branch "no evidence beyond modules" applies. For Jurkat, one more
  look at a section never read (MPN7, in reserve) is needed before saying "beyond modules".
- Liver is where the leads are large enough to matter; it needs fresh liver sections.
- CellGemma's HepG2 predictions (loop 4, GPU run in progress) go through the same two questions when the run ends.
