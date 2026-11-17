# Pre-registration — G0.1, first human verification of extracted values

**Registered 2026-11-17, before any value was checked by a person.** Written
by a language model on the owner's decision of the same day; not reviewed by
a human.

## 1. Owner decision recorded

Asked whether a check of ten values by Aurélia Callens (biology student),
with Dr Henry Maurin re-checking some of them, counts as the human
verification the project requires, the owner answered **yes** on 2026-11-17.
This protocol fixes how that check is run and reported. It covers 10 of the
40 rows; the other 30 stay unverified and are reported as such.

## 2. Who checks what

| Checker | Rows of `data/VERIFICATION-SHEET.md` | File to fill |
|---|---|---|
| Aurélia Callens (student) | 1 to 10 | `data/verification/aurelia.psv` |
| Dr Henry Maurin (physician) | 1 to 4 | `data/verification/henry.psv` |

Rows 1 to 10 are the sheet's own order, most suspect first. Rows 1 to 4 are
the four implausibly narrow intervals that carry the sensitivity of the
headline figure. The owner may change these row sets before the first entry
is written, by a dated line in `protocol/AMENDMENTS.md`; not after.

## 3. Rules

- Each checker works alone from the article (abstract, and full text when
  accessible), following the sheet's instructions, and does not look at the
  other's file. The second checker fills their file before reading the first.
- No AI agent fills, completes, corrects or pre-reads either file. An agent
  may only run the comparison once both files are committed.
- Each row gets: statistic type found, estimate found, interval found, level
  of association (trial-level, or not), and a flag: `OK`, `DIFF` (a value
  differs), `LEVEL` (not a trial-level association), `NOTFOUND`, `UNSURE`.
- `UNSURE` is a valid entry. Nothing is pre-filtered; disagreements that
  favour our result are recorded like the others.
- Files are committed as filled, signed with name and date in the commit
  message or the file's first line.

## 4. What is reported (fixed now)

| Quantity | Definition |
|---|---|
| Agent error rate, student check | rows flagged `DIFF` or `LEVEL` by Aurélia, out of the rows she could decide (not `UNSURE`, not `NOTFOUND`) |
| Agent error rate, physician check | same, Dr Maurin's rows |
| Student–physician agreement | rows 1 to 4 with the same flag, out of 4 |
| Coverage | rows decided by at least one human, out of 40 |

## 5. Verdict table (fixed now)

| Outcome | Consequence |
|---|---|
| Fewer than 8 of the 10 rows decided | INSUFFICIENT; G0.1 stays open |
| Student and physician disagree on 2 or more of rows 1 to 4 | UNINFORMATIVE for the student check; all ten rows go to the physician or another qualified reader |
| Any decided row flagged `DIFF` or `LEVEL` | the data files are corrected, study II is re-run, and both figures (before, after) are published |
| No decided row flagged | "no error found in n of 40 rows", with n stated; never "the extraction is verified" |

Whatever the outcome, ledger row X-001 moves to tier C only for the rows
checked, and the README states the coverage beside the headline figure.

## 6. What this cannot establish

Thirty rows remain unchecked. A student's check, even confirmed on four rows
by a physician, is not an audit by a methodologist in surrogacy. The 79
articles screened out are not re-examined.
