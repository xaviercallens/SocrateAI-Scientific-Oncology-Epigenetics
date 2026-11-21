# Pre-registration — E23, body size and energy in the cell model; the second Betti number of the complex of mutations found together in tumours

**Registered 2026-11-22, before any of the quantities below was
computed.** Loop iteration 48. Written by a language model; not
reviewed by a human.

Request from the owner: use the earlier, validated work of the
programme on genetics, topology and cancer; find new leads on cancer
and energy, on topology with Betti numbers (the second), or geometry.

## 0. What the earlier work imposes, and what has been seen

**Rules inherited from Part I of the programme (persistent homology,
simulation only, a negative result).**

1. A topological number is kept only if it does better than a number
   that uses no topology (the gate that was not cleared).
2. The null arm must be built so that it truly has no effect; a null
   that differs by construction gave 43 % false positives.
3. β₁ was not an index of dysregulation: a random network beat a
   structured one. A Betti number is therefore read against a random
   reference, never alone.

**Rules inherited from the cell model (E17–E22).** The model is held
fixed; a lead is one coefficient on a rate; the bar is corrected for
the number of leads; a result on a factor measured once does not say
on which cell property it acts.

**Seen before this registration.** Survey files: names of columns
only (height, pulse, lactate dehydrogenase, energy intake). Tumour
table (MSK-IMPACT 2017, Zehir et al., Nat Med 2017, pmid 28481359;
cBioPortal datahub, Open Database License; file `data_mutations.txt`
sha256 `2623a33b…11dbbb3e`): 10,945 samples of 10,336 patients, 58
cancer types (16 with at least 200 patients), 78,220 mutation rows,
411 genes, two versions of the panel, and the list of mutation
classes. No count per gene and no co-occurrence was computed.

**Literature (search summaries and abstracts only, tier L).** Taller
people have more cancers, about 10 % more per 10 cm; Nunney (Proc R
Soc B 2018) argues this is what a larger number of cells predicts.
Resting heart rate and serum lactate dehydrogenase (the enzyme of
lactic fermentation, the "Warburg" route of tumours) are each
reported with higher cancer mortality, with mixed results, and a
hidden tumour can itself raise both. No study of the homology of a
complex of co-mutated genes with a null stratified by cancer type was
found in one search (absence not established).

## 1. Part A — size and energy in the cell model (geometry of the body)

**Idea.** In the model the rate of first alterations is r = X/α: it
counts the cells at risk. A body with the same shape and a height
larger by a factor λ has λ³ times more cells. If cancer follows the
number of cells, r should grow as height to a power near 3; the
published 10 % per 10 cm corresponds to a power near 1.7.

**Sample and model.** The E14–E18 sample after the correction of E21
(`ELENCHUS_ZERO_FIX=1`), death from cancer, all waves; the cell model
of E17 fitted on 1999–2004 and held fixed; a level, country of birth
and ethnic group as recorded (they passed in E20 and go with height)
are in both the model without and the model with the lead.

**Four leads**, each one coefficient a on the rate:

| Lead | Variable | Expected |
|---|---|---|
| Height | ln(height / median height of the same sex); a is the power | a > 0 |
| Resting pulse | beats per minute, per standard deviation | a > 0 |
| Lactate dehydrogenase | logarithm, per standard deviation | a > 0 |
| Energy intake | kcal of the recalled day, logarithm, per standard deviation within sex | nothing |

Bar for four leads: likelihood ratio above 6.24 (0.05 / 4, one
coefficient).

- **A1** — height passes the bar with a > 0.
- **A2** — the interval of the power (a ± 1.96 |a| / √(likelihood
  ratio)) overlaps 1 to 3. UNINFORMATIVE if the likelihood ratio is
  under 1.
- **A3** — lactate dehydrogenase passes with a > 0.
- **A4** — resting pulse passes with a > 0.
- **A5** — energy intake of one day does not pass (a prediction of
  nothing: one recalled day is mostly noise).

Read-outs without verdict: hazard ratio per 10 cm at 170 cm,
(180/170)^a; height separately in men and women; pulse and lactate
dehydrogenase with the deaths of the first five years left out (a
hidden tumour acts mostly there) — these two are computed by a level
and the lead on a sample entering five years after the examination.

Limits stated beforehand: height falls with age and across
generations and goes with income; pulse and the enzyme are measured
once; nothing here tells on which cell property a lead acts.

## 2. Part B — the complex of mutations found together (topology, second Betti number)

**Object.** Patients of the tumour table, one sample each (the first
listed). Genes: those of the 341-gene panel, present in both versions.
A gene is mutated in a tumour if it carries at least one mutation of a
class that changes the protein or the TERT promoter (missense,
nonsense, frameshift, splice site, in-frame, start, nonstop, 5′
flank). The **30 genes mutated in the most patients** are the points.
For a threshold k, a set of genes is a face if **at least k patients
carry all of them**. A subset of a face is a face, so this is a
simplicial complex, growing as k falls. Thresholds 3, 5, 10 and 20;
**primary k = 5**.

**Numbers.** β₀, β₁, β₂ over the field with two elements, from faces
up to four genes. β₁ counts loops: for instance three genes found two
by two but never all three. **β₂ counts voids**: for instance four
genes of which every three are found together and never the four — a
combination that tumours avoid although each of its parts is
tolerated. Without topology: the numbers of pairs, triples and
quadruples that are faces.

**Reference with no effect.** 200 random tables in which each tumour
keeps its number of mutated genes and each gene its number of mutated
tumours **within each cancer type** (types under 20 patients pooled),
by pairwise trades between tumours (curveball). A second reference
ignores the cancer type. z = (observed − mean of the random tables) /
their standard deviation.

- **T1** — β₂ at k = 5 differs from the reference stratified by cancer
  type: |z| above 3. (No direction predicted.)
- **T2** — the gate of Part I: |z| of β₂ is larger than the largest
  |z| among the numbers of pairs, triples and quadruples at k = 5.
  **We predict REFUTED**: the counts without topology see the
  departure at least as well.
- **T3** — the cancer type makes much of the structure: for the number
  of pairs at k = 5, |z| against the reference that ignores the type
  is larger than against the stratified one. Predicted CONFIRMED.

Read-outs without verdict: β₀, β₁, β₂ and the counts at the four
thresholds with their z; the number of quadruples whose four triples
are faces and which are not faces ("avoided quadruples") and of
triples whose three pairs are faces and which are not ("avoided
triples"), with their z, and the five avoided quadruples with the
largest support of their weakest triple, named.

Limits stated beforehand: a targeted panel in one hospital; tumours
referred for sequencing, half of them metastases; mutation counts
differ a great deal between tumours; an avoided combination is not
shown to be lethal for the cell — it may only be rare.

## 3. Safeguards

- `--selftest` for each script. Part A: a planted power of 2 on
  simulated heights is recovered and a null factor does not pass.
  Part B: Betti numbers of known shapes (hollow and filled
  tetrahedron, octahedron, circle, two points); a simulated table
  with independent mutations gives |z| under 3; a planted avoided
  quadruple is found. Every printed line comes from a function
  exercised in the self-test.
- K1 (B): the checksum of the mutation table. K2 (A): the base model
  reproduces the corrected run of E21 (g 0.088; observed/expected
  0.937 on 2005–2014).
- One run of each. Logs are not edited. No clinical statement.
- Tier C; the cited literature tier L.
