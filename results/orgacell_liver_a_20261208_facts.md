# OrgaCell x CellGemma loop 7, part A: in three fresh sections of healthy liver, the three measured knockdown signature sets pass clearly (p = 0.005 each), and still pass with the Hallmark modules in the baseline; the liver cell line is not ahead of the two others

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.

- Rules: `protocol/ORGACELL-LIVER-PREREG.md` (`a31efe6`), committed before any fit on these sections.
- Code: `sim/orgacell_liver_run.py` (sha256 `b85eb8cc…`), step runner `sim/orgacell_modules_run.py` (sha256
  `d89fcef5…`), engine `sim/orgacell_tissue_match.py` (sha256 `be259d8c…`). Run once, 2026-12-08 05:12 to
  06:15 UTC, 6 workers at low priority; no restart.
- Result: `orgacell_liver_a_20261208_result.json`; log `orgacell_liver_a_20261208_log.txt`.
- Sections: GEO GSE240429, healthy adult liver, **one donor**, Visium: C73A1 (2,377 spots), C73B1 (2,342), C73C1
  (2,275). All 6 ordered pairs, 10 targets each: 60 cells. 152 knockdowns × 6,449 genes; 199 gene-relabelled
  copies; seed 20261208. Section C73D1 stays in reserve, unread.

## 1. Question A1, plain baseline (threshold 0.05 / 3 = 0.0167): 3 of 3 pass

| measured set | p | z | copies at or above | real gain (R²) | copies' gain | lead |
|---|---|---|---|---|---|---|
| K562 | 0.005 | +11.9 | 0 of 199 | +0.0043 | −0.0079 | +0.0122 |
| HepG2 | 0.005 | +11.4 | 0 of 199 | +0.0048 | −0.0071 | +0.0119 |
| Jurkat | 0.005 | +11.3 | 0 of 199 | +0.0035 | −0.0078 | +0.0113 |

- **Named reading: "the liver finding extends to healthy liver".**
- p = 0.005 is the smallest value 199 copies can give.
- Unlike in spleen, the real gain is positive: the signature scores improve the prediction on the other section,
  by about 0.004 of R² over a baseline of 0.28 (median). The lead is four to six times the spleen's (0.002 to
  0.003).

## 2. Question A2, Hallmark modules in the baseline (gated, 0.0167): 3 of 3 pass

| measured set | p | z | lead with modules | share of the plain lead kept |
|---|---|---|---|---|
| K562 | 0.005 | +10.1 | +0.0095 | 78 % |
| HepG2 | 0.005 | +9.7 | +0.0090 | 76 % |
| Jurkat | 0.005 | +9.4 | +0.0099 | 88 % |

- **Named reading: "information beyond the Hallmark modules".** In spleen the reading was "no evidence beyond".
- With the modules in the baseline the real gain is slightly negative (−0.0013 to −0.0018 of R²) while the copies
  lose about −0.011: the sets still tell genes apart, but they no longer improve the prediction.
- The Hallmark sets as a source (yardstick): p = 0.005, z = +9.2, real gain +0.0089, lead +0.0095. They add about
  twice what a measured knockdown set adds.

## 3. Tissue match, descriptive: no line is ahead

| per-cell gain, HepG2 minus | plain baseline: mean, 95 % interval | modules in the baseline |
|---|---|---|
| K562 | +0.0005, [−0.0014, +0.0023], 33 of 60 cells | +0.0004, [−0.0010, +0.0019] |
| Jurkat | +0.0014, [−0.0003, +0.0031], 33 of 60 cells | −0.0001, [−0.0023, +0.0018] |

- The pre-registration's two readings are both met as written: HepG2's mean gain is the highest of the three
  (plain baseline), and the two lines that do not match also pass. They should have been written as exclusive.
- The intervals of the differences contain 0 (and they are too narrow, cells share sections). The honest reading
  is **"generic"**: a blood line and a T-cell line do as well as the liver line in liver.

## 4. Secondary: CellGemma's predicted K562 set, plain baseline
- p = 0.005, z = +7.4, 0 of 199 copies at or above, real gain +0.0055, lead +0.0068.
- That lead is 56 % of the measured K562 set's lead on the same sections (0.0068 against 0.0122). In spleen it was
  about a third.
- Not corrected for multiple tests; a secondary line of this pre-registration. It is the third look in which the
  predicted set is ahead of its copies (spleen loop 5: p = 0.035; spleen loop 6: p = 0.020), and the first outside
  spleen.

## 5. Targets chosen by the rule
MALAT1, HBA2, HBA1, HBB, IGKC, GLUL, C7, CYP1A2, IGHA1, CYP3A5, CYP3A4, MT1H, SPINK1, SUCLG2 (10 per source
section). Several are known zonation genes of the liver lobule (GLUL, CYP1A2, CYP3A4): the writer's remark, not a
test.

## 6. Limits
- **One donor.** The three sections come from the same liver. Fitting on one section and scoring on another of the
  same organ is easier than across people. This is the main reason for the next test.
- Healthy liver is not a liver metastasis: an extension of loop 3's liver reading, not a replication.
- The 152 knockdowns are essential genes with partly generic effects; three cell lines giving the same result
  fits that.
- "Beyond Hallmark" is not "beyond all known biology".
- A gain of 0.004 of R² is small in absolute terms.
- GEO series without explicit licence or checksums; sha256 recorded locally.

## Stored intermediate data
`orgacell_bridge_runs/loop7a_a31efe6/modules_intermediate.npz` (sha256 `4978d8e75eeccdf6…`) and `steps.jsonl`.

## Next, by the pre-registration
A1 and A2 pass, so the reserve section C73D1 and sections from other patients (for example GEO GSE238264, liver
cancer) are the next test, registered before any look. Part B (CellGemma's predicted HepG2 set) runs when the GPU
run has ended.
