Drafted 2026-11-28 by a language model, not reviewed by a human.

# Quick route for a clinician, a cohort principal investigator or a data holder

Read this page only; it points to the rest when needed. This repository is research infrastructure and hypothesis generation. It does not diagnose, treat, give a risk figure for a person or advise a person, and no one is asked to send identifiable data. Nothing here is an agreement, and opening a request creates no obligation on either side.

## 1. Which door
| situation | door | entry file |
|---|---|---|
| a cohort or biobank exists and may fit | register it | `COHORTS.psv` row, then `COVERAGE.md` row |
| a data resource, repository or assay platform is relevant | register it | `RESOURCES.psv` row |
| a new measurement, trial or prospective collection is proposed | protocol | `PROTOCOL_TEMPLATE.md`, then a row in `PROTOCOLS.psv` |
| a question for data already accessible under an agreement | analysis request | `ANALYSIS_REQUEST_TEMPLATE.md`, then a row in `ANALYSES.psv` |
| only aggregate tables are available | aggregate submission | `DATA_DICTIONARY.md`, table with `n` and `cell_suppressed` |
| the aim is to learn what is most needed | read the ranking | `VOI_RANKING.md` and `DATA_REQUESTS.psv` |

## 2. What to bring (one page is enough to start)
| item | in plain words |
|---|---|
| who and where | role, institution, country (no personal identifiers of any patient) |
| what exists | cohort name, size, years, populations, what was measured, which specimens are stored |
| which cancers and outcomes | for example incident cases by site, stage, death |
| which open request it could serve | pick from `DATA_REQUESTS.psv` or say none fits |
| permission status | what consent covers and who decides access; `unknown` is an accepted answer |
| what you can share | aggregates, synthetic fixtures, summary statistics, or nothing yet |

## 3. What happens next
| step | who | what comes out |
|---|---|---|
| 1 request | the submitter | one page or a template |
| 2 registration | repository owner | a registry row with status candidate or draft |
| 3 governance check | owner with the data holder | the 13-item checklist in `GOVERNANCE.md`, answered |
| 4 preflight power | author, reviewed | a simulated-null power calculation, threshold and optimiser fixed |
| 5 frozen rule | owner process | rule and refuting outcome written and hashed before data are opened |
| 6 data | owner | aggregates or synthetic fixtures only; no identifiers in git |
| 7 ledger | owner session | a ledger row with its tier |
Steps 2, 5, 6 and 7 are owner gates; an autonomous run stops after step 1 and may draft documents for steps 3 and 4.

## 4. Checking a table before sending it
```
python3 -P sim/layers_intake_validate.py --submission my_table.psv
```
The first line of the file names its kind: `#kind=aggregate;table=aggregate;dict=1;cohort=<id>` or a synthetic fixture. A real individual-level table is rejected inside the repository by design. The checker lists each fault with its line and column.

## 5. What a submission can change
A submission can move a slot from EMPTY to DESIGNED, from DESIGNED to PRIOR (two retrieved sources, each with a tier), and later up the ladder when a ledger row and, at the last rung, a named human reviewer exist. It cannot create a risk estimate for a person; layers 5 and 6 stay specifications and population-level scenarios until external validation on the target population (policy rule 4).

## 6. Where to read more only if needed
`README.md` (order and files), `GOVERNANCE.md` (consent, de-identification, federated options), `DATA_DICTIONARY.md` (fields), `COVERAGE.md` (regional gaps), `../POLICY.md` (binding rules).
