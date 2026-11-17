# Pre-registration — G1b, full-text reading by the agent and redo of the family 2 search

**Registered 2026-11-17, before any full text was opened.** Loop iteration 7.
Written by a language model; not reviewed by a human. Follows
`PREREG-G1-prior-art-screen.md`, whose verdicts rest on abstracts only.

## 1. Why, and what it does not replace

The human readings are pending. This iteration raises the evidence level of
the screen from *abstract* to *full text read by the agent*, and locates, for
each paper, the exact place (theorem, equation, section) a human needs to
look at. It does **not** discharge the human examination, and it deviates
from G1 on one point, recorded in `AMENDMENTS.md`: G1 said the family 2
search was "to be redone by a human"; here the agent redoes it, and the
human redo remains owed.

## 2. Full texts to open (fixed now, at most seven)

| Paper | Family | Question |
|---|---|---|
| arXiv 2405.10184 | 1 | Are there theorems? On which model, about what (stationary distribution, switching time, bistability of the deterministic limit)? |
| arXiv 1002.1600 | 1 | Is there a closed-form mean-field analysis of the Dodd model's bistability? |
| Movilla Miangolarra, Howard 2024 (PMC11605279) | 1 / 3 | Is the deterministic bistability derived in closed form? Does the model cover PRC2-type read-write feedback? |
| Chen, Al-Radhawi, Sontag 2020 (PMC7993226) | 2 | Is bistability of the methylation model proved or derived in closed form? |
| Jost 2014, *Phys Rev E*, "Bifurcation in epigenetics" (if an open version is found by one alphaXiv search) | 1 / 3 | Does it exist; what does it derive? |
| Up to two further open-access papers cited by the above as proving bistability of an epigenetic model | any | same |

## 3. Family 2 search, redone (PubMed, 20 results each)

| Id | Query |
|---|---|
| Q2c | `DNA methylation inheritance CpG collaboration model` |
| Q2d | `DNA methylation maintenance mathematical model bistability` |
| Q2e | `Haerter[Author] AND DNA methylation` |

Retrieval control as in G1: Haerter et al. must appear in Q2c or Q2d. Q2e is
a known-item query and does not count for the control. At most four records
opened.

## 4. Classification and controls

Definitions R-proof and R-analytic as in G1 §2. Each classification must
quote its location in the paper. Classification control: the agent must
classify the deterministic-limit analysis of at least one paper as *not*
rigorous or *not present* if that is what the text shows; a run in which
every paper is found rigorous, or every paper not, is flagged as possibly
undiscriminating and reported so.

## 5. Verdict table (fixed now), per family

| Outcome | Verdict |
|---|---|
| A rigorous treatment of the family's deterministic bistability located in a full text | WITHDRAWN (agent full-text reading; human confirmation owed) |
| Rigorous results exist but on a different question (e.g. stochastic switching times) and the deterministic bistability region is not derived | RETAINED-NARROW: the open question is stated precisely |
| No rigorous treatment in the texts opened | RETAINED (provisional), unchanged |
| Family 2 retrieval control fails again | UNINFORMATIVE, unchanged |
| A full text cannot be opened | that paper stays at abstract level |

Under ambiguity, the reading against our hypothesis is taken.

## 6. Output

`results/g1b_fulltext_reading.md`, transcribed by the agent, with locations
quoted. Ledger rows L-002, L-003, X-005 updated only as this table allows.
