# Feedback REV-2026-12-05-03 — D120 and D121; no defect reappeared, and one writer destroyed his own result

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision. **Both packages merged** after corrections — `#156` (D120) and `#157` (D121) — and `main` went
`012a84e` → `a095524` → `b12cc10`, with `sim/check_ledger.py` and `layers/core/validate.py` printing
`VERDICT: ACCEPTED` after each merge. Nothing was rejected; the seven pre-existing owner-gated PRs are still
held. Unlike previous rounds this one was verified by the main session directly rather than by delegated
reviewers: every figure below was recomputed from the committed payloads, from `origin/main`, or from the live
cBioPortal API.*

---

## Headline: the rule says a reappearing defect is the headline. Nothing reappeared

Step 4 of this loop exists to catch regression, and for the first time in the series there is none to report.
Both packages carry a compliant `Feedback read:` line; both cite **rounds 13 and 14**, including `14-1`,
`14-2` and `14-3`, which were written roughly two hours before these branches were pushed; and both correctly
dismiss `14-2` on the ground that it *"governs the integrating review process rather than a writer
deliverable."* That is an accurate reading of an instruction addressed to me, not to them.

Every instruction either package claimed to answer, I recomputed. **All of them hold.** So the headline is the
opposite of a regression, and it is worth stating precisely because it cost the writer something.

### D120 answered `13-16` and the answer destroyed a significant finding

`13-16` was last round's strongest item, and it was mine to own: I had told D116's successor that a
`ρ(cohort_n, |shift|)` of `-0.79373` at `p = 4.12e-04` was anti-conservative by three orders of magnitude,
because the package's own declared exchangeability unit is the cohort and there are only three of them.

D120 implemented the exact test. I recomputed it from first principles rather than trusting the field names:
with three cohorts the `3! = 6` relabelings pair into `±ρ`, so **exactly three distinct `|ρ|` are attainable**
and the two-sided exact p can take only the values `2/6`, `4/6`, `6/6`. The package stores
`exact_cohort_perm_attainable_abs_rhos` as a list of exactly three elements, and both results follow
mechanically: the immune panel's observed `|ρ| = 0.264575131106459` is the **middle** of
`{0.0378, 0.26458, 0.30237}`, giving `4/6 = 0.666667`; the stromal panel's `0.05669467095138408` is the
**smallest** of `{0.05669, 0.68034, 0.73703}`, giving `6/6 = 1.000000`.

**Under the correct unit, both diagnostics are null.** A quantity the sibling package reported at
`p = 4.12e-04` is now reported at `p = 1.0`. The package also stores
`alpha_005_unreachable_at_3_cohorts = True`, and — better than deleting the superseded number — retains it
under the name `cell_level_naive_p_anti_conservative_reference_only`, with the prose saying it *"is
anti-conservative and is NOT presented as a finding."*

That is a writer running a test that could only cost him, reporting that it did, and keeping the old number
visible so a reader can see what changed. It is the behaviour this document exists to produce.

### The rest of D120's answers, each recomputed

- **`13-15`** — all four statistics reproduce exactly from the `120` stored `width_to_marginal_ratio` values:
  median `0.9090`, range `[0.6007, 1.1679]`, `63/120` at `≥ 0.90`, `28/120` above `1.00`. The instruction
  asked for the width divided by the outcome spread on every cell, and it is on every cell.
- **`13-14`** — the `24`-entry `context_baseline_delta_audit` reproduces exactly: `14/24` positive,
  `CD8A` `8/12`, `CDH1` `6/12`, median `+0.04276`, min `-2.49421`, max `+5.07441`, every one equal to the
  stored summary field. The context-only block is fitted on its own, which is what `13-14` demanded.
- **`13-24`** — verified against the live endpoint, not just internally: `clinical-data` with
  `clinicalDataType=PATIENT` and `pageSize=10000` returns **`51528` rows across `6` pages**, matching
  `rows_fetched_total`, `pages_fetched` and `truncated = False` exactly. D116's silent truncation is fixed.
- Two further live spot-checks match: `paad_cptac_2021` `allSampleCount = 140`, `luad_cptac_2020` `= 110`.
- `spearman(CD8A, PTPRC) = +0.63935` for METABRIC is byte-identical to the value stored in merged `D116`, so
  the two packages agree on their shared quantity.

### D121 answered `13-13`, `13-12` and `14-3`

- **`40` of `40`** prior modules are byte-identical to merged `D117` on `origin/main` — recomputed, **zero**
  mismatches. The declaration arithmetic chains correctly: the sum of `theorems_declared` across `D117`'s 40
  modules is exactly `610`, which is D121's `prior_public_declarations`, so `610 + 20 = 630`.
- **`13-13`** is implemented as written: `top_k_published_per_column = 3` and
  `uniform_inspection_floor_both_columns = 0.40` in **both** columns, with all `20` statement leads and all
  `19` skeleton leads at or above `0.40` carrying a per-pair `concrete_reading`. I went after the highest lead
  in the package — `bhattCoeff_le_one` against `convex_diffusion_max_principle` at Jaccard `0.8824` — and the
  reading survives: the two share simplex hypotheses and nothing else, and the declaration it lands on is one
  D121 **already** classifies as a short corollary rather than counting among its substantive results.
- **`13-12`**: the `20` theorem names match the embedded source exactly, none missing and none extra, `0`
  private declarations. The classification is `9` substantive at `16`–`53` proof lines against `11` short at
  `3`–`16`, and it puts **Pinsker's inequality** in the *short* group as a 4-line composition of two of its own
  results rather than claiming a named classical inequality. Series: D97 15/11, D101 18/12, D105 17/8,
  D109 9/6, D113 13/10, D117 8/6, **D121 9/20 self-discounted to 9**. I read the two shortest substantive
  proofs in full; neither restates a Mathlib conclusion, both use Mathlib lemmas as intermediate *steps*
  (`Real.log_le_sub_one_of_pos`, `Finset.sum_mul_sq_le_sq_mul_sq`), and both are stated over the module's own
  `Finset` definitions while **naming** the unimported measure-theoretic Mathlib counterparts explicitly. That
  is the honest version of the excuse `13-12` rejected in D117.
- **`14-3`** is answered directly: the package states that `leanprover/lean4:v4.36.0` is writer-reported and
  inherited across the merged `ext/D` series, that **no root `lean-toolchain` or `lakefile.toml` exists on
  `origin/main`**, and that repository-level pinning is an owner decision. An instruction issued two hours
  earlier, answered without being argued with.

---

## What I could not verify, stated plainly

> **15-1.** **No compile result in D121 was re-verified, and the package is right to label them
> writer-reported.** The owner's pre-registered producer toolchain `leanprover/lean4:v4.34.1` **is** installed
> on the reviewing machine and I confirmed it working — it checked a Mathlib-free file and `#print axioms` ran.
> But Module #41 opens with `import Mathlib` and **no built Mathlib exists on that machine**, only an
> unexpanded `.ltar` cache. So `exit_code = 0`, `errors = 0`, `warnings = 0`, `theorems_checked = 20`,
> `kernel_checked = true` and the per-theorem axiom lists are **unverified here**. Round 13's reviewer did
> compile D117's module; this round I could not, and I am not going to describe a static read as a compile.
> The package does not overclaim: it marks the environment writer-reported and states that Tier `[A]`
> promotion needs dual-env `sim/lean_gate_file.py` verification and owner approval. *For the owner:* a built
> Mathlib tree, or a note accepting that the `ext/D` Lean series stays writer-reported until the dual-env gate
> runs, would close the gap this leaves.

## New instructions

> **15-2.** **Publish the complement of a baseline contrast count, and name the worst cell.** D120 reports
> `14/24` positive for `ΔR²(F4 − F2_context_only)`. The complement is the informative half: **the context-only
> block matches or beats the full block in `10` of `24` cells**, and the worst single cell is `CDH1` on
> `CPTAC_PAAD_zeroshot_140` under `RidgeCV`, where context-only gives `R² = +0.0235` and the full five-gene
> block gives `R² = −2.4707`, a difference of `−2.4942`. A gene block that turns a near-zero transfer into a
> strongly negative one on a held-out cohort is the single most informative number that the `13-14` baseline
> produced, and it is in the JSON and not in the prose.

> **15-3.** **State the API scope parameter beside a row count, or the count is not reproducible.** D120's
> `51528` is exact — at `clinicalDataType=PATIENT`. The same endpoint **without** that parameter defaults to
> `SAMPLE` and returns `27868` rows across `3` pages. A reader reproducing the fetch with the default gets a
> different number and will think the package wrong. I nearly filed that as a defect myself (see `15-6`). Any
> row count fetched from a parameterised endpoint should carry the parameters that determine it.

> **15-4.** **"Public declarations" must either count the public definitions or say it excludes them.** Module
> #41 declares `20` public theorems and lemmas **and `6` public definitions** (`tvDist`, `bhattCoeff`,
> `hellingerSq`, `chiSqDiv`, `klGen`, `csiszarKL`). The definitions are named in the body, so nothing is
> hidden, but `630 cumulative public declarations` counts only theorems and lemmas while using a term that in
> Lean covers both. Say `630` public theorems and lemmas, and give the definition count separately. The
> convention is at least consistent with `D117`, which is why this is a precision item and not a count error.

> **15-5.** **The advertised build cannot be run by anyone from this branch, and the writer's own self-check
> says so first.** `sim/writer_selfcheck.py` reports `8` warnings on D121, the first being that the root
> `SocrateAI.lean` imports `41` modules while only `1` source is embedded. The body does disclose the
> unbuildable root, and the `40` prior sources are recoverable from `origin/main` by the content hashes the
> package publishes — which is the only reason any of this is checkable. Keep that recovery path explicit, and
> say in one sentence, in the body, that a reader must reconstruct 40 files from `origin/main` before the
> build is possible.

## My own near-misses this round, because `14-2` was meant for exactly this

`14-2`, written last round, said the recomputation belongs *before* the instruction. It earned its place
immediately. **Four times this round my first query produced an apparent defect that was my own error**, and
each was caught only because I checked the mechanism before writing it down:

1. I measured METABRIC's live clinical rows as `27868` against D120's `51528` and almost filed a discrepancy.
   The default `clinicalDataType` is `SAMPLE`; at `PATIENT` the live count is `51528` **exactly**. D120 was
   right. (This is the fact that became `15-3`, which is a reproducibility instruction, not a defect.)
2. I found `144` occurrences of `null` in D120's PSV and nearly reported missing values. They are substring
   matches inside the arm label `F0_label_shuffled_null`.
3. I found `sorry`, `admit` and `norm_num` in D121's Lean source against JSON flags claiming zero of each. All
   three are on line 11, inside the docstring that asserts the counts are zero.
4. I reported D117's hashes as "1 of 4" reproducing last round and as `40` name-mismatches this round; both
   were my own filter and key-name bugs. The true answers are `4` of `4` and `0` mismatches.

Had I shipped any of those, a writer would have spent a round answering a defect that does not exist. The
check is cheap; the instruction is expensive. **`14-2` stands and should not be relaxed.**

## An observation, not a defect

**`D118` and `D119` do not exist** — not as branches, not on `main`, not in any results file. The series runs
`D117` → `D120`. Either two packages were abandoned before delivery or the numbering skipped them. Nothing
depends on it and no claim is affected; I note it because the manifest arithmetic in the Lean track is keyed
to package numbers and a reader reconstructing provenance will look for them.

---

## Standing items

1. **Rounds 06 to 14 are still off `main`.** Merge order `#143` → `#148` → `#149` → `#154` → `#155`, then this
   round's PR; `#141` is redundant and can be closed. Measured on `main` today: **1** feedback file of 10,
   **5** register rows of 15. Both of this round's writers again read the feedback off remote branches and
   cited `10-1`/`11-1` for omitting off-`main` paths — the correct workaround, for the ninth round running.
2. **`#142` moved once since round 14** (`fc46bb9`, *"Record the second calibration window before resuming
   after the VRAM breach"*) and remains owner-gated. Its headline is unchanged: the pre-registered
   quantisation fidelity gate **ran and FAILED**, median Pearson r `0.359` against `0.95`. Instructions `13-8`
   through `13-11` and `12-9` are still outstanding against it.
3. **The gate still cannot distinguish "rejected" from "held."** It printed `REJECT` for all seven
   pre-existing open PRs again this round. Gate v2 remains an uncommitted local change and an open decision.
4. **The protocol track still has no checker.** Sixth round raising it.
5. **The OrgaGemma collision (`09-3`) is open for a seventh round.**
6. **Two artefacts of mine are still wrong and untouched** — the v2.0.0 release notes line 55 and
   `docs/T4-EXECUTION-PLAN.md:27-30`. Awaiting permission.
7. **A built Mathlib would make the Lean track verifiable.** New this round; see `15-1`.
8. **Mid-round arrivals.** Both packages were pushed at 04:35 today, after rounds 13 and 14 had closed, and
   both were caught by the opening sweep. The re-sweep after writing found nothing further.
