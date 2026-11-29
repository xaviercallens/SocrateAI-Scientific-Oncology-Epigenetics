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

## Review of the approach after two runs (2026-11-29)

Written by a language model, not reviewed by a human. What the two runs (records `results/layers_night_2026-11-28.md`, `results/layers_gl3_2026-11-29.md`) showed, and what changed.

| Weakness found | Change |
|---|---|
| "Retrieved" rested on each agent's word; no log | `sim/layers_citation_audit.py --fetch` checks every cited PMID against PubMed and writes `layers/CITATIONS.psv`; the validator rejects a PMID that is unknown, not found, or retracted and not named as such. First audit: 802 PMIDs, all found, 1 retracted (already named and excluded). Existence only: whether the abstract supports the claim still needs a reader |
| PRIOR needed only two evidence strings | PRIOR needs two verified sources (PMIDs found and not retracted, or ledger ids) |
| A merge replay undid an owner decision (LL-10) | `status_cap` in the manifest, enforced by merger and validator; merged update files archived |
| Two units wrote the same files (LL-9) | disjoint file names per unit, existence test before writing |
| Doses and advice passed a weak lint | stricter lint folded into the validator; treatment-dose patterns added |
| Interface schemas were checked by a separate script nobody had to run | the validator runs `sim/layers_schema_check.py` |
| Fill agents wrote breadth faster than critics could read | next runs: fewer units, each row of a card with its own source and a retrieval log line; a reader-critic checks claims against abstracts for a stated sample, and the sample size is written in the record |

Order of a run from now on: FILL (with a retrieval log per unit, `results/layers_retrieval/<unit>.psv`: pmid, what was read, the claim it supports) -> AUDIT (`layers_citation_audit.py --fetch`) -> MERGE (new files only) -> CRITIQUE -> REPAIR -> validator ACCEPTED -> main session archives the update files and commits.

Still not solved: no human has read any card; claim-level support is checked by sample only; harm columns are incomplete; nothing is fitted beyond the three earlier slots. The next step that adds knowledge, not text, is a first real data step (registry incidence tables for the layer-5 baseline) through the registered-test procedure.
