---
name: resume-lost-session
description: Recover the state of work in this repository after a lost or interrupted session. Use when the user says the session was lost, asks to continue the work, or when it is unclear what the last step was.
---

# Resuming after a lost session

1. Read the memory index, then `git status` and `git log --stat -5`. A clean tree means the last step was committed.
2. Read the tail of `protocol/AMENDMENTS.md`, `docs/PROPOSITIONS-MODELES.md` (last "Suite donnée" section) and
   "Decisions the owner must make" in `program/GOAL.md`. These say where the loop stopped and why.
3. Run `python3 sim/check_ledger.py`; it must print ACCEPTED.
4. Check for running or finished background runs: `ls -t results | head`, and logs without an "after the run"
   amendment.
5. If the loop stopped at an owner decision, ask the owner one question with a recommendation. Do not decide it.
6. Session scratch folders do not survive. Anything not in the repository or in memory is gone: rebuild it from
   the written description and say that it is a rebuild.
