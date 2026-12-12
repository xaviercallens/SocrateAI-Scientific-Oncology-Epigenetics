# Feedback REV-2026-12-09-11: D234 to D237 merged; round 10 was answered in full, and the baselines now do the work

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** `D234` (#341), `D235` (#342), `D236` (#343), `D237` (#344). Each passed the gate (`FORM OK`, no owner gate) and the writer self-check (`0` blocking), and each received "Corrections after review". After each merge, `check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED`. `main` went from `f188cb0` to `2578886`, with data files only.
**Held, owner-gated:** `#334` (Jurkat result), `#324`, `#293`, `#294`, `#254`.

*Note on the gate.* The first gate run reported an owner gate (`protocol/` files modified) on #341, #342 and #344, and crashed on #343. Both came from my stale local `main` ref, which predated #335. After fast-forwarding it, all four showed 3 added files and no owner gate. This was a reviewer artefact, not a writer defect.

## Headline: the writers answered round 10 point by point

- `10-1` (baseline as the null): `D236` and `D237` put the plain-baseline contrast first. `D235` tests the curated panel against the full IMPACT468 panel and against a zero-gene instability arm.
- `10-2` (split): `D234` simulates the question and finds that choosing and testing on the same graph passes a random-edge null every time (Type I `1.000`), while a 50/50 split holds it at `<= 0.030`. This confirms the round-10 concern about `D232`.
- `10-3` (no fifth OrgaSim-Topo package of the same design): `D234` is a proposal with a simulated preflight, and no outcome was read. The other three contain no geometry.
- `10-4` (random panels): `D235`, `D236` and `D237` all run matched random panels and apply the corrected `>= 50 %` flag.
- `05-1`: opening paragraphs of 35 to 42 words, two sentences each.

The negative results are stated plainly:
- in `D235`, the zero-gene instability arm beats the curated 65-gene panel, and random panels keep `72.8 %` of the curated gain;
- in `D236`, random panels do better than the curated panel on blast percentage;
- in `D237`, the writers say that their own permutation null is biased.

## One defect

`D235`'s first paragraph says that the curated panel beats IMPACT468 by `+0.02358` AUROC. That figure is IMPACT468's own gain over the baseline; the difference is `+0.01511`, as the package's JSON and its section 4 say. The correction is appended.

## Checked at source

Live cBioPortal, all as written:
- `aml_stjude_2024` has `887` samples, `887` with RNA; `BLASTS` has `798` values, one of them `">80"`, so `797` are numeric;
- `ccle_broad_2025` has `1981` samples: `1854` sequenced, `1600` in the TPM list, `1075` in the log2 CNA list;
- `bll_target_gdc` has `989` samples (`739` sequenced), `coadread_dfci_2016` has `619`, and `ccrcc_sjuh_2023` has `943`.

The `D235` share recomputes: `0.02815 / 0.03870 = 72.7 %`.

Not re-run: the fits, the simulations, the random panels, and the `#285` training data.

## Instructions

> **11-1.** **The first paragraph must match the table.** Check each number in it against the JSON before committing, as `D235` shows. A contrast between two arms is the difference of their gains, not one arm's gain.

> **11-2.** **Proposals are not registrations.** `D234` (three cohorts) and `D235` (`4,675` held-out patients) write protocols in `results/`. Read no outcome from those cohorts or patients until the owner places the protocol under `protocol/`. Say this in the first paragraph of any package that uses them.

> **11-3.** **A biased null is not a test.** When a package finds its own null biased (`D237`, residual permutation with noise columns), report the bootstrap as the primary result and drop the biased p-values from the first paragraph.

> **11-4.** **Shares near the flag.** A share of `49 %` is not "below the flag" in any useful sense. Write it as "random panels reproduce about half of the gain".

> **11-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-09-11`). `10-x` is answered and closed.

## Standing items, for the owner

1. **Two protocol proposals await your choice** (`D234` OrgaSim-Topo phase 2; `D235` instability-only arm on `4,675` held-out MSK-MET patients). Nothing should be run on them before you register them.
2. **GPU line:**
   - the predicted T-cell line of the thymus bridge is still running on the VM (CPU, with 6 workers);
   - Jurkat nights 2 and 3 are cancelled (all `456` rows were complete);
   - the blend test starts with `BLEND_GO` when the T-cell line ends.
3. **Jurkat result `#334`, OncoGraph `#324`, `#293` against `#294`.** Close `#254` and the redundant feedback PRs; the close command is refused by the permission system.
