# The treatment loop

**Drafted 2026-11-26 by a language model, not reviewed by a human, hypothesis generation only.**

An adaptation of `program/LOOP.md` for the goals of `program/TREATMENT-GOAL.md` (G-T1 to G-T6). One iteration takes
**one** item to a ledger row, or to a recorded refusal ("not registrable", "withdrawn", "BLOCKED"). It follows the
registered-test procedure and rule P0 (`protocol/POWER-PREFLIGHT.md`), and the lessons LL-1 to LL-7 of `LL.md`.
No clinical claim, no treatment recommendation to any person, at any step.

```
   ┌────────────────────────────────────────────────────────────────────────┐
   │ 0 SELECT     lowest open G-T goal, one item                            │
   │ 1 SCREEN     prior art, and retrieve every source; else "not found"    │
   │ 2 P0         preflight on sizes only, simulated null, threshold fixed  │
   │ 3 REGISTER   protocol/PREREG-<id>.md with a refuting row, committed alone│
   │ 4 RUN        checkpointed, detached, one verdict log at the end        │
   │ 5 AUDIT      independent refutation attempt (the elenchus)             │
   │ 6 LEDGER     one row in CLAIMS.psv, known-answer test beside it        │
   │ 7 PUBLISH    results, failures, amendments, labelled exploratory       │
   │ 8 HALT?      owner gates and stop conditions                           │
   └────────────────────────────────────────────────────────────────────────┘
```

## Rules specific to this loop

These come before the steps. They override convenience.

**R1. Model-predicted treatment effect, reported only beside its known-answer test, never as advice.** A treatment
effect predicted by a model (a multiplier on g, a time pattern after stopping, a ratio of death to incidence effect)
may be written in a pre-registration, a ledger row, a log or a document **only** in the same table row, sentence or
figure as: (a) the published trial or meta-analysis it is compared with (PMID and DOI actually retrieved); (b) the
result of that known-answer test (recovered, refuted, uninformative); and (c) the stated limit "model structure
test; no dose, no use, no statement for any person". A prediction without its known-answer result is not a
prediction and is not reported. No sentence may tell, suggest or imply what a person should take, stop, start or
choose, or which drug is better than another. The phrase "best treatment" does not appear in any pre-registration
or ledger row.

**R2. Known answer first.** The first registered item of a track is a known-answer step (G-T2, then G-T3). Later items
(G-T4, G-T5) are conditional on those rows being in the ledger. A drug-level reading of a g lever counts as more
than an assumption only after G-T4 shows that the multiplier transfers.

**R3. Every number has a retrieved source.** A PMID or DOI is quoted only after it was fetched in the registering
session (title, abstract or full text, DOI). Failing that, write "not found" and mark the item BLOCKED. An abstract
read by another agent is a lead, not a source. Never invent a reference, an effect size or an interval.

**R4. Declare what is fitted in this repository and what is not independent.** Each pre-registration has the
independence table of G-T1.3: values fitted here (g 0.088 to 0.091, M 5.23, s 2.3 years, latency 5 years), published
values that share a population or trials with them, and quantities that are built in by construction (for example
a lag created by the fixed latency). A built-in prediction is listed as "free" and is not counted as a risky one.
Prior looks at the outcome (for example E17 S7) are declared as seen.

**R5. Mapping from g to a drug is an assumption until G-T4.** A pre-diagnosis g (about 0.09 per year, fitted on
NHANES death follow-up) is not an on-treatment tumour growth rate. Say so in each pre-registration. Never state a
mapping as a measurement.

**R6. Limits are reported in the same table as the successes.** For example ASPREE is listed as "model cannot
reproduce" next to the aspirin benefit lines. A limit is not hidden and is not called a refutation unless the
refuting row says so.

**R7. Two consecutive UNINFORMATIVE results stop the track** for owner decision (see `TREATMENT-GOAL.md` §6).

## Steps

**0. Select.** Read `program/TREATMENT-GOAL.md`, `program/CLAIMS.psv`, the last entries of `protocol/AMENDMENTS.md`,
`docs/PROPOSITIONS-MODELES.md`, and the memory notes. Take the first unmet item of the lowest open G-T goal. If a
session was lost, use the skill `resume-lost-session` first. Never work two items at once.

**1. Screen.** Search before building; record queries and dates. Retrieve each source with its PMID and DOI (R3).
Check the repository for an existing result (ledger, `results/`, `docs/`). If the question is already answered,
write a withdrawal note: a withdrawal is a completed iteration. For a cause-specific known answer, check what cause
variables the data really hold (NHANES public-use linked mortality is believed to give only a leading-cause group
"malignant neoplasms"; verify) and find a site-mix source or write "not found".

**2. P0 preflight** (skill `p0-preflight`; `protocol/POWER-PREFLIGHT.md`).
- The script is written in `sim/` from its first line and kept whatever the outcome, including when the test is not
  registered (LL-1). Script, self-test output and log are committed.
- The registered analysis is simulated on the real design (sizes, exposures, covariates, follow-up, arms). **The
  outcome is never read**, not even as a count by group. Events are model-simulated.
- The effect comes from a retrieved published source, or is the smallest effect worth knowing, stated beforehand.
- The null is simulated; the threshold is the larger of the empirical 95th percentile and the mean null ratio
  times 3.84; restricted fits restart from the free optimum and back (LL-3). A world in which the rival mechanism
  is true (for example a permanent initiation excess) is simulated, to show the test can fail.
- Time one likelihood call and one full world under the planned load before announcing a duration (LL-2, LL-6).
- For a calibrate-then-predict test with no data read (G-T3), the preflight is a **precision check**: the model's
  prediction band must be narrower than the published confidence interval, and a variant with the latency varied
  shows whether the lag follows it.
- Primary line confirmatory only if power reaches 0.80. Otherwise change the design before registration (pool bins,
  another threshold fixed from the literature), or register as UNINFORMATIVE by design and say so, or do not register
  and log the decision.

**3. Register.** Write `protocol/PREREG-<id>.md`, committed on its own before any result exists, with:
- the claim as a **model-structure test**, and the sentence "no dose, no use, no statement for any person";
- the metric; the known-answer source (PMID, DOI, quoted numbers, interval);
- the list of predicted quantities, split into free and risky (R4);
- the verdict table **including a row that refutes the claim**, fixed from the published interval and not from an
  arbitrary band; the alternative model, with the same number of free parameters;
- the calibrated threshold, the optimiser (method, tolerances, maximum evaluations), starting points and restart
  rule (LL-4);
- positive and negative controls; the number of null worlds; the compute budget; the kill criterion;
- the contamination statement (what was already seen, R4) and the locked split if any;
- an amendment clause: resuming from a checkpoint with the same seeds is part of the one run (LL-7).
Under ambiguity, choose the reading that works against the hypothesis.

**4. Run.** Any run over about 30 minutes follows LL-7:
- each finished unit (world, fit, draw) is stored with `sim/checkpoint.py` (deterministic seeds, one writer, fsync,
  torn last line ignored, meta must match). Checkpoints hold raw per-unit results only, never a verdict;
- the verdict log is written only at the end, from the full set;
- launch detached: `sim/run_resilient.sh NAME MAX_RESTARTS -- python3 sim/<script>.py ...`; status in
  `results/NAME.status`, heartbeat in `results/NAME.status.hb`, output in `results/NAME_stdout.txt`;
- before the launch, write a memory note: what was decided, what is running, where the output goes, what to do when
  it ends (LL-5);
- a stage that cannot run reports **BLOCKED** with the reason; it never fabricates, stubs or simulates a real
  result. Fixed seeds; output to `results/`.
Positive control (known answer recovered at the registered rate) and negative control (planted wrong mechanism or
pure noise, must be rejected) pass **before** any real number is read. If either fails, the verdict is
UNINFORMATIVE whatever the main result shows.

**5. Audit (the elenchus).** A different agent, method or person tries to refute the result without seeing the
producer's reasoning. For this track it must at least: re-derive the predicted quantities by another route (closed
form or another simulator); re-fetch every cited source and compare each quoted number with the source; check that
the preflight did not read the outcome; check the independence table; check that no sentence reads as advice (R1);
and run the latency or rival-mechanism variant. Record what was tried and what survived. The agent that produced the
result does not write its audit.

**6. Ledger.** Add or update one row in `program/CLAIMS.psv`; run `python3 sim/check_ledger.py`. The tier is the
lowest tier of anything the claim depends on. The row holds the prediction **and** its known-answer verdict together
(R1), the limit statement, and the command that regenerates the evidence. Update `program/TREATMENT-GOAL.md` status
only through a ledger row.

**7. Publish.** Commit the result, log and any entry in `protocol/AMENDMENTS.md` with the direction of each
deviation. Update `LL.md`, the skills and the memory notes (working convention of the repository). Anything written
after seeing results is labelled exploratory. Refuted, uninformative and "model cannot reproduce" verdicts go at the
same rank as the rest. No push unless the owner asks.

**8. Halt?** Stop and hand to the owner when:
- two consecutive UNINFORMATIVE results (R7), or P0 power under 0.80 with no design that raises it;
- a needed source is "not found" and the item is BLOCKED;
- a kill criterion of the goal fires, the same item has failed its controls twice, or the budget in the
  pre-registration is spent;
- an outcome was read before registration (void as confirmatory);
- a human gate: any outward-facing statement, publication, medical review, co-author agreement, or anything that
  touches a person;
- G-T4 fails (no drug reading counts beyond an assumption).
Otherwise return to step 0.

## Invariants

1. The pre-registration commit precedes the result commit: `git log --format='%h %ci %s' -- protocol/ results/`.
2. No result file is edited by hand.
3. Every ledger row has a command that regenerates its evidence.
4. The agent that produced a result does not write its audit.
5. Nothing is called human-reviewed without a named reviewer and date.
6. No treatment effect predicted by a model appears without its known-answer test beside it (R1).
7. No number appears without a retrieved source, a repository path, or the words "not found" (R3).
8. The loop does not push, publish, or contact anyone; those are step-8 gates.

## Running it

By hand: follow the steps. With Claude Code, self-paced:

```
/loop Run one iteration of program/LOOP-TREATMENT.md in this repository: steps 0 to 8, one item of
program/TREATMENT-GOAL.md, rules R1 to R7, stop at any human gate, no push, and end by printing the ledger diff and
the output of python3 sim/check_ledger.py.
```

## Where each tool sits

| Step | Tool | Where |
|---|---|---|
| 1 sources | PubMed retrieval (PMID, DOI, abstract), noted per session | this track, `TREATMENT-GOAL.md` §8 |
| 2 preflight | skill `p0-preflight`, `protocol/POWER-PREFLIGHT.md`, scripts in `sim/` (examples `sim/e47_preflight_v2.py`, `sim/e47_threshold_preflight.py`) | this repo |
| 2 engine | `sim/cell_level_model.py`, `cellmodel/` (C2 engine and fit) | this repo |
| 3 registration | skill `registered-test`, `protocol/PREREG-<id>.md` | this repo |
| 4 long runs | `sim/checkpoint.py` (self-test `python3 sim/checkpoint.py --selftest`), `sim/run_resilient.sh` | this repo, LL-7 |
| 5 audit | second agent or method; examination note in the audit file | this repo |
| 6 ledger | `program/CLAIMS.psv`, `python3 sim/check_ledger.py` | this repo |
| 8 recovery | skill `resume-lost-session`, memory notes | this repo |

## Order of work implied by the goals

G-T1 (sources, site mix, independence table, repository prior) → G-T2 (cessation decay, the known-answer yardstick)
→ G-T3 (aspirin, one multiplier on g) → G-T4 (mapping-validity gate) → G-T5 (negative control) → G-T6 (gap map,
continuous). Dropped candidates (T3 endocrine time pattern, T4 finasteride, T5 pembrolizumab ordering, T6 alcohol)
are not run in this loop; they re-enter only through the conditions of G-T6.
