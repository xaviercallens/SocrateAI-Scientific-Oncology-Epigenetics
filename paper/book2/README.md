# Second student book — "Can One Predict One's Own Cancer Risk?"

Draft of 22 November 2026, in two editions. Drafted by a language model
(Claude, Anthropic) under the direction of X. Callens. **Not peer-reviewed.
Dr Maurin commented orally on the memos of 21 November 2026 (a section of the
book records it). Since 23 November 2026 the first author declares that he has read the documents and taken part in their elaboration, and reports that Dr Maurin did too (declarations by the authors, not independent review: see `docs/CONTRIBUTION-HUMAINE.md`).** Published on Zenodo on
22 November 2026 with the first book, by the owner's decision (see
`paper/book/README.md`).

**This is not a health guide.** It gives no diagnosis, no treatment and no
monitoring programme. The personal model and the follow-up procedure it
describes are research proposals: neither has been built for real use or
validated.

- `risque_cancer_donnees_modeles.tex` / `.pdf` — French edition, 76 pages.
- `cancer_risk_data_models.tex` / `.pdf` — English edition, 74 pages.

Three placeholders are filled at build time (`AUTHORBLOCK`, `STATUSLINE`,
`COMMITHASH`); three passes of `pdflatex`.

## Contents

1. What the pre-registered analyses showed (tests E1 to E23; tier C),
   including the model written at the level of the cell (E17 to E21), the
   clonal growth measured directly (E22), and body size, energy and the
   voids of the co-mutation complex (E23).
2. A person's data: questionnaire, ordinary blood sample, methylation
   array; what each measures and what is missing.
3. The inquiry in detail, with (since 22 November 2026) a chapter "The dual
   model, step by step": the mathematics one tool at a time, pictures, five
   thought experiments, six exercises, seven short Python programs to copy
   (in `paper/figdual/`, with the figures they draw), a section on what is new
   and what is not, and the organ-by-organ results of E24-b.
   The inquiry in detail (seven chapters, as in the French edition of the
   first book).
4. The possible models; what artificial intelligence can and cannot add;
   how a model is judged (proposal, tier X).
5. A model held by the person: what it should display, conditions,
   dangers (proposal, tier X; nothing built).
6. A follow-up procedure: the study that would be needed before any
   recommendation (proposal, tier X).
7. Reducing one's risk through life: what our data support (tobacco;
   corpulence probably), and what health authorities recommend — the
   latter **cited from memory by the model and not checked against the
   source**.

## What the book does not claim

Our analyses show that, in these data, nothing beyond age and tobacco
measurably improves the prediction of death from cancer, and that no
marker detects a cancer. The book says so, and presents the personal
model and the follow-up as things to be proven, not as things to do.

The two editions differ slightly: the English one has ten exercises (the
French eight) and a longer glossary; the French one has a section listing
the questions put to Dr Maurin, which the English one omits.
