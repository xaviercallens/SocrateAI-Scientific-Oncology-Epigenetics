# G1c — semantic literature screen for family 2, result

**Run 2026-11-17**, after `protocol/PREREG-G1c-semantic-screen.md` (commit
`2a3eb59`). Script log: `results/lit_screen_g1c_log.txt` (regenerable with
`sim/lit_screen.py`). The classification below is the agent's reading of
abstracts; not reviewed by a human. Bibliographic data from PubMed.

## 1. Corpus and controls (from the script log)

691 distinct records, 686 with an abstract, 647 non-decoy. Embedding model
`NeuML/pubmedbert-base-embeddings` (Hugging Face, pinned revision).

| Control | Outcome |
|---|---|
| Probe against itself | 1.0000 — pass |
| Haerter et al. in the top 60 | rank 2 — pass |
| Utsey and Keener in the top 60 | rank 5 — pass |
| Decoys (hip-fracture abstracts) | best rank 641, median 667 of 686 — pass |

## 2. Reading of the top 30 (abstract level)

| Rank | Paper | Reading | Class |
|---|---|---|---|
| 1 | Model-based robustness and bistability analysis for methylation-based epigenetic memory systems, *FEBS J* 2021, PMID 33774905 | Synthetic memory circuit; "a bifurcation analysis shows that the system operates in the bistable range" | bifurcation analysis of a neighbouring model (engineered circuit); numerical or analytic not stated |
| 2 | Haerter et al. 2014, PMID 24288373 | Stochastic simulations | simulation |
| 3 | Chen, Al-Radhawi, Sontag 2020, PMID 32842865 | Methylation coupled to a gene network; "computational and theoretical analysis" | neighbouring model; ambiguous |
| 4, 7, 13 | Zagkos et al. 2019, 2018, 2021 | Linear and nonlinear models; nonlinear one "predicts" bistability | ambiguous / simulation |
| 5 | Utsey, Keener 2020, PMID 32613387 | Stochastic model, mean-field keyword, predicts bistability | ambiguous |
| 6 | Dodd et al. 2007 | Family 1 | simulation |
| **8** | **Sontag, Lorincz, Luebeck 2006, *J Theor Biol*, "Dynamics, stability and inheritance of somatic DNA methylation imprints", PMID 16806276** | "a mathematical model of CpG methylation … consistent with the cooperative roles of de novo and maintenance methylation. This model describes … bifurcations in methylation levels, thus the dual stability of both hypo- and hypermethylated genomic regions" | **analytical treatment of bistability indicated** |
| 9 | Cluster mean-field theory, *J R Soc Interface* 2022, PMID 35078341 | Mean-field models "solved numerically" | numerical |
| 10 | Lövkvist et al. 2016 | Data analysis and simulation | simulation |
| 11 | RNA-directed DNA methylation, 2024 | Plant pathway, stochastic model | other system |
| 12 | Nucleosome dynamics and CpG islands, *Phys Rev E* 2016, PMID 27415308 | Methylation coupled to nucleosome occupancy | not stated; unread candidate |
| 14, 23 | Post-replication methylation kinetics, 2022, 2020 | Stochastic models fitted to data | simulation / inference |
| 15 | Ultrasensitive threshold in enzymatic activity, *Biophys J* 2026, PMID 41814656 | Stochastic model; switch-like dependence on CpG density | simulation / inference |
| 16–21, 24, 26, 28–30 | statistical, phylogenetic, review or data papers | not models of maintenance bistability | not relevant |
| 22 | Movilla Miangolarra, Howard 2024 | Family 1 (read in G1b) | R-analytic, other family |
| 25, 27 | Histone-mark physical models | Other family | not relevant |

## 3. Deciding full texts

- Chen, Al-Radhawi, Sontag 2020 (PMC7993226): **BLOCKED**. PubMed Central
  returns the abstract only for this article. Stays at abstract level; it is
  in any case a neighbouring model (methylation coupled to a gene network).
- Utsey and Keener 2020: no open version found. Stays at abstract level.

## 4. Verdict, by the pre-registered table

Controls pass. Rank 8, Sontag, Lorincz and Luebeck (2006), describes a CpG
methylation model with cooperative de novo and maintenance methylation whose
analysis gives bifurcations and the coexistence of hypo- and hypermethylated
stable states. The abstract does not say "closed form". Under ambiguity the
reading against our hypothesis is taken:

**Family 2: WITHDRAWN (provisional; abstract level; human confirmation
owed).**

## 5. Consequence for G1

Three families, three withdrawals. By `GOAL.md`, **G1 closes with a negative
note**, provisionally: for all three candidate families a rigorous or
analytical treatment of bistability is published or indicated. No novelty
may be claimed on the bistability of any of them. What the keyword searches
of G1 and G1b missed, the embedding ranking found at rank 8: the earlier
"retained" verdicts were artefacts of thin searches, as their own limits
sections warned.

## 6. What a human should check (twenty minutes)

1. Sontag, Lorincz, Luebeck 2006, *J Theor Biol* 242:890 (PMID 16806276):
   are the equilibria and the bifurcation derived analytically for the
   deterministic model? If not, family 2 returns to "narrow candidate".
2. The three equation references of `results/g1b_fulltext_reading.md` §2.

## 7. Narrower candidates seen on the way (exploratory, not screened)

These are specific recent models, not families; none has been screened and
none is retained:
- methylation coupled to nucleosome occupancy (*Phys Rev E* 2016, PMID 27415308);
- TET against DNMT3 competition with a density threshold (*Biophys J* 2026, PMID 41814656);
- PRC2 with the me0 to me3 ladder and transcription antagonism (Berry et al. 2017).
