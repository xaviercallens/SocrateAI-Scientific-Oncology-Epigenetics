# Loop G-L: filling the layers, autonomously and safely

Drafted 2026-11-28 by a language model, not reviewed by a human. Extends `program/LOOP.md`; goals in `program/LAYERS-GOAL.md`; policy `layers/POLICY.md`. Workflow: `.claude/workflows/layers-overnight.js`. No clinical claim.

```
  0 SURVEY    read layers/STATUS.md and the manifests: which slots are EMPTY or DESIGNED, which open data requests
  1 FILL      parallel agents, each owning disjoint files: per-cancer cards (layers L2, L4, L5, L6) and cross-cutting layer content
              (layers L1, L3, L4, L5, L6, intake, ML-methods catalogue); literature by PubMed and other connected search tools; each writes
              slot updates to results/layers_updates/<unit>.json, never edits a manifest directly
  2 MERGE     layers/core/apply_updates.py applies updates (status at most PRIOR), validates, rolls back on any fault
  3 CRITIQUE  independent agents, three lenses: overclaim and policy (advice phrasing, status without evidence), citation honesty (every PMID retrieved?),
              scientific red team (wrong mechanism, missing major cancer or modality, double counting). They write findings, never fix silently
  4 REPAIR    a repair agent applies accepted findings through updates; the validator must say ACCEPTED
  5 COMPLETE  a completeness critic names what is missing; if it names gaps, one more targeted FILL round (cap 2 rounds per night)
  6 RECORD    results/layers_night_<date>.md with counts by status, citations retrieved, findings kept and rejected, open owner gates
  7 HALT      owner gates of LAYERS-GOAL.md; nothing pushed, nothing outside layers/ and results/layers_*, no ledger rows written by agents
```

Rules: (1) agents write only inside `layers/<their unit>`, `results/layers_*` and `sim/layers_*`; (2) a citation counts only if the agent retrieved it in this run; unretrieved memory is written as "recalled, unretrieved" and tier X; (3) abstract-only numbers are marked; (4) advice phrasing is a fault; (5) an agent that cannot do its unit says BLOCKED with the reason and writes nothing invented; (6) the main session, not an agent, writes ledger rows, amendments and commits after reading the record (local commits only, no push); (7) after an ACCEPTED merge the main session moves the applied update files to `results/layers_updates/applied/`; a merge applies only new files, and an owner decision on a status is locked with `status_cap` (LL-10); (8) long computations, if any, use `sim/run_resilient.sh` (LL-7).

Stop conditions: validator ACCEPTED and completeness critic with no gap; two rounds; a validator fault that repair cannot remove (then manifests stay rolled back and the record says so).
