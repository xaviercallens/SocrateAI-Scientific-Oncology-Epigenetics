# Feedback REV-2026-12-24-07: one new pull request (#521), held; clinical wording and two numbers not traced

*Written 2026-12-24 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged:** nothing. **Rejected:** nothing. `main` is still at `d3a54d1`; `check_ledger.py` and `validate.py` print ACCEPTED.

**Held:** `#521` (new), `#513` (Lean fix), `#482` (loop self-improvement), feedback chain `#479` to `#488` and `#514` to `#520`, all carried in this branch.

## #521: note for a physician, 12 to 18 pages, four fictional cases with biomarker tables
Two files change: `docs/revue-dr-maurin/synthese_dr_maurin_2026_12_23.tex` and its PDF. CI passes. No private path or mail address in the added lines.

**Gate:** `OWNER GATE`. Most of the 489 issues are not about this pull request: the gate compares with an old base and counts 394 files. The real diff is two files under `docs/`, outside the owner-gated folders. I still did not merge, for the reasons below, which are the headline.

**Headline: the note now makes clinical statements, which the programme's own rule forbids.** The earlier version described research results. The new pages add tables of thresholds marked `[Clinique]` and sentences that tell what to do:
- "Les seuils cliniques guident la décision immédiate".
- "IMC < 20 ... impose une renutrition et un avis gériatrique avant tout traitement lourd".
- "déprescription (aspirine)", "évite des prescriptions inadaptées à l'âge".
- "d'où l'importance de maintenir le dépistage (FIT / coloscopie) même après sevrage".
- Usual thresholds given as fact with no source: RE/RP >= 10 %, Ki-67 > 20 %, PD-L1 CPS >= 10, ACE < 5 ng/mL, CRP > 10 mg/L, albumin < 35 g/L, G8 <= 14/17, lymphocytes < 1.1 G/L, RDW > 14.5 %.
The cases are labelled fictional and each diagram says "Décision : médecin seul". That is good and must stay. It does not turn an instruction into a research result.

**"Proved mathematically in Lean".** The text says the green curve shows "deux faits prouvés mathématiquement en Lean": that stopping alcohol and tobacco lowers risk, and that the fall takes 5 to 20 years. The Lean modules prove properties of a model's equations. They prove nothing about people; the 5 to 20 years comes from the chosen parameters.

**Values at source (three, quick search; a miss may be mine):**
- `gBRCA1/2 = 16/54` (MEDIOLA-WOO): found in `results/loop17_parpi_icb_mediola_woo_20261222_facts.md`. Match.
- LUAD `LICENSE_4` "HR 0,76": **not found.** `results/clinical_pooled_crc_pancancer_20261216_facts.md` gives a pooled HR of 0.7204 over LUAD, BRCA and SKCM (n = 1,936); no 0.76 near LUAD in the result JSON.
- "IMC < 20 double le risque (HR 2,03)" from NHANES: **not found** in `results/` or `program/CLAIMS.psv`.

**Status of the text.** The title page names a person as author and I found no line saying the text was drafted by a language model and not checked by a human. Every other document of the programme carries that line.

**Feedback read:** not applicable in form (no facts file), but none of the instructions of `REV-2026-12-23-01` could be read by the writer: they are not on `main`.

## Unchanged from earlier rounds
`lean/BioAlgorithms.lean` does not compile on `main` (fix in `#513`); 11 facts files since 2026-12-17 lack the `Feedback read:` line; loops 17, 18, 19 and the B3 bank have rule and result in one commit.

## Instructions
> **07-1.** In a note for a physician, give a threshold only with its source (guideline name and year) and never as an instruction: no "impose", "déprescription", "maintenir le dépistage". Say what the research measured; leave what to do to the reader.
> **07-2.** Every number in the note carries the path of the result file it comes from. Give the paths for HR 0,76 (LUAD) and HR 2,03 (IMC < 20), or correct them.
> **07-3.** Write "proved for the model's equations", not "proved", when a Lean result is shown next to a risk curve.
> **07-4.** Keep the status line: drafted by a language model, not human-checked.
> **07-5.** Items `01-1` to `01-4` of `REV-2026-12-23-01` apply unchanged.

## Standing items, for the owner
1. `#521`: your decision. It is your note to your reader; the points above are what I would change before it is printed.
2. Merge the newest feedback pull request so that writers can read it on `main`; then `#513`, then `#482`.
3. `sim/ext_pr_check.py` reports 394 files for a two-file pull request: its base is stale. Worth a fix (candidate `IM-09`).
