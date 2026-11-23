# Reproducing this work

Written by a language model; not reviewed by a person. Nothing here is medical advice.

Five levels, from five minutes to a day. Each says what it establishes and what it does not.

| Level | What you run | Time | What it establishes |
|---|---|---|---|
| 0 | the ledger gate | seconds | every claim in `program/CLAIMS.psv` names its evidence file, and that file exists |
| 1 | the package and its tests | 1 min | the model code does what its tests say, on simulated people |
| 2 | every script's `--selftest` | minutes each | each analysis recovers a planted effect and does not flag a world without one |
| 3 | the Lean gate | 2 min per file, with Mathlib built | the formal statements are kernel-checked on your machine |
| 4 | fetch the public data, run an analysis again, compare logs | 2 min to 70 min per test | the committed log is what the committed script prints on the same files |

What no level establishes: that the numbers mean what the text says. No independent person has read the
scripts, the proofs or the books. The first author declares that he has read the documents and taken part in their elaboration, and reports that Dr Maurin did too (declarations by the authors, not review; no line-by-line check of scripts, proofs or logs is recorded: see `docs/CONTRIBUTION-HUMAINE.md`).

## Environment

Developed with Python 3.12.3, numpy 1.26.4, scipy 1.17.1, pandas 2.3.3, on Linux. The exact
versions are in [`repro/requirements-lock.txt`](repro/requirements-lock.txt). Other versions
of numpy may change the last digits of a fitted number; a difference in a log is then
reported by level 4, not hidden.

```
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r repro/requirements-lock.txt
python3 -m pip install -e .
```

## Level 0 — the ledger

```
python3 sim/check_ledger.py --selftest
python3 sim/check_ledger.py            # ledger rows: A 9, C 53, L 5, X 7 ; VERDICT: ACCEPTED
```

Tiers: **A** kernel-checked in Lean; **C** computed by a script, once; **L** cited; **X**
unverified (this includes the physician's oral remarks).

## Level 1 — the model

```
python3 -m pytest -q callens_maurin cellmodel      # 32 tests
python3 -m callens_maurin                          # M, S and D on a simulated world
python3 paper/figdual/make.py                      # the seven teaching figures (needs matplotlib)
```

## Level 2 — self-tests

Every analysis script in `sim/` written since test E13 has a `--selftest` mode on simulated
data: no download, no real outcome. For instance:

```
ELENCHUS_ZERO_FIX=1 python3 -P sim/dual_model.py --selftest
python3 -P sim/known_answer_trial.py --selftest
python3 sim/verdict_lean.py --selftest
python3 repro/verify_logs.py --selftest
python3 repro/fetch.py --selftest
```

## Level 3 — Lean

Nine files in `lean/`, pinned module imports, no blanket `import Mathlib`. They were checked
with Lean v4.34.1 and v4.34.0-rc2 against a Mathlib already built on the author's machine.
The gate script (`sim/lean_gate_file.py`) is tied to that machine's two environments and to
a runner outside this repository; on another machine, compile each file directly:

```
# in any Lake project that depends on Mathlib (toolchain v4.34.x)
lake env lean /path/to/lean/DualModel.lean            # 26 theorems, then 26 "depends on axioms" lines
lake env lean /path/to/lean/VerdictArithmetic.lean    # 26 comparisons
lake env lean /path/to/lean/NetworkModel.lean         # 8 theorems of the network model R
```

Success is: exit code 0, no `sorry`, and every `#print axioms` line listing only `propext`,
`Classical.choice`, `Quot.sound`. The logs of the author's runs are `results/lean_gate_*`.

`lean/VerdictArithmetic.lean` is generated: `python3 sim/verdict_lean.py` reads
`program/VERDICTS.psv`, refuses any row whose two numbers are not printed in the named log,
and writes one theorem per comparison. The kernel checks the comparison, not the numbers.

## Level 4 — the data, and the analyses again

**The raw data are not in this repository.** They are public files of other bodies; the
programme's rule is not to redistribute a file unless its terms clearly allow it. Instead:

- [`repro/manifest.psv`](repro/manifest.psv) lists every file read, with its size, its
  sha256 and, where it could be established, the address it came from;
- [`repro/SOURCES.md`](repro/SOURCES.md) gives the terms of reuse of each source, with the
  sentence read, and lists the files whose origin was not recorded;
- [`repro/fetch.py`](repro/fetch.py) downloads what has an address and verifies everything.

```
python3 repro/fetch.py DATA                 # anonymous download, then size and sha256 of each file
python3 repro/fetch.py DATA --check-only    # verify files you obtained yourself
python3 repro/verify_logs.py DATA E32 E28   # run again in a throw-away copy, compare with the committed logs
```

`repro/verify_logs.py` never touches the committed logs: it copies the repository at `HEAD`
into a temporary directory and runs there. Lines that only report a duration are set aside;
any other difference is printed. The tests it knows, with their durations, are in
[`repro/commands.psv`](repro/commands.psv); for the others, the command is in the `repro`
column of `program/CLAIMS.psv`.

**A reproduction is not a second run.** Each registered test was run once and its verdict is
the one of the committed log. If your log differs, that is a finding about reproducibility,
to report as an issue; it does not change a verdict silently.

## What was reproduced by the author's machine, and when

See [`repro/REPRODUCED.md`](repro/REPRODUCED.md): the tests run again in a throw-away copy
on 22 November 2026, and whether each log came out the same.

## Known limits of this protocol

- One machine, one operating system, one set of library versions. No container image.
- The long analyses (E24-b, E27: about 70 minutes; earlier ones up to five hours) were not
  all run again.
- Two input files are not the original publications but transcriptions or derived lists
  (the stem-cell table of E24; see `repro/SOURCES.md`).
- The people of 2005–2014 in the survey have been read by several tests; "locked" means
  locked for one variable, not unseen.
