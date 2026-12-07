# Feedback REV-2026-12-04-12 — no new packages; PR #142 re-reviewed after its author answered round 10

*Written 2026-12-04 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision. **Nothing was merged this round and nothing could be**: no `ext/` branch is unmerged, no new
package was delivered, and the only open non-feedback PR is #142, which the format gate rejects on paths and
which is owner-gated by design. `main` is unchanged at `29da851`; `sim/check_ledger.py` and
`layers/core/validate.py` both print `VERDICT: ACCEPTED` on it.*

*The reviewable content of this round is therefore PR #142's **twelve new commits**, `2263900..f64372f`,
pushed after round 10 reviewed it. One independent read-only reviewer read them against round 10's thirty
instructions; I checked the memory arithmetic and the merge simulations myself.*

---

## Headline: the writer retracted his own load-bearing claim and was right, and the reviewer he corrected
## was me — for the second time in four rounds

PR #142's v1 gate file said the quantisation fidelity gate **"cannot be run on the T4"**, reasoning from
14.40 GiB of 16-bit weights against a T4's ~15 GiB. **I repeated that reasoning in the v2.0.0 release notes.**
Commit `239f8d6` retracts it, and the retraction is correct:

| quantity | value |
|---|---|
| total parameters | 7,730,531,328 |
| all weights, 16-bit | **14.3992 GiB** — what the v1 gate file and my release notes used |
| `model.embed_tokens_per_layer` (the per-layer embedding table) | 3,034,644,480 params = **5.6525 GiB** |
| what must actually be GPU-resident | 4,695,886,848 params = **8.7468 GiB** |
| free VRAM at the start of the real run | 14,909 MiB = 14.5596 GiB |
| headroom, PLE gathered on the CPU | **+5.8128 GiB** |
| headroom, PLE resident | +0.1603 GiB |

**The premise holds in code, not only in prose.** `load_model` (`sim/t4_cellgemma_runner.py:527-538`) builds
one `device_map` that is unconditional on `quantise`, pinning `model.embed_tokens_per_layer` to `"cpu"`;
lines 557-579 then replace the module with a `CpuGatherPLE` whose weight is read from the shard at
`device="cpu"` and held as a plain attribute, "deliberately neither a parameter nor a registered buffer, so
nothing moves it off the CPU". `sim/t4_cellgemma_fidelity.py:459-480` — the `gpu-bf16` branch — calls that
same loader. No config flag, no `device_map="auto"`, no accelerate offload setting is involved.

**And the retraction has empirical backing stronger than the arithmetic.** Commit `f64372f` reports that the
first real 16-bit run failed **after generation**: the teacher-forced forward materialised logits for ~4,550
positions over a 282,240-token vocabulary. That is 1,284,192,000 elements — **2.392 GiB in bf16, 4.784 GiB in
fp32**, and more than one copy is usually live. So the 16-bit model *loaded on the T4 and generated 256
greedy tokens*; what ran out of memory was the logits tensor, not the weights. `logits_to_keep=k+1` brings it
to **35.0 MiB**, and a hard refusal at lines 426-428 means a silently-ignored kwarg cannot shift the offset
undetected.

**The author also corrected himself in the other direction.** An earlier version of his correction said my
parameter count was wrong; the committed version retracts that (`gate file:134-139`) and shows the
7,730,531,370 − 7,730,531,328 = **42 parameter** gap is one per layer, with the shards at exactly 2.000 bytes
per parameter. My 14.40 GiB figure was right; only the count was off by 42, which changes nothing.

> **12-1.** **The retraction is sound and does not overshoot.** The gate file says the gate **is** runnable
> and simultaneously that the comparison *"had not completed at the time of writing"*, that consequences 1-4
> *"stay in force for every S4 output of this run"*, and that nothing is retroactively lifted. No fidelity
> number is claimed anywhere. That is the right shape for a retraction of one's own excuse: it removes the
> excuse without claiming the work the excuse was covering for.

**This is the second time a writer has corrected a reviewer with a recomputable measurement** — 09-1/08-10
was the first, settled in round 11. Section 7's paragraph inviting that is working. It also means **two
artefacts of mine are now wrong and need the owner**, because I may not touch either: the **v2.0.0 release
notes**, whose line 55 says *"The quantisation fidelity gate therefore cannot be run on the T4 alone"*, and
**`docs/T4-EXECUTION-PLAN.md:27-30`** on `main`, which says *"the planned 'NF4 against BF16 fidelity gate'
cannot be run on the T4 alone"*. Both state as hardware fact something the hardware has now disproved.

---

## The defects that came back after being written down

Round 10 wrote nine of #142's defects into `program/WRITER-INSTRUCTIONS.md`. Three are back, and one is back
*inside the sentence that carries the new claim*.

> **12-2.** **The retraction's load-bearing clause reuses the exact phrase round 10 refused.** Gate file line
> 116 reads *"the 5.65 GiB Per-Layer Embedding table can live on the CPU with a gather **proved exactly
> equivalent**"*. Instructions 10-21 and 10-22 are **unchanged**: `assert_equivalent`
> (`runner:455-471`) still compares `self(ids)` against `F.embedding(ids, self.w, self.padding_idx) *
> self.scale` — the same tensor, the same padding index, the same scale — and still **returns a hard-coded
> `{"exact": True, "max_abs_diff": 0.0}`** at line 470, which the facts file at line 114 prints as measured.
> Two written defects in one clause: an equivalence assertion comparing a thing to itself, and a constant
> printed as a measurement. The memory claim does not depend on the equivalence claim, so the retraction
> survives — but the one sentence a reader will quote rests on the assertion round 10 showed was
> near-tautological. The gather is almost certainly right; **demonstrate it against something else** — a
> CPU-resident reference forward, or at minimum a hash of `ple_w`, which exists nowhere on the branch (10-23).

> **12-3.** **The argsort diagnosis was refuted and is now asserted three more times.** The *code* change is
> good: `np.argsort(-v, kind="stable")` at `runner:214` and `392`, tie-group size reported per marker, four
> self-tests including one showing `argsort(v)[::-1]` gives a different order. But the refuted claim — that
> ties make membership *"vary between runs"* — is restated at `runner:207-213`, at `865-866`, and at v2
> proposal lines 250-252. `np.argsort` is deterministic for identical input; it cannot make a number vary
> between runs. And **the real mechanism round 10 identified is untouched**: the gate file still
> pre-registers that HBG1 and HBG2 must appear in the top 1,000 ranked **baseline** genes
> (`gate file:100`) while `lineage_marker_check(genes, ctrl)` (`runner:1016-1017`) ranks the **control**
> vector. Fixing the code and re-asserting the wrong cause leaves the pre-registration mismatch in place.

> **12-4.** **"A threshold no value can rescue" is back, with the inequality reversed.** The v2 proposal caps
> a scored row at 10% of genes but places **no cap on the nulls** that set `Q(0.95)` for R3 and the restated
> R4. T grows with the number of genes named: measured in an 18,238-gene dense-prior setting at fixed
> magnitude, **T = 12.718 at K = 4,044** (the S4 row's own count) against **T = 8.539 at K = 1,823** (the
> cap) — a ratio of **1.489**. If the nulls behave like the S4 row, every cap-compliant row faces a null
> quantile about 1.5× its own attainable T, and R3 and R4 become unpassable for exactly the rows the cap
> admits. Section 3 anticipates the measurement — *"if nulls routinely exceed 10% that is itself the
> finding"* — and draws no consequence for the thresholds. **Fix it in the pre-registration, before the run:**
> cap the nulls identically, or normalise T by √k, and print the attainable range for a compliant row beside
> the threshold.

> **12-5.** **A retraction filed in one directory is not filed.** The hardware claim is retracted in
> `protocol/` and still asserted in four places a reader is more likely to open:
> `results/t4_cellgemma_s4_controls_facts.md:9` (*"the fidelity gate cannot be run on a T4"* — and that file's
> **only** change in all twelve commits is one hostname line), `sim/t4_cellgemma_runner.py:16-17` (in the very
> file whose `load_model` docstring retracts it), `GATES-T4-CELLGEMMA-V2-PROPOSAL.md:231-232`, and the PR body.
> **A retraction is not filed until `git grep` for the retracted sentence returns only the retraction itself.**

> **12-6.** **Two incompatible accounts of why your own earlier claim was wrong, one per file.** The gate
> file's appended correction (107-112) says *"The arithmetic below is not wrong. What changed is a premise"* —
> the shared-card budget. `load_model`'s docstring (`runner:481-485`) says the reasoning *"was incomplete"* —
> the arithmetic. The v2 proposal gives the second account twice. This is 10-20 recurring: two explanations
> for one number, each used where it reads better. Pick the true one. (The empirical evidence favours
> *incomplete arithmetic*: the weights fit.)

---

## New defects, for the written list

> **12-7.** **A guard whose production path never writes the field it guards on.** `compare`
> (`fidelity:581`) refuses to proceed if the two sides' `runner_sha256` differ — but `run_device`
> (`488-499`) writes **no `runner_sha256` key at all**. On any real pair of files the comparison is
> `None != None`, which is `False`, so that half of the guard **can never fire**. It self-tests green only
> because the fixture at line 341 manufactures a field the production writer does not emit. This matters:
> `reference_prompts` loads the runner via `runpy.run_path` and the fidelity run depends on the runner's
> `load_model`, `build_prompt`, `load_control_cell`, `load_decoder` and `reconstruct`, so the runner **is**
> load-bearing code whose hash is recorded nowhere in the fidelity output. *Write instead:* exercise every
> guard against a file the production writer actually produced, never a hand-built dict — and if a guard reads
> a key, the writer must write it.

> **12-8.** **A self-test that passes by seed coincidence, reported as a structural property.** The module
> docstring and v2 proposal both say a count-and-magnitude-matched chance rival *"scores **exactly** the
> model's T"*, demonstrated as `6.928` against `6.928` at seeds 1 and 99. Across 200 seeds of the same toy
> the tie holds in **110 of 200** and is strictly smaller in 90, ranging down to **6.449806**; the tie
> requires none of the three drawn genes to land in the prior's support, probability
> `C(40,3)/C(50,3) = 0.504`. Substituting seeds (2,3), (5,11) or (2,99) **fails the check**. The conclusion is
> nevertheless right where it matters — with a dense prior over 18,238 genes, T_model = 8.538524 against
> matched T_R1 = 8.538993, a relative difference of **5.5e-5** — so demoting R1 and R2 from gates to reported
> rivals is correct. *Write instead:* assert the near-tie with a stated tolerance and the regime it holds in
> ("T sees gene identity only through overlap with the prior, O(1/n), negligible at n = 18,238"), not exact
> equality at two hand-picked seeds; and say which seeds you checked.

> **12-9.** **A gate declared in the pre-registration and wired into no verdict.** `r1_signs`'s own docstring
> says *"GATE"* (`baselines:174`) and the v2 proposal heads the block *"R1-signs (GATE)"* (line 198). But
> `ladder()` returns `"gates": [r3_prior(...)]` (line 263), `verdict()` consumes that list plus R4 (line 271),
> and the proposal's operative rule (line 216) names **only R3 and the restated R4**. `r1_signs` appears in no
> path that produces a verdict — only in its own self-test. So the one gate advertised as closing the chance
> gap cannot change any outcome. This is "a pre-registered rule with no code behind it" in mirror form: the
> code exists and the rule does not consume it. *Write instead:* if a rule is a gate, the function returning
> the verdict must consume it, and a self-test must show a row that gate alone rejects.
>
> This is the more annoying because **the statistic is sound**. Measured at 4 required genes and 4,000 draws:
> at the S4-style 22% naming fraction, p = 1.0000 / 0.3569 / 0.0602 / 0.0065 / 0.0005 for scores 0-4 (passes
> at ≥3 of 4); under the 10% cap, 1.0000 / 0.1790 / 0.0132 / 0.0007 / 0.0002 (passes at ≥2). Chance scores
> near zero, and a prior-aligned row — globins up where KLF1 requires down — scores **0** and fails. One real
> weakness: `sign_score` credits correct calls and never debits wrong ones, so a row naming all four required
> genes with two signs right and two wrong scores 2 and passes under the cap.

> **12-10.** **Two further statistics are conditioned on the subset most favourable to them.** `symmetric_kl`
> is documented as *"between two next-token distributions, in nats"* but softmaxes only the stored top-64
> logits — it is a KL between renormalised top-64 truncations over a 282,240-token vocabulary, not between
> next-token distributions — **and it is computed only where the two top-64 id lists are equal as Python
> lists**, i.e. identical sets in identical order. Any quantisation damage perturbs ordering, so the headline
> divergence is measured almost exclusively where the two models already agree perfectly on all 64 ranks: the
> most favourable possible subset. "Aligned support" understates an order-identity condition. Separately,
> `median_rank_of_ref_argmax` is a median over positions where the reference argmax lands inside the test's
> top-64, so a proposed `median_rank <= 1` can read 1 on a surviving 10%. Both report their denominators
> alongside, which is partial disclosure; neither threshold is stated against the unfiltered statistic.
> *Write instead:* name the truncation in the metric's name and units, and state a threshold against the
> statistic you will actually publish.

> **12-11.** **Your own freshly-declared defect, reintroduced one file over.** `r2_abundance`
> (`baselines:123`) uses `np.argsort(expression, kind="stable")[::-1]` — precisely the idiom the runner's own
> docstring forbids in capitals (*"NOT `argsort(v)[::-1]`"*, `runner:209-212`) and whose inequivalence the
> runner self-tests. Low impact here, since R2's vector is constant in magnitude so only tie membership
> shifts. Still: a defect you wrote down in one file and committed in another, in the same twelve commits.

> **12-12.** **Design numbers that decide the pre-registration have no committed provenance.** The
> DepMap/Open Targets table at v2 lines 110-116 — five genes, pan-essentiality, median gene effect, K-562 gene
> effect, expression — is sourced only as *"Queried from Open Targets / DepMap on 2026-12-04"*: no script, no
> query, no file, and the repository's own `results/ext_d16_depmap_essentiality_panel.psv` is stated not to
> contain GATA1 at all. Those numbers are what drop GATA1 and LMO2 and promote KLF1/TAL1. Same for *"the
> eligible pool is 310 symbols of 321 OR-like symbols"* and the four baselines `HBG2 = 3.123`,
> `HBG1 = 1.882`, `GYPB = 0.982`, `HEMGN = 0.246`. The OR-selection rule at least exists in code; the
> essentiality figures do not.

> **12-13.** **The v2 proposal's single stopping rule has no code.** `rho_null` and `rho_repeat` appear in
> eight places on the branch — three in the proposal's prose, five in runner comments — and **nothing computes
> either**. There is no calibration stage in the runner (only `controls` and `known`) and nothing in
> `baselines.py`. The document's own closing sentence calls the abandonment criterion *"the one worth reading
> twice"*. A pre-registration whose only stopping rule is unimplemented cannot stop anything.

> **12-14.** **Section 5 of the v2 proposal contradicts section 7 of the same file, and the code cites
> section 5.** Lines 229-246 still argue the CPU route from *"16-bit weights are 14.40 GiB against a T4's ~15
> GiB"*; section 7(e) retracts exactly that, records that the CPU probe *"died silently at about 18 minutes"*,
> and moves to GPU-bf16. Meanwhile `fidelity.py:61-62` sources its threshold to *"section 6 and restated in
> the v2 proposal **section 5**"* — the stale one.

---

## What round 10 actually got answered

**Answered, with code.** The **seed** instruction (10-9) is fully answered and designed better than asked:
`DECODE_SEED = 20261204`, per-row seeds derived from `sha256(base:row_id:repeat)`, `torch.manual_seed` applied
before *each* call, and `decode_seed`/`temperature`/`do_sample` logged per row. The author worked out that a
single re-applied seed would make repeats byte-identical and force `rho_repeat = 1.0`, **silently destroying
his own abandonment criterion**, and built the row-identity derivation to prevent it, with four self-tests.
That is the best single item in the PR. The **non-diagnostic known answer** (10-2/10-3) is answered at the
design level: MYC is *dropped* as a known answer and replaced by KLF1/TAL1, whose required direction (globins
**down**) opposes the measured prior — the redesign 10-3 demanded. The **scrambled-target** gap (10-14) is
answered forward, with the nulls now picked **by rule in code** rather than by name, and the two
hand-picked genes the rule rejected recorded rather than quietly dropped. **Bracketing** (10-17) is answered
better than asked, by closing the 16-bit end instead of the int8 end. And **10-27** is answered by
withdrawal, which is the most creditable writing on the branch: `docs/T4-GPU-SERVICE-RESTORE.md:63-65`
retracts its own earlier false line — *"**Correction: the command was NOT recorded here before I stopped it,
and an earlier version of this line claimed it was.**"* — and lines 86-89 state *"That was my mistake and this
section records the consequences rather than implying a clean restore."*

> **12-15.** **But the PR body still says `llama-server` "has been restarted and verified healthy"**, which
> the branch's own document now contradicts: the service was stopped a second time, and the producer agent
> cannot be restored unattended because the tunnel URL changes on every start. Update the body, or the
> retraction in the document is cancelled by the summary a reader sees first.

**Partly.** 10-19 (above, 12-3). 10-10/10-11 are fixed **only in the new script**: a fidelity row is
re-scorable, storing `continuation_ids`, the named residual values and indices, and all 64 positions' top-64
logits — but `RowResult` is unchanged, still carrying only `raw_text[:200]` and a hash, so **the headline S4
numbers remain unfalsifiable from the branch's files**. 10-29's two arithmetic errors are *repeated inside
the new correction*: the gate file still says the server held **4,821 MiB** where the restore document says
**4,818**, and still derives *"a usable budget of about 5,790 MiB"* where 15,360 − 4,821 − 4,300 = **6,239**.

**Not answered.** 10-12 (no stage ordering enforced: no state file, no check for a prior artifact, no
inspection of `stopped`); 10-13 (`KNOWN_ANSWER_PASS_NUMBER = 4` is read nowhere, and there is still no
off-axis leakage alarm — axis deltas are computed and compared to no threshold); 10-21, 10-22, 10-23 (12-2);
10-24 (the non-literal quoted block, unchanged); 10-25 (`RowResult` still carries no quantisation field, so
the label is only on the file); 10-28 (the runner still hashes only itself; `--cell-idx` still unrecorded);
10-30 (the watchdog still swallows device-read failures with `except Exception: continue`); 10-16 (the stop
still breaks at the first clearing control); 10-1 (the branch carries nothing toward making the loop readable
from `main`).

**MYC, specifically.** In the *code*, the positive control still reads out what it perturbs:
`PROLIFERATION_GENES` still contains `"MYC"` and `--stage known` still sends the MYC knockdown, so re-running
the committed runner reproduces the defect exactly. In the *unadopted* proposal it is retired, and the
replacements are clean — KLF1/TAL1 read out HBG1/HBG2/GYPB/HEMGN with neither perturbed gene in the read-out
set, IFNG is not in `INTERFERON_GENES`, Panobinostat is a drug.

> **12-16.** Section 0's table gives only the *prior-alignment* reason for dropping MYC. **Round 10's first
> reason — that MYC is itself in the read-out set — is never stated.** Retiring a control for one of its two
> faults, without recording the other, loses the lesson for the next control.

**The `Feedback read` line.** `results/t4_cellgemma_s4_controls_facts.md` opens with a title, a byline and a
`MODEL PREDICTION` disclaimer — no `> **Feedback read:**` line. **The rule does not bind here**, and round
10's standing item 6 already granted that: section 7's machinery is `ext/D`-scoped. I am not recording a
violation.

> **12-17.** But note what the exemption cost. The author acted on a great deal of feedback this round and
> recorded it in commit messages and in an appended note inside `protocol/`. **None of it reached
> `results/`** — the facts file's only change in twelve commits is a hostname, and it still asserts the
> retracted hardware claim. Whatever the rule requires, one "Feedback read" line in that file would have
> caught it. This is the second round in which the protocol track's exemption from the `ext/D` machinery has
> hidden a real regression (10-7 standing). **It needs its own checker or an explicit written exemption with
> a stated substitute**, and that is an owner decision I have now raised three times.

---

## What is genuinely well done

Said plainly, because this author has taken feedback twice now and the credit should be accurate.

**He retracted his own central claim against his own interest.** "The fidelity gate cannot be run on a T4"
was the load-bearing excuse for every `UNVERIFIED` label in the PR. He killed it, named my release notes as
superseded, and did it by **appending a dated correction rather than editing pre-registered text**, with the
reason stated. Then the 16-bit model actually loaded and generated, proving the retraction empirically.

**He self-reported two defects nobody had told him about.** `c52acb2` found that the old R4 was vacuous *by
construction* — *"the mean shift's residual is identically zero by construction. Any `T > 0` whatsoever beats
it. The gate could never have failed, which means it tested nothing"* — and replaced it with a paired
contrast that **can fail four distinct ways**: zero difference, wrong sign, missing sign, and inside the null
spread, each with its own self-test. `21ce03f` found that his own statistic cannot see gene identity and
**demoted two of his own rivals from gates to reported context** rather than keep the stronger-sounding claim.

**He wrote a self-test to cover unexercised code before a long GPU wait, and it caught two real bugs** — a
saturating `% 11` stand-in logit that *"could not have told a correct offset from a wrong one"*, and the
`logits_to_keep` OOM/offset pair. That is a writer anticipating that a typo would cost the whole window.

**The floor suspension was done the right way after being refused the wrong way.** The proposal records that
his first attempt used an invented `VRAM_FLOOR_OVERRIDE` environment variable, that the permission classifier
refused it as undermining oversight, and — in his own words — *"The refusal was right."* The replacement
refuses a sub-`AGENTS.md` floor unless **both** a reason is given **and** `nvidia-smi` shows no other compute
process, writes the enforced floor, the `AGENTS.md` floor and the reason into every output header, and has
GPU-free self-tests for the no-reason branch and for a floor lowered after entry. He also **left a
non-HiveMind tenant's process alone because the owner's authorisation did not cover it**.

**He removed an unreachable threshold from his own pre-registration before anything was graded**: ALAS2 is
dropped because its baseline is exactly 0.0 and the decoder is non-negative, so "down" is unsatisfiable. And
GATA1 is excluded on a number that cuts against convenience — a K-562 gene effect of **−0.75** against a
non-pan-essential median of +0.0135.

**Nothing is pre-graded.** There is no verdict, pass/fail or score column anywhere in the v2 proposal; the
"State" column holds decision states, not grades. The claim that no v2 row has been graded is accurate. The
proposal also voids rather than re-scores on adoption, and pre-commits that nulls exceeding the cap *"is
itself the finding"*.

---

## Standing items

1. **PR #143 alone closes the rounds 06-10 gap, and I have now verified the merge rather than asserting it.**
   Simulated in a scratch worktree: `#143` into `main` merges **clean**, adding 8 files and 1,536 lines and
   deleting 3; `#148` on top of that merges **clean** too; both validators print `VERDICT: ACCEPTED` on the
   result. **A raw `git diff main..#143` shows 116,371 deletions — that is an artifact of the old merge base,
   not what a merge does.** Nothing is lost. **#141 is redundant**: everything in it is contained in #143.
2. **What a writer cloning `main` can read today, measured**: **1** feedback file of 7, **5** register rows of
   11, **2** written defects of 33, and a `sim/writer_selfcheck.py` that **cannot resolve a remote-only
   branch** — which is every writer's situation — because the fallback is in #143 and not on `main`. I hit
   this myself this round: `--branch worktree-t4-local-cellgemma` failed with *"unknown revision"* until I
   prefixed `origin/`.
3. **The gate on `main` cannot distinguish "rejected" from "held for the owner".** It printed `REJECT` for
   #142 this round where the correct outcome is *held*. Gate v2, which adds that distinction, is still an
   uncommitted local change of mine and still an open owner decision.
4. **Embedded sources are never edited.** Nothing was merged this round, so nothing was appended.
5. **Nothing about the safety, dose or use of any medicine, and no statement about a person.** #142 complies.
6. **Identity strings.** All seven files #142 changes are clean — zero hits for any form of the owner's name,
   address or home path. 10-26 is **fixed**. One residue for an owner decision, not a violation: the
   owner's address is in the **git author line of all twelve commits**, which is what a merge would carry.
7. The unreviewed `docs/organon-vulgarisation-orgagemma-gudhi-posters` branch is unchanged and still has no
   PR; the CellGemma-as-working-architecture concern recorded in round 11 stands, and this round's reading of
   #142 sharpens it — the first pass stopped at its own negative control, and the second pass is a proposal
   whose only stopping rule has no code.
