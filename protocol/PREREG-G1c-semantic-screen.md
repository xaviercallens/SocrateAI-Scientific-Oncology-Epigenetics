# Pre-registration — G1c, semantic literature screen for family 2

**Registered 2026-11-17, before the script was run.** Loop iteration 9.
Written by a language model; not reviewed by a human.

## 1. Why

G1 and G1b used a handful of keyword queries that returned 0 to 6 records
each. Family 2 (DNA-methylation maintenance) is the only candidate left, on
the strength of "nothing found" in a thin search. This iteration widens the
net: broad PubMed retrieval, then ranking of every abstract by a
sentence-embedding model from Hugging Face, so that a rigorous treatment
worded differently from our keywords can surface. It is scripted
(`sim/lit_screen.py`), so the log can be regenerated, unlike G1 and G1b.

## 2. Corpus (fixed now)

NCBI E-utilities, relevance order, no account key, no date limit:

| Id | Query | Max records |
|---|---|---|
| Sa | `DNA methylation mathematical model` | 300 |
| Sb | `DNA methylation maintenance model stochastic` | 300 |
| Sc | `epigenetic memory bistability model` | 300 |
| Sd | `CpG methylation inheritance model collaboration OR cooperative` | 300 |
| Decoy | `hip fracture surgery outcome` | 40 |

Records without an abstract are dropped. Raw abstracts are cached outside
the repository; the repository keeps identifiers, titles and scores.

## 3. Model and ranking (fixed now)

`NeuML/pubmedbert-base-embeddings`, revision
`b79526d6ef3645e0df4530322e266f24c829f5ef` (Apache-2.0), mean pooling,
cosine similarity, CPU, downloaded anonymously. Each abstract (title +
abstract, truncated to 512 tokens) is scored against one fixed probe text:

> We prove analytically that the deterministic mean-field model of DNA
> methylation maintenance with collaboration between CpG sites is bistable,
> and we derive the exact parameter region of bistability in closed form.

The 30 highest-scoring non-decoy abstracts are read by the agent and
classified with the definitions of `PREREG-G1` §2.

## 4. Controls

- **Retrieval and ranking, positive.** Haerter et al. (PMID 24288373) and
  Utsey and Keener (PMID 32613387) must both be in the corpus and both rank
  in the top 60. Otherwise the screen is blind or the ranking is not doing
  its job: UNINFORMATIVE.
- **Ranking, negative.** No decoy abstract in the top 60, and the median
  decoy rank in the bottom half of the corpus. Otherwise UNINFORMATIVE.
- **Model sanity.** The probe scored against itself gives 1.000 ± 0.001.

## 5. Deciding papers

In the same iteration the agent opens the full text of Chen, Al-Radhawi,
Sontag 2020 (PMC7993226), and of Utsey and Keener 2020 if an open version
exists, and records the equations that bear on bistability with locations.

## 6. Verdict table (fixed now)

| Outcome | Verdict for family 2 |
|---|---|
| A control fails | UNINFORMATIVE; RETAINED-NARROW stands as before |
| A top-30 abstract or a deciding full text gives a proof or closed-form bistability region for a deterministic model of CpG methylation maintenance | **WITHDRAWN** (agent reading; human confirmation owed) |
| Closed-form results exist only for a neighbouring model (single-site, no collaboration; or methylation coupled to a gene network) | RETAINED-NARROW, with the neighbouring results cited and the open question restated |
| Nothing rigorous in the top 30 nor in the deciding texts | RETAINED-NARROW, now on a corpus of stated size |

Under ambiguity, the reading against our hypothesis.

## 7. Limits

An embedding model ranks by resemblance, not by truth; rank 31 is not read.
PubMed covers mathematics journals poorly; arXiv is not searched here. The
agent reads its own top 30. A human reading is still owed.
