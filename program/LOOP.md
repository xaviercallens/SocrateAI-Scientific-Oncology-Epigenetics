# The Elenchus loop

**Drafted 2026-11-17** by a language model; not reviewed by a human.

One iteration takes **one** item from the backlog to a ledger row, or to a
recorded refusal. It merges three existing practices: this repository's
pre-registration rules (`INSTRUCTIONS.md` §7), the Numerica quality gates
(pre-registration, controls, independent verification, claim ledger, owner
sign-off), and AutoevolveAI's fail-closed gates (`lean_runner`, GWAYA, BLOCKED
instead of simulated success).

```
        ┌──────────────────────────────────────────────────────────────┐
        │ 0 SELECT   lowest open milestone in GOAL.md, one item        │
        │ 1 SCREEN   prior art; if it exists → WITHDRAW, cite, stop    │
        │ 2 REGISTER protocol/PREREG-<id>.md, committed alone          │
        │ 3 PRODUCE  code / numerics / proof attempt                   │
        │ 4 CONTROL  positive must pass, negative must be rejected     │
        │ 5 EXAMINE  independent refutation attempt (the elenchus)     │
        │ 6 LEDGER   one row in CLAIMS.psv with its tier               │
        │ 7 PUBLISH  results + failures + amendments, FR and EN        │
        │ 8 HALT?    human gates and stop conditions                   │
        └──────────────────────────────────────────────────────────────┘
```

## Steps

**0. Select.** Read `program/GOAL.md` and `program/CLAIMS.psv`. Take the
first unmet item of the lowest open milestone. Never work two items at once.

**1. Screen.** Search before building; record queries and date. If the result
exists, write a withdrawal note. A withdrawal is a completed iteration.

**2. Register.** Write `protocol/PREREG-<id>.md` with: the claim; its target
tier; the metric; the verdict table **including a row that refutes the
claim**; the positive and negative controls; the number of null loops if
anything is searched; the compute budget; the kill criterion. Commit this
file on its own, before any result exists. Under ambiguity, choose the
reading that works against the hypothesis.

**3. Produce.**
- *Numerics:* run the fast solver and the certifying method side by side.
  Pin the solver binary revision. Fixed seeds. Output goes to `results/`.
- *Proof:* Lean 4, pinned module imports, never a blanket `import Mathlib`.
- *Search:* hypotheses change only the TRAIN part, never PREPARE.
- A stage that cannot run reports **BLOCKED** with the reason. It never
  fabricates, stubs or simulates a result.

**4. Control.** Before any number is read: the positive control (known
answer, injected signal, exact solution) must pass at the pre-registered
rate; the negative control (broken solver, dropped defect term, pure-noise
data, a theorem with `sorry`) must be **rejected**. If either fails, the
verdict is *uninformative* whatever the main result shows.

**5. Examine — the elenchus.** A different agent, method or person tries to
refute the result, without seeing the producer's reasoning:
- re-derive the number by another route (other solver, exact rationals);
- for Lean, the strict gate: compile, `#print axioms`, whitelist
  `{propext, Classical.choice, Quot.sound}`, non-vacuity witness for every
  hypothesis set;
- for a search result, compare against the null-loop distribution and the
  locked control sample;
- for an extraction, a blinded second pass, then a human.
Record what the examiner tried and what survived.

**6. Ledger.** Add or update one row in `program/CLAIMS.psv`. Run
`python3 sim/check_ledger.py`. The tier is the lowest tier of anything the
claim depends on: a computation on unverified inputs is not [C] for the
conclusion about the world, only for the arithmetic.

**7. Publish.** Commit results, log, and any entry in
`protocol/AMENDMENTS.md` (with the direction of each deviation). Anything
written after seeing results is labelled exploratory. Refuted and
insufficient verdicts go in the README at the same rank as the rest.

**8. Halt?** Stop and hand to the owner when:
- a human gate is reached (verification sheet, medical review, co-author
  agreement, publication, anything outward-facing);
- a kill criterion fires;
- the same item has failed its controls twice;
- the budget in the pre-registration is spent.
Otherwise return to step 0.

## Invariants

1. The pre-registration commit precedes the result commit. Check:
   `git log --format='%h %ci %s' -- protocol/ results/`.
2. No result file is edited by hand.
3. Every row in the ledger has a command that regenerates its evidence.
4. The agent that produced a result does not write its examination.
5. Nothing is called human-reviewed without a named reviewer and date.

## Running it

By hand: follow the steps. With Claude Code, self-paced:

```
/loop Run one iteration of program/LOOP.md in this repository: steps 0 to 8,
one backlog item, stop at any human gate, and end by printing the ledger diff
and the output of python3 sim/check_ledger.py.
```

The loop must not push, publish, or contact anyone; those are step-8 gates.

## Where each tool sits

| Step | Tool | Repository |
|---|---|---|
| 3 numerics | `cvode` Rust port; Sage/Arb enclosure until the Rust engine exists | rusty-SUNDIALS, Numerica |
| 3 search | `sim/autoresearch_loop.py` (PREPARE/TRAIN split, null loops) | this repo |
| 3 search | evolution lab runners | AutoevolveAI |
| 4 controls | `--selftest` pattern; `elenchus_vetting.py` as the worked example | this repo; AutoevolveAI |
| 5 Lean | `anse/formal/lean_runner.py` | AutoevolveAI |
| 5 code | GWAYA fail-closed gate (ACCEPT / REJECT / BLOCKED) | AutoevolveAI |
| 6 ledger | `sim/check_ledger.py` | this repo |

Limits known today: the GWAYA sandbox is unavailable on this host, so
execution verdicts there are BLOCKED; the local AutoevolveAI checkout is
behind `origin`; `python3 -m venv` is unavailable here and three packages
(`scikit-survival`, `lifelines`, `SurvSet`) are missing.
