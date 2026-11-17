# G1b — full-text reading by the agent, result

**Run 2026-11-17**, after `protocol/PREREG-G1b-fulltext-reading.md` (commit
`a90efc7`). Transcribed by the agent from tool output; not a script log. Not
reviewed by a human: every location below is given so that a person can
check it in minutes. Sources: arXiv full texts via alphaXiv; PubMed records.

## 1. Full texts opened (4 of the 7 allowed)

| Paper | Opened as | Pages returned |
|---|---|---|
| Bruno, Campos, Fu, Del Vecchio, Williams 2024 | arXiv 2405.10184v1 | 1, 3, 5, 14, 15, 24, 26, 30, 35, 37 and SI extracts |
| Micheelsen, Mitarai, Sneppen, Dodd 2010 (*Phys Biol* 7:026010) | arXiv 1002.1600v2 | all 14 |
| Jost 2014, "Bifurcation in epigenetics" | arXiv 1401.2749v1 | all 5; supplement not opened |
| Movilla Miangolarra, Howard 2024 (*Phys Biol*) | arXiv 2407.06019v2 | 1–10, 12, 14, 15 |

Not opened: Chen, Al-Radhawi, Sontag 2020 (title not found in the index;
stays at abstract level). No further paper was added.

## 2. What each text contains, with locations

**Micheelsen et al. 2010 — R-analytic.** Two-state model (modified /
anti-modified), recruitment needs two nucleosomes. Eq. (3): drift
`dm/dt = (α/N)(2m − 1)[m(1 − m) − 1/F]`, "implying that there is bistability
when F > 4". Eq. (7): effective potential in closed form. Appendix: minimum
at `m_A = 1/2 − sqrt(1/4 − 1/F) + 1/(2N)`. Page 4: without cooperativity
"one never obtains more than one stable fixed point".

**Jost 2014 — R-analytic.** Three-state model (unmarked, active, inactive);
the text names H3K9 methylation and "methylation of H3K27 (Polycomb-type
chromatin)" as possible inactive marks. Mean-field equations (5)–(6). Fixed
points `m0 = 0` and `m± = ±(k0/ε)·sqrt((ε/k0 + 1)(ε/k0 − 3))`, critical
point `ε_c = 3·k0`, supercritical pitchfork (page 2). Asymmetric case: cusp;
"we find an exact parametric expression for the boundary between the mono-
and bistable regions" (page 3, derivation in the supplement, not opened).

**Movilla Miangolarra and Howard 2024 — R-analytic.** Three-state model
A ⇋ U ⇋ M of fission-yeast heterochromatin, equations (1)–(2). Fixed points
in closed form, equations (3)–(7). Appendix A, linear stability: the
symmetric fixed point is stable if `k_c < k_d + 2` and a saddle otherwise,
where the two asymmetric fixed points are stable. Separatrix `c_a = c_m`
(section 2.2). Page 5: marks "catalysed by Polycomb Repressive Complex 2
will take longer than a cell cycle to settle into a fixed point", so the
paper's switching-rate assumption does not hold for PRC2.

**Bruno et al. 2024 — rigorous, on a different question.** Theorems on a
singularly perturbed continuous-time Markov chain: limiting stationary
distribution (Lemma 4.1, Theorem 4.1), order and leading coefficient of mean
first passage times, monotone dependence on erasure asymmetry (section 4.3).
Applied to chromatin circuits with histone marks (section 2) and with DNA
methylation (section 5). No deterministic bistability region is derived; the
bimodality of the stationary distribution in the limit ε → 0 is the object.

## 3. Family 2 search, redone

| Id | Results | PMIDs |
|---|---|---|
| Q2c | 3 | 24288373, 26932361, 32275652 |
| Q2d | 3 | 34774717, 40429892, 23667423 |
| Q2e (known item) | 4 | 24288373, 29379519, 26932361, 26923344 |

Retrieval control: **pass** — Haerter et al. is PMID 24288373
(10.1093/nar/gkt1235), returned by Q2c. Records opened (4): 24288373
(stochastic simulations); 34774717, Zagkos et al. 2021,
10.1016/j.exger.2021.111623 (stochastic model, "predicts" bistable levels);
40429892, Ghimire and Joh 2025, 10.3390/ijms26104751 (satellite repeats,
another system); 23667423, Grácio et al. 2013, 10.1371/journal.pone.0060240
(mass-action stem-cell network, simulation). None states a proof or a
closed-form bistability condition in its abstract.

## 4. Controls

Classification is discriminating: three papers classified R-analytic with
quoted equations, one rigorous on another question, four simulation-only.
Retrieval control for family 2 passes this time.

## 5. Verdicts, by the pre-registered table

| Family | Verdict | Basis |
|---|---|---|
| 1 Nucleosome-modification feedback | **WITHDRAWN** (agent full-text reading; human confirmation owed) | Closed-form bistability conditions in three papers: F > 4 (Micheelsen 2010), ε > 3·k0 and the asymmetric boundary (Jost 2014), k_c > k_d + 2 (Movilla Miangolarra and Howard 2024) |
| 3 PRC2 / H3K27me3 | **WITHDRAWN for the generic read-write form** (same caveat) | Jost 2014 treats the three-state model and names Polycomb-type H3K27 methylation as an instance. Reading taken against our hypothesis. |
| 2 DNA-methylation maintenance | **RETAINED-NARROW** (provisional) | Rigorous results exist on a different question (Bruno et al. 2024, stochastic chain including DNA methylation). No closed-form or proved bistability region of a deterministic CpG-collaboration model was located. |

Two withdrawals, not three: G1 is not closed.

## 6. What stays open, stated precisely

- **Family 2.** Open question: for the mean-field equations of a
  collaborative CpG model (unmethylated, hemimethylated, methylated sites,
  with recruitment by methylated and by unmethylated sites, and replication),
  is the region of parameters giving two stable states known in closed form
  or enclosed rigorously? Two papers could answer yes and were **not** read
  in full: Utsey and Keener 2020 (keyword "mean field approximation") and
  Chen, Al-Radhawi, Sontag 2020 ("theoretical analysis"). A human reading of
  those two decides.
- **Family 3, specific variants.** Models with the ladder me0 to me3 and
  transcription opposing PRC2 (Berry et al. 2017) were not opened. They are
  not a retained family; they are an unexamined narrow candidate.
- Jost's supplement (the exact boundary) was not opened.

## 7. Consequences (exploratory, written after the results)

- For families 1 and 3 the only contribution left is a machine-checked
  certificate of known formulas. It would be new as a formal artefact, not
  as mathematics or biology, and must be described in those words.
- The toy equation written for the course (`cours/04-interrupteur.md`),
  `a·m²(1 − m) − b·m`, was presented as invented. Its bistability condition
  `a/b > 4` has the same form as Micheelsen's `F > 4`: it is a one-sided
  variant of a published model. The course is corrected to say so.
