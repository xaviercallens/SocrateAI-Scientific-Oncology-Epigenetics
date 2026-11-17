# Pre-registration — G1, prior-art screen of the three model families

**Registered 2026-11-17, before any search was run.** Loop iterations 3 to 5
(one family each, in the order fixed by the owner). Written by a language
model; not reviewed by a human.

## 1. Question

For each family of epigenetic-switch models, does the published literature
already contain a **rigorous treatment of bistability** of a deterministic
(ODE) model of that family?

1. Nucleosome-modification feedback (Dodd et al. 2007 and descendants).
2. DNA-methylation maintenance with collaboration between CpG sites.
3. PRC2 / H3K27me3 spreading and memory.

This is a screen, not a result about biology. Target tier of every row it
produces: **L** (cited), never C or A.

## 2. Definitions fixed now

**Rigorous treatment** (any one suffices):
- R-proof: a theorem with a proof, a computer-assisted proof, a validated
  enclosure or a formal verification of bistability, or of the parameter
  region where it holds;
- R-analytic: a closed-form derivation of the steady states and their
  stability, or of the bifurcation boundary, for the model's equations.

Under ambiguity the reading against our hypothesis is taken: R-analytic
counts as rigorous. Numerical bifurcation diagrams and stochastic simulations
alone do not count.

**Evidence level** of each reading is recorded: *full text* (open-access text
opened) or *abstract* (title and abstract only). A classification made from an
abstract is provisional and says so.

## 3. Searches (fixed now; no query is added after seeing results)

PubMed, 20 results each, sorted by relevance:

| Id | Query |
|---|---|
| Q1a | `nucleosome modification epigenetic memory bistability model` |
| Q1b | `chromatin modification circuit bistability mathematical analysis` |
| Q2a | `DNA methylation maintenance model bistability collaboration CpG` |
| Q2b | `DNA methylation dynamics mathematical model bistable inheritance` |
| Q3a | `Polycomb H3K27me3 mathematical model bistability memory` |
| Q3b | `PRC2 H3K27me3 spreading model epigenetic memory` |
| QC  | `multistationarity parameter regions phosphorylation` (control) |

Consensus (three results each), one plain-language query per family:
"rigorous mathematical proof of bistability in [family] model".
alphaXiv, at most two searches, on proofs of multistationarity for epigenetic
or chromatin modification models.

Budget: these searches, plus at most eight article records or open-access
full texts opened. No other source. References recalled from the model's
memory may be listed only with the status "memory, not retrieved".

## 4. Controls

- **Positive (retrieval), per family.** The founding paper must appear in the
  results of that family's PubMed queries: Dodd et al. 2007 *Cell* (family 1);
  Haerter et al. 2014 *Nucleic Acids Res* (family 2); Angel et al. 2011
  *Nature* (family 3). If it does not, the search for that family is blind to
  a paper we know exists and the family's verdict is UNINFORMATIVE.
- **Positive (classification).** QC targets a field where rigorous parameter
  regions of multistationarity are known to be published. At least one QC
  result must be classified R-proof or R-analytic under §2. If none is, the
  criterion cannot recognise rigour from an abstract and every RETAIN below
  is downgraded to UNDETERMINED.
- **Negative.** A paper that reports only stochastic simulation must be
  classified "not rigorous". The first such paper met is recorded as the
  negative control; if no simulation-only paper can be told apart from a
  rigorous one at the evidence level available, verdicts are UNDETERMINED.

## 5. Verdict table (fixed now), per family

| Outcome | Verdict | Consequence |
|---|---|---|
| Retrieval control fails | UNINFORMATIVE | family neither kept nor withdrawn; search to be redone by a human |
| A rigorous treatment found, full text | **WITHDRAWN** | cite it; no novelty may be claimed on that family's bistability |
| A rigorous treatment indicated by an abstract only | WITHDRAWN (provisional) | same, pending a human reading |
| No rigorous treatment found, controls pass | RETAINED (provisional) | candidate for G2; "not found in these searches" is the only claim |
| Classification control fails | UNDETERMINED | human reading needed |

Three withdrawals close G1 with a negative note (GOAL.md). In that case the
only contribution still open is a machine-checked certificate of an already
known result, and it must be described in exactly those words.

## 6. What this screen cannot establish

That no rigorous treatment exists: a search finds, it does not exclude.
Mathematics journals are poorly covered by PubMed. The readings are made by
the agent that wrote this protocol; the examination step is a human reading
by Aurélia Callens of the papers cited, which has not happened. The choice of
the model for G2 belongs to the owner and co-authors, not to this screen.

## 7. Output

`results/g1_prior_art_screen.md`: for each query, the date, the number of
results, the identifiers returned, the controls, the classification of each
paper opened with its evidence level, and the verdict. It is a transcription
by the agent of tool output, not a script log; that weakness is stated in it.
