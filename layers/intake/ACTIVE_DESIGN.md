Drafted 2026-11-28 by a language model, not reviewed by a human.

# Active design: which data would reduce uncertainty most

Slot: `intake_active_design`. Script: `sim/layers_intake_voi.py` (has `--selftest`). Output: `VOI_RANKING.md`. This is Bayesian experimental design reduced to a heuristic that can run before any prior exists. **Scores are heuristic until priors exist.** The constants are placeholders chosen by the author (tier X). The ranking orders open requests for discussion; it does not estimate the value of any study and does not decide anything.

## 1. Idea
Each open data request is attached to a slot whose key parameter theta is unknown. A new dataset would shrink the posterior on theta. The expected reduction in entropy is the expected information gain (EIG), the mutual information between theta and the future data:

EIG(d) = H(theta) - E_{y given d}[ H(theta given y, d) ]

The best design d maximises EIG per unit cost, weighted by how much the answer matters downstream. Background on Bayesian design and borrowing of prior information: PMID:36566312 (abstract only, tier L). The formulas below are textbook and recalled, tier X.

## 2. The score
score = EIG_bits * (1 + downstream) * (priority / 3) * feasibility / cost

| term | definition | source of the number |
|---|---|---|
| EIG_bits | 0.5 * log2(1 + n_eff / n0) | computed from the class constants; exact for a Gaussian-conjugate parameter, an approximation otherwise |
| n0 | prior pseudo-observations, set to 2 (a vague prior) | convention, X |
| n_eff | effective observations the data class would add (layer 1: 100; layer 2: 1000; layer 3: 300; layer 4: 150; layer 5: 300) | placeholder, X |
| downstream | number of slots that transitively depend on the requested slot, read from the manifests | computed |
| priority | 1 to 3 in `DATA_REQUESTS.psv`, default by layer, owner-adjustable | convention, X |
| feasibility | min(1, 0.4 + 0.15 * number of candidate sources) | convention, X |
| cost | relative units: layer 1: 25; layer 2: 1.5; layer 3: 30; layer 4: 8; layer 5: 10 | placeholder, X |

The Gaussian identity is checked by the self-test: with prior variance s0 and n observations of variance sigma, H(prior) minus H(posterior) equals 0.5*log2(1 + n*s0/sigma), i.e. n0 = sigma/s0.

## 3. Reading the ranking
- Requests of one data class tie when they share a priority and number of sources. The ten-odd organ-level requests in layer 2 tie by construction; ties are broken alphabetically and carry no meaning.
- The ranking favours cheap aggregate tables over expensive new assays. That is a property of the placeholder costs. The table includes the rank with cost ignored so the sensitivity is visible.
- A greedy pick under a budget is listed. It is a demonstration of the mechanics, not a plan.
- Downstream counts reward slots that many others depend on. A slot with no dependents can still matter scientifically; this term is crude.

## 4. What would make it a real design
| gap | what replaces the placeholder |
|---|---|
| no prior | a prior per slot parameter from the PRIOR-stage sources (for example age-specific incidence from registries), so EIG is computed on the actual posterior, not on pseudo-counts |
| one number per class | per-request effective sample from a preflight simulation (`p0-preflight`), including events, not people |
| cost units | real cost or time estimates from the data holder |
| independence | joint design across requests: EIG of a bundle is below the sum when requests inform the same parameter; use a greedy submodular selection on a shared model |
| utility | replace entropy with a decision utility tied to the acceptance rule of each slot (value of information in the decision-theoretic sense) |
| adaptive stages | sequential design: after each dataset, update priors and re-rank (active learning loop) |
| non-Gaussian models | nested Monte Carlo or variational estimators for EIG with survival and multistate models |

## 5. Failure modes to test before relying on it
- Constants drive the order: perturb each class constant by a factor of two and record rank changes.
- EIG on a parameter that is not identifiable from the data class is zero in truth; the heuristic does not know.
- Feasibility counts cohorts in the registry, which says nothing about access (policy: no permission is claimed).
- Priority is owner-set and can dominate.

## 6. Running
```
python3 -P sim/layers_intake_voi.py --selftest
python3 -P sim/layers_intake_voi.py     # reads DATA_REQUESTS.psv and layers/*/manifest.json; writes VOI_RANKING.md
```
