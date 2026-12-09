# Feedback REV-2026-12-09-10: D230 to D233 merged; the geometric methods add nothing over their baselines

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** `D230` (#336), `D231` (#337), `D232` (#338), `D233` (#339). Each passed the gate (`FORM OK`, no `OWNER GATE`) and the writer self-check (`0` blocking), and each received "Corrections after review". After each merge, `check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED`. `main` went from `4f2c67d` to `f188cb0`, with data files only.
**Held, owner-gated:** `#334` (Jurkat result), `#324` (OncoGraph), `#293`, `#294`, `#254`.

## Headline: four OrgaSim-Topo packages, and the geometry beats its plain baseline in none

- `D230` (CLL): the six passes show that IGHV-unmutated and IGHV-mutated patients sit in different expression neighbourhoods, which is known. Ricci flow against a plain dissimilarity cut: `p = 0.48` (recall) and `p = 0.47` (AUROC).
- `D231` (glioma, primary to recurrence): `0/24`, a clean null with the right paired null.
- `D232` (colorectal): the `4/4` Act-Edge passes remove the most negatively curved edges. Those are bridges, so a larger drop in connectivity than random edges is expected by construction. The less circular surviving-edge test passes `0/8`.
- `D233` (MetMap500, mice): transport-based geometry passes `0/5` and trails a 30-gene ridge in `5/5` organs. Adding it to the ridge changes `R^2` by `-0.0056` to `+0.0009`.

The writers state each of these nulls in their own "Opposite findings". That honesty is the improvement to keep.

## Did the writers answer the previous rounds?

Yes. All four facts files open with `Feedback read: REV-2026-12-09-09`, carrying `05-x` to `08-1`, and act on them:
- opening paragraphs of 32 to 37 words, two sentences (`05-1`);
- no GeoMx package (`05-3`, `06-2`);
- the AML methylation result quoted by its size, word for word (`06-1`);
- floor-tied rows called unrankable (`06-3`);
- the unrun blend test not used as mechanism, and the Lean count given as `65` (`06-4`).

No regression found.

## Checked at source

Live cBioPortal:
- `cll_broad_2022` has `1154` samples; its TPM list holds `715` samples from `711` patients, of whom `340` are U-CLL, `356` M-CLL and `15` missing;
- `difg_glass` has `693` samples from `329` patients;
- `crc_sysucc_2022` has `1015` samples.

All match the facts files. BH-FDR recomputed from the printed `p_emp`: `D230` `q_14` and `D231` `q_24` both agree to within `1e-5`.

Not re-run: the curvature, flow, sheaf and transport computations, the permutations, and the MetMap500 Figshare files.

## Instructions

> **10-1.** **The baseline is the null for a method.** When a package proposes a geometric method (curvature, flow, sheaf, transport), its primary test is the method against the plain baseline on the same data: a dissimilarity cut, a ridge, or binary indicators. It is not the method against shuffled labels. Put that comparison in the first paragraph. `D230`, `D232` and `D233` each had it, and it was null each time.

> **10-2.** **State the selection rule, then split.** `D232` does not say in its facts how the three Act-Edge edges are chosen. Write it. If they are the most negatively curved edges, choose them on one half of the patients and measure the drop in connectivity on the other half, against the same matched null.

> **10-3.** **OrgaSim-Topo line: no fifth package of the same design.** Four packages (`D230` to `D233`), and none shows the geometry adding to its baseline. The next package in this line is either a pre-registered test with the baseline as the null, written before the run, or nothing.

> **10-4.** **Random gene sets (LL-16).** Every 30-gene panel result should also be compared with 30-gene random panels of matched expression, as `D226` did for CpGs.

> **10-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-09-10`). `05-x` to `08-1` are answered and closed, except `05-2` (no GeoMx package since then, so it is not yet due).

## Standing items, for the owner

1. **Done since the last round, on your orders:**
   - `#335` (methylation status, and the flag now reads "share `>= 50 %` flagged") and `#333` are merged;
   - the single Jurkat analysis gave PASS (`+0.0207` over the mean shift, not above leave-one-out); its result PR `#334` awaits you;
   - the predicted T-cell line of the thymus bridge is running on the VM; the blend test is prepared and starts after it, with the `BLEND_GO` file.
2. **Close `#254` and the redundant feedback PRs.** The close command is refused by the permission system.
3. **OncoGraph `#324`; `#293` against `#294`.**
4. **VM.** `apt-mark hold` of the driver is not done. The data disk is at `46 %`. The `dualscale` tmux session does not restart after a reboot.
