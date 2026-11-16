# v5.0.0 — pre-release

Adds a second, independent body of work to the repository: a pre-registered
study of whether published trial-level surrogacy conclusions follow from the
confidence intervals their own authors publish. 72 % do not.

## Read this first

**No human read any of the 119 abstracts.** Screening and extraction were
performed entirely by language model agents, double-passed and blinded, with no
value verified by a human. See `protocol/AI-INVOLVEMENT.md`. If a venue
requires human-verified extraction, this study does not meet that bar as it
stands.

## What is new

- `protocol/` — two pre-registrations, both committed before their data
  existed, with the amendments that followed and the AI declaration
- `data/` — extraction rows for both queries, pooled, with PMID and DOI per row
- `sim/determinacy_study.py` — prints the pre-registered verdict itself
- `sim/required_n.py`, `boundary_proximity.py`, `ci_width_floor.py` — mechanism
- `sim/estimand_precision.py` — the calculation that retracted an earlier claim
- `paper/direction-d1/` — the note, both editions

## Headline

Pooled over 119 screened articles and 40 eligible: 29 indeterminate (72 %), 16
compatible with both weak and strong surrogacy (40 %). A further 38–48 % of the
screened corpus publishes no interval at all.

The sample-size explanation is refuted (p = 0.80). What drives it is interval
width, and the consequence is that the zone carrying the regulatory question is
the zone the evidence cannot decide: 100 % indeterminate at the weak/moderate
boundary, 86 % at moderate/strong, against 50 % and 25 % at the extremes.

## What was withdrawn along the way

- the cross-cancer surrogacy atlas, on prior art, before any of it was written
- a candidate finding about two estimands reversing a ranking, retracted the
  same day when simulation showed the reversal arises from noise in 12.5–13.3 %
  of draws
- the implicit sample-size explanation, refuted on our own data

## Why it is a pre-release

A human has not checked a single extracted value. The Lean proofs are
uncompiled. The scope callout is unsigned. One database. See the README.
