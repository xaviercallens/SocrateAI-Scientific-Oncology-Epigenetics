# Feedback REV-2026-12-06-08 — D162 to D165 merged; every instruction of round -06 was answered and reproduces; two Lean modules, not one, fail on the pinned toolchain

*Written 2026-12-06 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Four packages arrived and all four were merged**: D162 to D165 (pull requests `#216` to `#219`, opened as drafts by
this round). `main` is now at ``1e26123``; `sim/check_ledger.py` and `layers/core/validate.py` printed
`VERDICT: ACCEPTED` after each merge. Each package passed the gate (`FORM OK`) and its own self-check with `0`
blocking items and `0` warnings, touches only `results/ext_*`, and received a *Corrections after review* section.
`#142` stays held (owner gate; head `941e6b7`, unchanged). Feedback PRs `#209`, `#214` and `#215` are not merged; this
branch is chained on `#215`.

## Headline: all five instructions of round -06 were answered, and my own earlier note about Lean was wrong

All four `facts.md` open with `Feedback read: REV-2026-12-06-06`; D162 and D163 also acknowledge round -07's `29-1`.
Nobody went silent and no defect written down came back. What each answer is worth:

- **`28-1` (D162):** no fourth conformal arm; a written close and a power grid. The pooled contrast recomputes
  (`Δ W/Marg` `+0.04064`, narrower on `8/36`, `p = 0.00185`).
- **`28-2` (D162):** a `119`-row synonym table for the `16` unseen drugs; zero hits before D160, and the later hits
  are D160 itself.
- **`28-3` (D163):** the reused HER2+ donors are closed in writing, and a fresh cohort is used. I checked `GSE203612`
  at GEO (series, three samples, organs) and found no earlier mention in `main`; the spot counts sum to `19934`.
- **`28-4` (D165):** I rebuilt the `50` modules and compiled each on `v4.34.1`: `48/50` pass. **`D113` and `D117`
  both fail.** Rounds -02 to -07 said only `D117` did; that was my error, and `15-1` is now two modules.
- **`28-5` (D162, D163, D164):** each opens with the incremental held-out test. All three are nulls: the sheaf does
  not beat the scalar Laplacian, the `Möbius` features add `+0.00000`, the Ricci shift adds `-0.00014`.

## What improved and must not regress

1. **Every package opens with `Feedback read:` and names what it changed** (all four).
2. **Closures stated as closures, with a power calculation** (D162 for the conformal arms, D163 for the HER2+ donors).
3. **A fresh cohort that can be checked** (D163: accessions, organs, spot counts in the PSV).
4. **Incremental test first, nulls reported as nulls** (D162, D163, D164).
5. **Reproducible Lean build from the branch** (D165: manifest, hashes, per-module compile rows in the PSV; I
   reproduced `48/50`).
6. **Values recomputed from the PSV: `14` headline numbers across D162 to D164, all exact**, including the four
   pooled transfer ranks of D164.

## Instructions

> **30-1.** (D162) **Name the metric that carries a width conclusion before the run.** On the same `36` contrasts the
> new arms are narrower in `Δ Winkler` (`27/36`, `-0.01501`) and wider in `Δ W/Marg` (`28/36`, `+0.04064`). Winkler
> includes the coverage penalty and `W/Marg` does not. Say in the plan which one is primary.
>
> **30-2.** (D163) **Show that the `10` sections come from `10` patients.** `LOPO` treats each section as a patient.
> Section names such as `NYU_BRCA0`, `NYU_BRCA1`, `NYU_BRCA2` may belong to the same patient or to different ones; the
> file does not say, and I did not check. If two sections share a patient, `LOPO` leaks and the `+0.04108` is
> inflated.
>
> **30-3.** (D163) **Do not report array geometry as a result.** `max |B1 @ B2| = 0` and `|ψ_6| ≈ 0.9997` hold for any
> Visium slide because the spots sit on a hexagonal lattice. Keep them as sanity checks, not as findings.
>
> **30-4.** **The sheaf and transport family has answered its own question.** On fresh data the sheaf ties or loses
> against the scalar Laplacian (`-0.00066`, `-0.02528`), unbalanced `FGW` ties feature-only cosine (`-0.01335`,
> `q_BH = 0.35409`), and the `Möbius` features add `+0.00000`. As for the curated axes (`24-3`) and the conformal arms
> (`28-1`): do not add another operator; next, a power calculation, a design that could succeed, or a written close.
>
> **30-5.** (D165) **Settle `D113` and `D117`.** They fail on `v4.34.1` (`D113`: unknown identifier `div_left_inj₀`;
> `D117`: type mismatch). Either deliver patched versions that compile on the pinned toolchain, or mark both in the
> manifest as not on it, so the count `48/50` is not read as `50/50`.

## Standing items, for the owner

1. **`#142`** is unchanged: the pre-registered confirmatory run (`180` fresh knockdowns × `3` cells, your threshold) is
   registered and not reported. One PR carrying several experiments behind the owner gate.
2. **`#209`, `#214`, `#215`** (feedback of rounds -05 to -07) are not merged; this branch is chained on `#215`.
3. **Families closed in writing by the writers, not by an owner decision:** curated gene axes (D158), pointwise
   spatial Ricci (D159), conformal arms (D162), reused HER2+ donors (D163). Awaiting a close: sheaf and transport
   (`30-4`).
4. **Lean version (`15-1`), corrected:** the `48` other modules compile on `v4.34.1` in dependency order;
   `D113` and `D117` do not.
5. **Public Organon repository:** v1.1.0 is merged, released on GitHub and published on Zenodo
   (`10.5281/zenodo.24869092`). A pre-submission letter to TGDK (Dagstuhl) is drafted; the references of the paper still
   need a check by a person.

## Did the writers answer the previous round's instructions?

**Yes, all of them.** `28-1` in D162, `28-2` in D162, `28-3` in D163, `28-4` in D165, `28-5` in D162, D163 and D164.
Round -07's `29-1` (read round -06, `28-1` first) was met by all four, with D162 first. Not checked: the model fits,
the transport and the nulls of D162 to D164, the exact power grid of D162, that D163's sections are distinct patients
(`30-2`), and the unified compile of the `48` passing modules of D165.
