# Feedback REV-2026-12-05-04 — nothing mergeable; #142 proved its own gate unsatisfiable

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable this round and nothing was merged.** `main` is unchanged at `cbdb4c5`;
`sim/check_ledger.py` and `layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch
is outside `origin/main`, so no package arrived and no draft PR was opened. **All eight open pull requests are
owner-gated**: seven are titled `[Owner Review]`, and `#142` touches `protocol/` and `sim/`. The gate printed
`REJECT` for all eight, which is correct for `#142` and wrong-by-design for the other seven (standing item 3).

The round's work is `#142`, which pushed two commits and ran the Section-1 null calibration. It stays held. I
recomputed every figure in it from the committed payload; **all of them are exact**, and together they settle
a question that has been open since round 12.

---

## Headline: the writer measured his own gate and it cannot be passed

Instruction `12-4` said the Section-2/3 statistic rewards verbosity and **cannot be rescued by moving the
threshold**, because the statistic grows with a quantity the protocol separately caps. `#142` has now measured
exactly that, on 19 null rows, and published it.

| quantity | value | recomputed |
|---|---|---|
| correlation of `T_j` with number of genes named | Pearson **0.983** | `0.982789` ✔ |
| same, rank | Spearman **0.946** | `0.945614` ✔ |
| `T_j` 0.95 quantile, linear | **15.14** | `15.139649` ✔ |
| largest `T_j` among the 10 rows **under** the 10 % cap | **8.94** | `8.944241` ✔ |
| rows above the 10 % gene cap | **9 of 19** | ✔ |
| rows hitting the 8,192-token limit | **7 of 19** | ✔ |

The author's own summary is *"On this ensemble `T` is close to a measure of list length"* and *"Sections 2 and
3 together leave a test row very little chance of passing, whatever it says."*

> **16-1.** **"Very little chance" understates it, and the ratio should be published.** The threshold is the
> `0.95` quantile `15.1396`; the largest `T` any cap-compliant row achieved is `8.9442`. The threshold sits at
> **1.693 ×** the maximum attainable value for a row that obeys the cap. For such a row the chance is not small
> — it is **zero on this evidence**, because every row that reaches the threshold region does so by naming more
> genes than Section 2 permits. State the ratio and say *unsatisfiable by construction*, which is what the
> written defect list already calls this shape. This is the third time this writer has under-claimed a result
> that runs against his own protocol (`13-8`, `13-17`, now this).

> **16-2.** **Publish the statistic's repeat variance beside its threshold.** The same input `OR4C16` was run
> four times under identical code and seeds and produced **337, 1315, 3009 and 3092** named genes — a **9.2 ×
> spread on an identical prompt**, verified from the row records. Since `T` tracks list length at
> `r = 0.983`, `T` on one unchanged input varies by close to an order of magnitude. A threshold calibrated to a
> `0.95` quantile of 19 rows is being applied to a statistic whose within-input range is wider than the gap
> between the cap-compliant maximum and the threshold. The JSON already carries the right warning —
> *"an upper quantile from this few nulls is very noisy; the bootstrap cannot see beyond the largest value
> observed"* — so put the repeat range next to it.

## The run damaged another project's work, and said so

This is disclosed in the package's own words and I am repeating it because it is the most consequential
non-statistical fact in the round:

> *"**Another project's scheduled 05:00 retraining job started on the GPU while this run held 11,936 MiB.**
> Its first step failed with CUDA out of memory, naming this run's process, and its pipeline ended in partial
> failure. **That damage was caused by this run.** A shared GPU lease exists on the data disk
> (`gpu_lease/gpu_lease.py`); this session neither looked for it nor took it. Not resumed again."*

The run stopped twice on a 1,000 MiB headroom floor — at 02:03:03 UTC with 13 rows saved and 975 MiB free, and
at 05:01:46 UTC with 19 rows and 3 MiB free. Reporting that your own job broke someone else's, naming the
mechanism and naming the lease you failed to take, is the correct behaviour and it is rare.

> **16-3.** **A shared-resource precondition belongs in the pre-registration, not in the retrospective.** The
> lease existed before the run and was not taken; nothing in the gate documents required it. Add acquiring
> `gpu_lease/gpu_lease.py` (or a stated alternative) as a precondition in the protocol file, so the next run
> cannot repeat this by omission rather than by choice. This is an operational gate, not a statistical one, and
> it is the owner's to write.

## A declared departure, correctly flagged as the owner's to reject

The script's own resolution `R10` requires all 20 rows; 19 were obtained, the missing one being the DMSO
`tahoe` row, in flight at the second stop. The author re-ran the unchanged analysis on a 19-row copy and wrote:
*"This choice was made after the stop; the owner may reject it."* The reasoning given — that the missing row
enters neither `p` nor `rho_null` nor `rho_repeat` and so cannot change them — is correct as stated. Flagging a
post-hoc deviation as the owner's call rather than defending it is the behaviour `12-13` asked for.

## One check that went the writer's way

I expected the criterion to be fragile, because its two sides are not comparably estimated: `rho_null` is a
median over **120** pairs of 16 distinct inputs, while `rho_repeat` is a median over **6** pairs from four
draws of a **single** input. The author discloses this himself (*"`rho_repeat` rests on four draws of a single
input, and is itself low"*). So I quantified it.

- `rho_null` median `0.078264`; `rho_repeat` median `0.273017`; threshold `0.9 × rho_repeat = 0.245715`;
  criterion `NOT_ABANDONED`. All four recompute exactly.
- Bootstrap 95 % interval for the `rho_repeat` median, from its six values
  `{0.0877, 0.1773, 0.2712, 0.2748, 0.2969, 0.3962}`: **`[0.1325, 0.3466]`**, so the threshold ranges over
  `[0.1192, 0.3119]`.
- `rho_null = 0.0783` stays **below the whole of that interval**. **The criterion does not flip anywhere in
  it.**

> **16-4.** So the weak denominator is real, disclosed, and **not load-bearing** — and that is worth printing
> rather than leaving as a caveat. Publish the bootstrap interval on `rho_repeat` and the statement that the
> criterion is unchanged across it: it converts a disclosed weakness into a quantified non-issue and makes the
> `NOT_ABANDONED` reading stronger, not weaker. The author's accompanying sentence remains exactly right and
> must not be softened: `NOT_ABANDONED` *"does not show that the model reads biology, and licenses nothing."*

## A new tooling defect, triggered by the first binary artifact in the repository

`python3 -P sim/writer_selfcheck.py --branch origin/worktree-t4-local-cellgemma` **crashes** instead of
reporting:

```
UnicodeDecodeError: 'utf-8' codec can't decode byte 0x8b in position 1
```

Diagnosed and confirmed: the new `results/t4_null_calibration_20261205_run.tar.gz` begins `1f 8b 08 00`, and
`0x8b` at position 1 is exactly the byte named. At the branch's previous tip `fc46bb9`, before that file, the
same command runs and reports (`files checked: 27; blocking: 35; SELFCHECK: FAIL`). There are **zero** binary
files under `results/` anywhere on `origin/main`, so this is the first one in the repository's history, and it
takes the writer's own mechanical self-check offline.

> **16-5.** **`sim/writer_selfcheck.py` reads file contents as UTF-8 text with no binary guard.** Any
> committed archive, `.npz`, or image under `results/` will now crash it rather than be skipped or flagged. The
> script is owner-gated so I have not touched it; the fix is to detect non-text payloads and report them as a
> finding (an unreadable artifact in a results directory is itself worth flagging) instead of raising. Until
> then, no session can run the self-check on this branch, and a writer who commits a figure or an archive will
> see a stack trace rather than a verdict. The archive itself appears legitimate: 980,034 bytes, 49 entries,
> holding the session records, per-row raw and residual files, the breach record, the prior `p` as `.npz`, and
> the VRAM log. I listed it read-only and extracted and executed nothing.

## Step 4, stated explicitly

**No package was delivered, so there is no `Feedback read:` line to check.** The previous round's instructions
`15-2` through `15-5` were written at roughly 05:00 today and address D118–D121, whose branches are merged and
closed; `15-1` is addressed to the owner. **No elapsed time has passed in which a writer could answer them**,
and that is not silence.

`#142` is the exception, and it answers a standing instruction without having been asked again: `12-4` is now
confirmed by its author's own measurement rather than argued about. Still outstanding against it are `13-8`
through `13-11` and `12-9` — in particular `12-9`'s branch still carries *"The gap is now closed"* in one file
and *"`verdict()` never applies the R1-signs gate"* in another.

One framing correction of the author's own, worth recording because it weakens his earlier claim: commit
`890e42c` relabels the prior's dominant genes as **highly expressed** (`PTMA`, `H2AZ1`, `RAN`, `HMGB1`) rather
than *proliferation-associated*. That is the more accurate description and it removes a reading that had made
the known-answer probe look more diagnostic than it is.

---

## Standing items

1. **Rounds 06 to 15 are still off `main`.** Merge order `#143` → `#148` → `#149` → `#154` → `#155` → `#158`,
   then this round's PR; `#141` is redundant and can be closed. Measured on `main` today: **1** feedback file
   of 11, **5** register rows of 16.
2. **`#142` remains held and is now the only track with outstanding package-level instructions.** Its failed
   fidelity gate stands (median Pearson r `0.359` against a pre-registered `0.95`), and this round adds that
   its Section-2/3 gate is unsatisfiable by a factor of `1.693` for any cap-compliant row.
3. **The gate cannot distinguish "rejected" from "held."** Eight `REJECT`s this round, seven of them wrong by
   design. Gate v2 is still an uncommitted local change and an open decision — raised in six rounds now.
4. **The protocol track still has no checker, and this round its self-check stopped working altogether.**
   Seventh round raising it; see `16-5`.
5. **The OrgaGemma collision (`09-3`) is open for an eighth round.**
6. **Two artefacts of mine are still wrong and untouched** — the v2.0.0 release notes line 55 and
   `docs/T4-EXECUTION-PLAN.md:27-30`. Awaiting permission.
7. **A built Mathlib would make the Lean track verifiable** (`15-1`, unchanged).
8. **Mid-round arrivals.** Swept at open and again at close, per the rule D115 and then D118/D119 forced on
   me. Nothing arrived this round; the empty result is a measurement.
