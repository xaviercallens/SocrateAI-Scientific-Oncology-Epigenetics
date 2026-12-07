# Feedback REV-2026-12-04-10 — PR #142, the first GPU pass

*Written 2026-12-04 by a language model (Claude) integrating round REV-2026-12-04-10. Not reviewed by a
human. None of it is a verdict or an owner decision. **No package was merged this round and none was
rejected.** There were no new `ext/D` branches. The round's whole subject is PR #142
(`worktree-t4-local-cellgemma`), which is **held by the owner gate** — it touches `protocol/` and adds two
executables under `sim/`. `main` is unchanged at `f85d89d`. Two independent read-only reviewers examined the
branch: one on the runner code and the protocol discipline, one on the numbers and the biology.*

---

## Headline: the feedback loop has been writing to a file no writer can read

**Nothing the review loop has produced in five rounds is on `main`.** `program/` exists on `main` with 26
files. `program/WRITER-INSTRUCTIONS.md` is not one of them. Neither is `program/REVIEW-ROUNDS.psv`. Neither
is any file under `results/review-feedback/`. All five feedback files, all nine register rows and the
instructions document itself live only on the chain of unmerged owner-gated pull requests — #121, #126,
#131, #136, #141 — each based on the last.

So step 7 of the writer instructions tells a writer to read a feedback file, and the instruction naming it
cannot be read from `main` either. D106 through D109 complied anyway, which means the document reached
those writers through some channel outside the repository. That channel is not auditable, and it did not
reach the author of #142, who was working the protocol track.

**The consequence is measurable in this round, not hypothetical.** Instruction 09-14 reads: *a guard whose
input is stochastic needs its false-failure rate computed*, and 09-15: *guard a two-sided quantity on both
sides*. PR #142's pre-registered gate file sets its rival-gate floor at `|residual| >= 0.15` (section 2)
and its known-answer positive-control bar at `residual_delta_prolif < -0.15` (section 4). **Neither
threshold was calibrated against the noise of the quantity it tests, and both failed for exactly that
reason** — the negative control cleared the first, and its own value of −0.2517 clears the second. That is
09-14 reproduced independently, in a different track, eleven days' worth of rounds after it was first
written down, by an author who could not have read it.

The loop cannot keep charging writers for defects recorded in documents they have no access to. Either the
feedback chain merges, or the instructions and feedback files are published somewhere a writer starting
from `main` will find them.

> **10-1.** `program/WRITER-INSTRUCTIONS.md`, `program/REVIEW-ROUNDS.psv` and `results/review-feedback/`
> must be reachable from `main` before the next round's instructions can fairly be enforced. Until they are,
> every feedback file should state at the top which of its instructions the addressee could actually have
> read. This one: **none of them.**

---

## What #142 got right, and it is a great deal

This is the first real model inference in the repository's history, and the discipline around it mostly
held. Both reviewers confirmed the following independently.

**The claimed order is the order in git.** The S2 gate file was committed alone (`537a388`), the runner
after it (`424adef`), the result last (`86e338b`). The runner's sha256 recorded inside the result file —
`dd8b45cd…fddf73a` — is the sha256 of the runner as committed, and the commit that added the result did not
touch the runner. The pre-registration is real, not reconstructed.

**There is no fabrication path.** The runner was read in full. The only exception handler outside the
self-test is in the memory watchdog's polling loop. There is no fallback row, no synthetic residual, no
default on failure. The self-test cannot write a result file at all — it returns before the program's only
write — and would stamp a different stage if it could. Two independent separations; the PR claims neither.

**The stop was mandatory and it fired.** Inside the controls stage no flag, option or threshold argument
can disable it; the thresholds are module constants with no override. The result file is written *after*
the stop, so the failed null was kept rather than discarded. No target row and no known-answer row was
generated.

**The verdict reproduces from the artifact.** 2,031 up plus 2,013 down equals 4,044 exactly.
`max|residual| / mad_residual` = 11.937448 against a reported `max|z|` of 11.937449 — agreement to 4e-7 in
float32. Since `z` is a positive monotone rescaling of the residual, the gene attaining the largest
residual also attains the largest `z`, so the gate's conjunction is satisfied by that one gene and the
verdict is entailed by the two stored scalars without needing the absent arrays.

**The author refused to retune a threshold after it failed**, citing the D28 defect by name. The gate file
says in section 1 that it fixes the thresholds in time. He honoured that under pressure, and said the
outputs would be void rather than re-scored. That is the single most important thing in this PR.

**Four header fields corroborate the run and the PR never points at them.** `probe_shape [1, 7, 10752]` is
the real per-layer embedding width, where the self-test's mock table would give `[1, 7, 8]`;
`embed_scale = 16.0` cross-checks against the square root of the per-layer input width;
`placement_counts {cpu: 1, "0": 48}` comes from the library's own device map and independently reconstructs
42 layers plus seven named modules, with `10752 / 256 = 42`; and `vram_min_free_mib = 8365` is strictly
below `vram_free_mib_at_start = 14909`, which proves the watchdog thread really sampled. This is the
strongest evidence in the PR for its own headline.

**The biology is read correctly, and more strongly than claimed.** HBZ, HBA1, HBG1 and HBG2 are haemoglobin
chains; BLVRB, GYPB, HEMGN, ALAS2 and SLC25A37 are erythroid genes of haem synthesis, iron import and the
erythroid membrane; H4C3, H1-4 and H2AC12 are replication-dependent histones and CDC45 and RRM2 belong to
replication. Erythroid up against proliferation down is right, and loss of replication-dependent histone
transcription is the expected correlate of cell-cycle exit. **The output names the embryonic and fetal
globins and not HBB** — the chain usage particular to K562 rather than to erythroid cells generally. A
generic erythroid prior would not reliably get the subtype right.

---

## Numbered instructions

### The S5 invalidation is correct and worse than stated

**10-2. The invalidation holds, under both readings of an undefined term.** The negative control's
proliferation axis delta is −0.25166 and KA-T4-01 asked for below −0.15. They are the same quantity by the
same code path: the runner's own known-answer logic reads the field that produced −0.25166 and compares it
to the same constant. The gate file never defines `residual_delta_prolif`, so the denominator is open —
but under the alternative reading, scoring all fourteen set genes with unnamed genes as zero, the value is
−0.1798 and still clears. The ambiguity does not rescue the known answer.

**10-3. KA-T4-01 is structurally non-diagnostic, not merely non-diagnostic on this draw, and no re-run
recovers it.** Two reasons, neither in the facts file. **MYC belongs to the proliferation gene set**, so
the known answer reads out the very gene it knocks down — and the gate file's own section 7 flags MYC as a
pan-essential confounder and excludes it from calibration while keeping it as a direction check, without
noticing that the direction check's gene set contains it. Second, the sign of every residual is set by the
up-or-down flag taken from the model's own output token, so the criterion measures only whether the model
placed proliferation genes in its down-list at sufficient rank. For any model that emits the K562
proliferation-down pattern on any input, that is satisfied by construction. Redesign it; do not re-run it.

### The gate's permissiveness: right verdict, wrong mechanism, and no scalar threshold fixes it

**10-4. The field named `mad_residual` is not the MAD.** `robust_sigma` returns 1.4826 times the median
absolute deviation, and that scaled value is what the JSON stores. The raw MAD is **0.069223**. The facts
file's "with 4,044 named genes and `MAD = 0.1026`, the `0.15` floor sits at about 1.5 MAD" is therefore
wrong twice: the quantity is the robust sigma, and the floor sits at 1.46 robust sigma, or 2.17 raw MAD.
*(The two reviewers disagreed here and the main session settled it from the artifact: `z` divides by the
stored field directly — confirmed to 4e-7 — so the stored field is the divisor. One reviewer had applied
the 1.4826 factor a second time and reported the binding residual as 0.3043. It is 0.2053.)*

**10-5. The 0.15 floor is inert, so the PR's diagnosis of its own gate names the clause that does
nothing.** The gate requires both conditions jointly. `|z| >= 2` is equivalent to
`|residual| >= 2 × 0.10263 = 0.20526`, which strictly exceeds 0.15. The floor is implied by the `z`
condition and never binds. The gate fires because `max|z|` is 11.94 against a threshold of 2.

**10-6. The conclusion is right and stronger than stated, and the real mechanism is that the statistic
rewards verbosity.** The residual is a deterministic decoder output whose inputs include the gene's *rank*
in the emitted list, running 0 to 2,030. It is therefore a smooth function of rank over a long range, not
4,044 independent draws, and the rank-0 gene is extreme by construction. The statistic is a maximum over a
self-normalised sample whose spread grows with the number of genes named: **the more genes the model names,
the larger `max|z|` gets.** The expected maximum of 4,044 standard normal draws is 3.67 against an observed
11.94, so the distribution is heavy-tailed and a threshold calibrated to a Gaussian null of the same size
would also have been cleared. **No fixed scalar threshold on this statistic constitutes a test.** The fix
the facts file sketches — score the fraction of genes clearing the floor against a scrambled-target null,
and cap the genes a row may name — is the right family; the reason given for needing it is not.

**10-7. The `z` is never centred, and this is a larger defect than the one confessed.** The code takes a
median and a median absolute deviation and then divides the residual by the scale *without subtracting the
median*. So `|z|` measures distance from zero in robust-scale units, not outlierness, and a uniform shift of
every named gene gives every gene a large `z`. A gate named for separating a gene-specific response from a
bulk mean shift counts a bulk shift as evidence of specificity. The runner's own operational definitions
state this plainly, so it is disclosed — but it is not among the three admissions and it should be.

**10-8. The distribution an owner would need to set a threshold on evidence is not in the artifact.** The
JSON stores four scalars per row and no residual vector, so no quantile of `|residual|` or `|z|` and no
fraction clearing any floor is computable. What follows from the stored values is only that fewer than half
the named genes clear the floor and at least one does — the interval [1, ~2,022]. Do not substitute Gaussian
quantiles; the artifact refutes that model.

### Two defects larger than the two admitted, neither recorded

**10-9. Generation samples at temperature 0.7 and no seed is set, recorded or recoverable.** The runner
contains no `manual_seed` and records none. The emission, and therefore every number derived from it, is an
unseeded stochastic draw that cannot be reproduced bit-for-bit by anyone including its author. **The E0
grade's own discharge condition — reproduction from the S7 manifest — is unreachable while this stands.**
The facts file objects, correctly, that a programme measuring itself by bit-reproducibility should not print
an unreproducible lineage rank, on the same page as an unseeded sampled generation it never mentions. Fix
the seed, record it, and record the generation parameters beside it.

**10-10. The emission was not retained, so the row can be neither reproduced nor re-scored.** Two hundred
characters and a hash of the whole were stored; the 4,044-gene list was discarded. Nobody can recompute the
robust sigma, the maximum `z`, the maximum residual or the axis deltas. The operational definitions say a
reviewer who disagrees must re-run rather than re-score — true, and the only option, because the material
for re-scoring was thrown away to save a few tens of kilobytes. Combined with 10-9, **the headline numbers
are unfalsifiable from the PR's own files.** Keep the full emission.

**10-11. The hash that was kept secures nothing checkable.** `raw_text_sha256` is taken over the full output
while only the first 200 characters are stored, and the full output is not in the repository.

### Pre-registered rules with no code behind them

**10-12. The controls-before-known-answers ordering is not enforced by the code.** The known answers live
in a separate stage selected by a command-line argument. There is no state file, no check for a prior
controls artifact, no inspection of its `stopped` field, no refusal. The ordering held because the author
invoked the stages in the right order. The facts file credits the sequencing rule with preventing a false
success for the first time in the programme; **the credit belongs to the operator, not the instrument**, and
a reader would reasonably infer the code enforces it. Make it enforce it.

**10-13. Two pre-registered alarms are not implemented.** The off-axis leakage alarm the gate file assigns
to the GAPDH control is nowhere in the runner, which computes the axis deltas and never compares them to
any threshold. And the known-answer pass number of four is defined as a constant and never read: the known
stage scores rows, writes them, and applies no pass, no fail and no stop. Neither was load-bearing for a run
that stopped at its first row, but "committed before any real call" invites the reader to think the gates
are operational.

**10-14. The plan's scrambled-target rows were dropped without a recorded decision.** The execution plan
pre-registers scrambled or non-expressed targets at this very step, twice. Neither the gate file nor the
runner contains one, and the gate file's list of rows that are not sent does not mention them. This is not
bookkeeping — see 10-16.

### What the run does and does not establish

**10-15. "A perturbation carrying no information" is wrong in two ways, and the second bears on the
conclusion.** The perturbation sentence names GNAL, PRKACG, PRKACA and PRKACB — the olfactory receptor's own
transduction partners — so the prompt carries pathway content the model did not respond to. More
importantly, **the prompt places the top 1,000 expressed genes of the K562 control cell in its `Source`
field, and the run's own lineage check puts HBG2 at rank 89 and HBG1 at rank 286 inside that list.** Two of
the four haemoglobins reported as moving up were handed to the model in its own prompt. The output is
therefore as consistent with echoing the prompt's gene list as with an internal prior over K562, and this
artifact cannot separate them. The conclusion that the output is not a response to the perturbation survives
either reading; the mechanism asserted for it does not follow from the data.

**10-16. On whether the model responds to its input at all, the run establishes nothing — and the cheapest
diagnostic was already built.** The artifact holds one row. The controls stage was built to send three, and
stopped after the first, so there is no second output to compare. A per-row output hash was *already being
recorded*. Two negative controls would have made identical-output detection a one-line comparison; at
temperature 0.7 it would have to be read as gene-set overlap rather than equality, but overlap between two
4,044-gene outputs on different inputs would still have been decisive. The stop rule, read strictly as "stop
here", foreclosed it. Consider whether the stop should permit completing the control block it is part of.

**10-17. The attribution to quantisation is over-conceded, and two separations were available.** The PR says
the run cannot distinguish CellGemma's behaviour from NF4's because the 16-bit reference does not fit a T4.
That is true of the fidelity gate. But a scrambled perturbation sent to the same control cell costs one
generation and would turn the inference into a measurement — and the plan already required it at this step
(10-14). And with the per-layer embedding table on the CPU only about four billion parameters sit on the
card, roughly 3.7 GiB at int8, inside the same cap: if NF4 and int8 give the same prior-dominated emission,
quantisation severity is not the driver. Bracketing was available; only the 16-bit end is not.

**10-18. An argument in the PR's own favour that it declines to make.** The emission is coherent and
correctly signed, and gets the K562-specific globin subtype right. Aggressive quantisation degrades
coherence; it does not manufacture a canonical lineage programme. What failed is sensitivity to the prompt,
not fidelity of the representation, and the artifact supports saying so.

### The two admitted defects are both misdiagnosed

**10-19. `np.argsort` is unstable but deterministic, so it cannot explain a number that changed.** The same
array sorted twice gives the same permutation; both measurements should have printed the same rank. The gate
file supplies the likely cause itself: it pre-registers the check over the top 1,000 ranked **baseline**
genes while the runner ranks the **control** vector, a different vector whose ties the baseline would break.
The honest statement is that the rank is arbitrary within a tie block *and* that the gate file and its
implementation may rank two different vectors — a pre-registration mismatch, not a printing cosmetic.
`kind="stable"` will not fix it. The verdict is unaffected: both ranks sit far inside the top 1,000. *(The
23-way tie itself could not be verified — `controls_sample.json` is not at the path the gate file names —
but 297 − 275 + 1 = 23 is internally consistent and contains both 281 and 286.)*

**10-20. The parameter-count retraction is correct and its replacement reconciliation is wrong, in the
author's own favour.** The retraction is right: the excess in the index file is 722,534,400, which is exactly
282,240 rows of 2,560 — one embedding table and no more — and dividing the byte total by the inflated count
is what produced the false 1.83 bytes per parameter. But the 84 bytes left over are **not a header
difference**. They are 42 parameters at two bytes each — the same 42 the same paragraph calls a counting
detail two lines earlier. **The plan's 7,730,531,370 multiplied by two is the reported `total_size` to the
byte, giving exactly 2.000 bytes per parameter.** It is the author's own instantiated count that is 42 short.
He gives two incompatible explanations for one number and picks the one that casts his figure as the
measurement and the plan's as the approximation; the reverse is true. The practical conclusions — 2.000
bytes per parameter, 14.40 GiB, does not fit a T4 — are unaffected.

### The PLE stand-in

**10-21. The equivalence assertion does run in the real path, and what it asserts is close to a tautology.**
It runs before the module is installed and before any generation, and it raises rather than warns — both
real, and the self-test exercises the failure branch. But it compares the stand-in's forward pass against a
lookup on **the same tensor**, with the same padding index and the same scale that the forward pass itself
uses; the two sides differ only by a transfer to the CPU and back and the order of a multiply. It can catch
a corrupted transfer, a dtype change across it, and an overridden forward. It cannot catch the wrong tensor
read from the shard, a wrong padding index, a wrong scale, or an original module that did something other
than a scaled lookup. Nothing compares the stand-in to the module the library built, and the only genuinely
independent check is of the scale. "Its equivalence to the reference lookup was asserted exact" invites the
reader to think a 5.65 GiB table was validated against the model's own lookup. **It was validated against
itself.**

**10-22. The reported `max_abs_diff = 0.0` was never computed.** It is a literal constant returned on the
success path; the real difference is computed only inside the message of the exception raised on failure. In
a repository whose first rule is that a prediction is never called an observation, a hard-coded zero must not
appear in a results file as a measured quantity.

**10-23. The table in use is unrecoverable.** The weight is deliberately neither parameter nor buffer, with
a documented reason — but a consequence the comment does not note is that it is absent from the model's
state dictionary and no hash of it is recorded anywhere, so no later session can establish which 5.65 GiB
tensor was used. Hash it.

### Reporting and provenance

**10-24. A block presented as literal output is not literal.** The fenced block offered as the first tokens
of the response omits four tokens the stored head contains — `+SLC25A37 -TEX30 +FEZ1 -HNRNPC` — and presents
`+GSTP1` as immediately following `-RAB27A`. The prose two lines below then cites SLC25A37 as evidence, a
gene its own quoted block has deleted. The biological reading is unaffected. Quote verbatim or mark the
elision.

**10-25. The quantisation label is on the file and not on the rows.** The gate file requires every output
file *and every row* to carry it. The row record has no such field and the one row carries none, while the
facts file states every row stays labelled unverified. Nothing can emit a different label or promote a row,
so there is no promotion to find — but the claim as written is not true of any row.

**10-26. The owner's address is in a path component.** `docs/T4-GPU-SERVICE-RESTORE.md` line 25 carries it,
and it is the **only** such leak in the seven files this change adds. The restart command is unusable
without that path, so it wants a placeholder plus a note, not a deletion. **This is the one item in this
file that should be fixed before the branch goes anywhere.**

**10-27. A restart is asserted that no committed file records.** The PR body says the inference service "has
been restarted and verified healthy" at its original 4,818 MiB. The restore document records what was
stopped and the command to restart it — an instruction, not a record — and the facts file says only that it
was stopped. No health-check output, no post-run device query, nowhere.

**10-28. Input provenance is unrecorded.** The runner hashes itself and none of its four inputs, and does
not record which control cell index was used. The readiness check hashes its two panel files; the runner
hashes none of its own.

**10-29. Two small numeric inconsistencies, and one changed circumstance.** The gate file says the inference
service held 4,821 MiB and the restore document says 4,818. The gate file's usable budget of "about 5,790
MiB" does not follow from the three numbers it cites, which give 6,239. And the gate file argues the fidelity
gate is unrunnable largely from a shared-card budget that **stopped applying once the run freed the card**:
with 14,909 MiB free at start against 14,745.6 MiB of 16-bit weights, the margin is 163 MiB rather than the
order-of-magnitude shortfall the gate file's arithmetic implies. The conclusion survives; the stated reason
no longer holds.

**10-30. The watchdog can die silently.** Any failure to read the device is swallowed with nothing recorded.
If polling failed throughout, the minimum free figure would stay at its entry value and the floor would be
unenforced with no trace. Here the inequality 8,365 < 14,909 proves the thread was alive — which is the only
way a reader can tell a live watchdog from a dead one.

---

## Standing items

1. **A name that already belongs to something on `main` is taken.** #142 reads OrgaGemma correctly as the
   D26-to-D28 lattice model and cites those packages. D106, already merged, reuses the same name for an
   unrelated logistic regression. `main` now carries two different things called OrgaGemma, and the merged
   one is the incorrect usage (see 09-3). Worth an owner decision on which keeps the name.
2. **Thresholds fixed in time must not move after they fail.** #142 honoured this explicitly. It is the
   round's best moment and the precedent to hold everyone to.
3. **A prediction is never called an observation.** See 10-22.
4. **Report the number that weakens the claim next to the one that supports it** — in the same sentence.
5. **Embedded sources are never edited.** Problems inside them are disclosed in prose.
6. **`Feedback read` is checked** — but see 10-1: it cannot fairly be enforced against a document that is
   not on `main`. #142's facts file carries no such line and, as a protocol-track delivery rather than an
   `ext/D` package, is not required by section 7 to.
7. **The gate and the self-check are scoped to `ext/D` packages.** Run on #142 the self-check reports 19
   blocking items, of which most are category errors — it is checking for `ext_d<NN>` filenames, the five
   required sections, and a git rule commit, where #142's "rule commit" is a Hugging Face model commit. Two
   of the 19 are real regardless of track: the identity string (10-26) and the declared negative control
   whose test counts are not printed. A protocol-track delivery needs its own checker or an explicit
   exemption.
8. **Nothing about the safety, dose or use of any medicine**, and no statement about a person. #142
   complies: it is a model prediction over gene symbols, labelled as such.

---

## Outcome of the round

Merged: **none** — there were no `ext/D` packages. Rejected: **none**. Held: **PR #142**, by the owner gate,
correctly — `protocol/GATES-T4-CELLGEMMA-PHASE2.md` plus `sim/t4_cellgemma_runner.py` and
`sim/t4_readiness_check.py`. `main` stays at `f85d89d`; both validators were last confirmed ACCEPTED there
at the close of round 09.

**The stop was correct, the pre-registration was real, and the run is the most honest artifact the programme
has produced.** It also cannot be reproduced or re-scored from its own files, its gate cannot be repaired by
moving a threshold, its known answer is non-diagnostic by construction, and its three self-criticisms are
each misdiagnosed while two larger defects go unmentioned. Both things are true at once, and the first is
why the second is worth writing down at this length.
