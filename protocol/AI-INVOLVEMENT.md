# Declaration of generative-AI involvement

This file states what was done by a language model and what was not, at the
level of detail a reviewer would need to decide how much weight the work can
carry. It is deliberately specific. A sentence saying "AI was used for data
extraction" would not let anyone judge this study.

## The short version

**No human read any of the 119 abstracts.** Screening, eligibility decisions
and numeric extraction were performed entirely by large language model agents.
The human authors have not independently verified a single extracted value.

Everything below qualifies that statement; none of it withdraws it.

## Who did what

| Step | By | Human verification |
|---|---|---|
| Research question, protocol, decision rules | Claude Opus 5, in dialogue with X. Callens | Author-reviewed before registration |
| PubMed queries (both) | Claude Opus 5 | Reviewed; recorded verbatim in the protocol |
| Screening against I1–I4 / E1–E7, 119 articles | 10 independent Claude agents | **None** |
| Numeric extraction of estimates and intervals | the same 10 agents | **None** |
| Adjudication of disagreements | Claude Opus 5 | Reasoning recorded in `AMENDMENTS.md`; not independently checked |
| Analysis scripts, simulations | Claude Opus 5 | Code is public and deterministic; outputs reproducible |
| Manuscript | Claude Opus 5 | Author-reviewed |

## What the double extraction does and does not support

Each article was screened and extracted twice, by agents that could not see one
another's work and were given only the criteria — not the hypothesis, not the
expected answer, not the pilot's figures.

**It supports:** that the numbers were transcribed faithfully from the
abstracts the agents were shown. Across 119 articles there were **zero**
disagreements on any confidence-interval bound.

**It does not support:** inter-rater reliability in the sense a methods
reviewer means. Two instances of the same model family, given the same prompt,
are not two independent raters. They share training, failure modes and blind
spots. A systematic misreading would be reproduced by both passes and would
show up as perfect agreement — which is exactly what we observed, and which is
therefore *also* consistent with a shared error.

This is the study's deepest unverified assumption. It is not resolved by any
analysis reported here.

## What would falsify the extraction

A human with the 40 included abstracts could check every extracted estimate and
interval in an afternoon. `data/determinacy_rows_pooled.psv` carries the PMID
and DOI for each row precisely so that this is cheap. Until someone does it,
the numeric layer of this study rests on unverified machine transcription.

We consider this the first thing a collaborator should do, ahead of the
multi-database replication.

## Known failure modes we observed

- **Stripped superscripts.** PubMed's indexed text drops superscripts, so a
  coefficient of determination appears as a bare "R". Agents resolved this from
  the methods wording where possible and flagged it where not. Four articles'
  statistic type remains disputed between passes; all four were checked and are
  immaterial to the result.
- **Protocol ambiguity surfaced, not hidden.** Agents repeatedly refused to
  force articles into ill-fitting codes and flagged the gap instead. This
  produced Amendments 1 and 2. We regard this as the double extraction working.
- **Level-of-association errors are the live risk.** Distinguishing a
  trial-level treatment-effect correlation from an arm-level or rate-level one
  requires reading the methods carefully. This is where we would expect a
  shared machine error, and it is the specific thing a human check should
  target.

## Reporting standards

No journal guideline we are aware of covers a study whose entire screening and
extraction layer is machine-performed. We have therefore stated the facts
plainly rather than mapping them onto a checklist that was not written for
this. If a venue requires human-verified extraction, **this study does not meet
that bar as it stands**, and should be presented as a machine-extracted
screening study pending human verification.
