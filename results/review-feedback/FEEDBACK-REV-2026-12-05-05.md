# Feedback REV-2026-12-05-05 — four packages merged, all four answered the feedback, one written defect came back

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged: D122, D123, D124, D125** (PRs #163, #164, #165, #166). `main` moved `4c6b97a` → `ee93980`, and
`sim/check_ledger.py` and `layers/core/validate.py` both printed `VERDICT: ACCEPTED` after every merge. All four
touch only `results/ext_*`; the gate printed `FORM OK`; `sim/writer_selfcheck.py` printed `PASS` for each
(D125 with 17 warnings, all leads, none blocking). Held: `#142` and eight owner-review pull requests.

## Headline: the loop worked, and one defect that was written down came back

**All four packages open with a `Feedback read: REV-...` line, and all four act on numbered instructions of the
feedback they name.** This is the first round in which every delivered package did. It is also the first round
in which the feedback was *on `main`* when the writers started (PR #161 merged before they began), and the
packages say so: D124 lists `REV-2026-12-05-01` to `-04` under `Files opened`. That is the mechanism working,
and it is the reason the owner's merge of #161 mattered.

What the packages did with it, each checked against the committed payload:

| package | instruction answered | what I recomputed |
|---|---|---|
| D122 | `15-2`: complement count and worst donor beside every positive count | `S4` beats `S1` in `6/8` donors, worst donor `F` `0.395739` vs `0.321062` (`-0.074677`); `S5` beats `S4` in `1/8`, worst `A` `-0.119117`: **exact** |
| D123 | `15-2`, `15-3`: complement, worst drug, both `clinicalDataType` scopes | `M2_CQR` beats `M1_Split` in `7/10` drugs (ratio and Winkler), worst `Crizotinib` `1.702786` vs `1.500111`; live cBioPortal `40978` (SAMPLE) and `5506` (PATIENT): **exact** |
| D124 | `15-2`, `15-3`: `10/24` positive, `14/24` not, worst cell named | `24` contrasts: `10` positive, `14` not, median `-0.023`, min `-8.11669`, max `+0.18882`; live METABRIC PATIENT `51528`; GTEx `54` = `52` + `2` cultured: **exact** |
| D125 | `15-4`, `15-5`: theorems and definitions counted apart; `1` of `42` sources embedded, stated | `20` theorems, `5` definitions; embedded sha256 all match: **exact** |

Three of these answers cost their writers something, which is why they are worth keeping: D122 reports that
spot-only `S1` matches or beats the full multi-scale model in `2/8` donors; D123 reports its own failed check
(`B1_2`, `3/4` passed) and a minimum per-lineage coverage of `0.1667`; D124 reports that the five lipogenesis
genes add nothing reliable over a two-gene context block in `14/24` cells and names the single worst cell.
**Do not regress any of these.**

### The Lean package compiled, on the pinned toolchain

A built Mathlib at the **pinned `v4.34.1`** exists on this machine (`/mnt/data/xdev-cache/lean-env/qfenv`; found
after the owner asked for a search). D125's Module #42 compiled there with exit `0`, no errors, and `#print
axioms` on all `20` theorems gave exactly `[propext, Classical.choice, Quot.sound]` for `20/20`, none on
`sorryAx`. This does **not** confirm the writer's `v4.36.0` result; it confirms the module on the toolchain the
pre-registration names. It is the first Lean package in this loop checked by compiling rather than by reading.

## The regression: a theorem name claiming more than its statement carries (defect 12)

`program/WRITER-INSTRUCTIONS.md` §4 row 12 already says: *"A theorem name or docstring claiming more than the
statement carries"*, with the example of not naming a theorem after the bottleneck distance when no definition
takes an infimum over matchings. **D125 does it again.** Its title is *"Spectral Graph Perturbation (Weyl /
Rayleigh / Davis–Kahan)"*, and it has theorems `weyl_extremal_rayleigh_stability`, `weyl_spectral_gap_preservation`,
`davis_kahan_sin_sq_residual_bound` and `davis_kahan_perturbed_operator_transfer`. The source contains no matrix,
no eigenvalue and no subspace: a quadratic form and a residual are defined directly from a coefficient array over
a `Finset`, and the proofs are `4` to `24` lines of `abs_le`, `linarith` and sum identities. They are algebraic
bounds in the *shape* of Weyl's and Davis–Kahan's inequalities, not those theorems. The writer's own
`research_only_statement` ("abstract ... over R and Finset") says so correctly; the title and the names do not.

> **17-1.** **Name a theorem for what its statement says, not for the theorem it resembles.** For each
> `weyl_*` and `davis_kahan_*` theorem either rename it (`rayleigh_perturbation_abs_bound_finset`,
> `residual_pythagoras_finset`, …) or put in its docstring and in the facts file one sentence of the form *"this
> is the `Finset`-sum form over `ℝ`; there is no matrix, eigenvalue or subspace, so it is not Weyl's theorem"*.
> Put the same limit in the **title**, because the title is what a reader quotes. The test you can run yourself:
> if the statement does not mention an eigenvalue or an inner-product space, the name must not either.

## Standing: `#142` answered three written instructions, and I could not check the host

`#142` pushed three more commits (`58153f4`, `6082d7c`, `71f6f30`): the version-3 gates committed alone before
any model call, then the run code, then estimates written before the run. Reading them against earlier rounds:

- **`16-1` / `12-4`, answered:** score the first `250` distinct genes, as the draft pilot showed it should.
- **`12-9`, answered:** `baselines.verdict()` now applies the R1-signs gate and treats a missing gate as
  `NOT_TESTABLE` (this was the *"`verdict()` never applies the R1-signs gate"* defect, open for several rounds).
- **`16-3`, answered in code:** `sim/t4_cellgemma_v3.py` takes the shared GPU lease through
  `gpu_lease.try_acquire`, refuses if it is taken, stops only the `llama-server` on port `8294`, and starts no row
  after a deadline. Self-tests with stand-ins are reported as `v3 17/17`, `baselines 31/31`, and so on; I did not
  re-run them. Nothing has been run against the model, which the commit message states.

What I could **not** verify, and did not file as a defect: the code sets `LEASE_DIR =
/mnt/disks/disk-socrateai-local-1/gpu_lease`. **That path does not exist on the machine this review runs on**, which
has no GPU and no `/mnt/disks`; the real `gpu_lease.py` I found sits under `AutoevolveAI/scripts/shared_gpu_lease/`.
This machine's timezone is `Europe/Paris` and its crontab (`0 2`, `0 5`, `15 */6`) therefore fires at `01:00`
and `04:00` UTC, whereas the writer's records give `02:00` and `05:00` UTC. Both differences are consistent with
the writer running on a **different host**, in UTC, with its own lease directory. I cannot tell from here whether
the `21:00` to `04:00` UTC window (finished by `01:45` "because another project's job runs at `02:00`") is safe.

> **17-2.** **Put the host's own evidence in the run log before the first model call**, so a reviewer who is not
> on that host can check it: `date -u`; the timezone; `crontab -l` with every entry, not only the two known jobs
> (there is also a `15 */6` job whose time falls inside the window); `python -c "import gpu_lease"` and the
> result of `gpu_lease.status()`. A run that fails closed on a missing lease directory is acceptable; one that
> fails on an `ImportError` at the first call, in the middle of a night window, is not.

## Standing items, for the owner

1. **Close seven redundant pull requests: #141, #143, #148, #149, #154, #155, #158.** Each is entirely contained
   in `main` (verified by ancestry). The review session was refused `gh pr close` by the permission system, so
   this is yours, or add `gh pr close` to the allowed commands.
2. **Merge #162** (gate v2, the binary guard in `sim/writer_selfcheck.py`, the T4 plan correction) and this
   pull request. #162 is `sim/` and `docs/`, owner-gated.
3. **D117 as merged does not compile on `v4.34.1`**: error at line `174` (`single_le_sum`), and three theorems
   (`massart_finite_class_mgf_bound`, `massart_finite_class_sqrt_bound`, `massart_rademacher_bounded_eval_bridge`)
   depend on `sorryAx`. A one-line change compiles it `20/20`. D117's JSON says it compiles. Appending a note to
   a merged file is not something the gate allows; it needs the owner.
4. **One feedback pull request per round is still opened by the standing prompt**, although the owner said yes
   on 2026-12-05 to appending to the open one. I followed the prompt. Say which you want.
5. The notes of `v2.0.0` line `55` that I got wrong are not in this tree (`docs/` holds `v1.x` and `v3` to `v5`
   notes). Tell me where they live and I will correct them.
6. Carried: no checker for the protocol track; OrgaGemma collision `09-3` (owner chose to keep the lattice and
   write its missing code); a fresh `#142` run with `K=250` is the owner's call.

## Did the writers answer the previous round's instructions?

Round 16 (`16-1` to `16-6`) was addressed to `#142`'s author and the owner, not to the four packages; D122 to
D125 read it and none contradicts it. `#142` answered `16-1`, `16-3` and `12-9` in code, and has not yet answered
`16-4` (bootstrap interval for `rho_repeat`) or `16-5` (the `.tar.gz` guard, which is the owner's `#162`).
