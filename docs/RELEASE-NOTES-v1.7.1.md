# v1.7.1 — layers track: review of the approach, mechanical citation audit, stricter validator

Not peer-reviewed. Prepared by a language model at the owner's request; no human has read the cards or scripts line by line. Research infrastructure only: no diagnosis, no treatment advice, no personal risk figure.

- **Citation audit:** `sim/layers_citation_audit.py` checks every PMID cited under `layers/` against PubMed and writes `layers/CITATIONS.psv`. First audit: 802 PMIDs, all found, 1 retracted (already named and excluded in the two cards that mention it). This shows the identifiers exist; it does not show that each abstract supports the claim made, which is checked by sample only.
- **Validator:** rejects an unknown, not-found or unnamed-retracted PMID; PRIOR needs two verified sources; runs the interface-schema checker; owner decisions on a status are locked (`status_cap`); treatment-dose patterns added to the lint.
- **Statuses:** four treatment slots lowered to DESIGNED on owner decision (pancreas, prostate, cervix, bladder: reference regimens not retrieved). Now 126 DESIGNED, 132 PRIOR, 3 FITTED, 0 validated, 261 slots.
- **Review of the approach:** `program/LOOP-LAYERS.md`, last section (weaknesses found in the two runs, changes, what is still unsolved). Workflows now require a retrieval log per unit and an audit step before the merge. Lessons LL-9 and LL-10 in `LL.md`.
- Ledger unchanged: A 10, C 90, L 5, X 16, `VERDICT: ACCEPTED`.
