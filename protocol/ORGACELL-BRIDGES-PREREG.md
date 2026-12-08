# Pre-registration: the specialised bridges on fresh sections of other donors (OrgaCell x CellGemma loop 8)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.
This file is committed alone, before any score is computed on the sections below.

## Why
The owner asked on 2026-12-08 to keep building the bridge from cell-line knockdown signatures to tissue even
though the signal is weak, because CellGemma will improve, and to create three specialised bridges (liver, blood,
T cell). Loop 7 part A found a clear signal on fresh healthy liver from one donor and said the next step was
other patients. Autoresearch round 1 (`results/orgacell_autoresearch1_20261208_facts.md`) kept none of five
changes: the bridges use the starting setting.

**Modest goal:** for each bridge that has fresh tissue, the measured signatures of its own cell line explain
gene variation across the tissue better than gene-relabelled copies, on donors never read. This is the
"ceiling": what a perfect CellGemma would give. Whether the bridge is tissue-matched is read, not assumed.

## Frozen
- Engine `sim/orgacell_tissue_match.py` (sha256 `be259d8c…`), unchanged since loop 4.
- Bridges `sim/orgacell_bridges.py` (sha256 `338c4df6…`), setting = the starting setting (no rank reduction, no
  smoothing, no centring, all genes, all spots).
- Run script `sim/orgacell_bridges_run.py` (sha256 `e4c7623d…`).
- Signatures `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`): measured K562, HepG2 and Jurkat sets, and
  CellGemma's predicted K562 set.

## Tissues, never read
- **T-cell bridge:** healthy thymus, GEO GSE207205, 8 sections (two slides of four).
- **Liver bridge:** liver cancer treated before surgery, seven patients, GEO GSE238264.
- **Blood bridge: not tested.** The only fresh marrow found (GSE271150) has 53 to 552 genes per spot. This is a
  gap, not a result.

Read so far: sizes only (spots, genes per spot). **Quality rule, fixed from the sizes:** a section is used if its
median number of genes per usable spot is at least 500. One liver cancer section (HCC2R, 318) is left out.

## What is tested
- Section pairs: a ring. Section i is fitted, section i + 1 is scored; each section is fitted once and scored
  once. Expected: 8 pairs and 80 cells (thymus), 6 pairs and 60 cells (liver cancer).
- Per pair, the engine's test: 10 top-variance targets of the fitted section, ridge on signature scores, baseline
  of 50 next genes and their neighbour-smoothed values, gain in R² on the scored section.
- Statistic: mean gain over cells against 199 gene-relabelled copies (seeds 20261208 + j);
  p = (1 + copies at or above the real set) / 200.
- **Primary lines, one per bridge:** `jurkat_obs` on thymus; `hepg2_obs` on liver cancer. Threshold
  0.05 / 2 = **0.025**.

## Readings, exactly one per bridge, fixed now
- **"No bridge on this tissue":** the matched measured set has p above 0.025.
- **"Tissue-matched":** p at most 0.025, and the per-cell gain of the matched set minus that of each of the two
  other measured sets has its 95 % bootstrap interval above 0 (10,000 draws, seed 0), for both.
- **"Generic":** p at most 0.025, and the condition above is not met.

## Reported, not gates
- The two other measured sets on each tissue (z, p, gain, lead).
- CellGemma's predicted K562 set on each tissue: z, p, lead, and its share of the measured K562 lead. One
  secondary line per tissue, not corrected.
- Median R² of the baseline; spots and genes per section; the section left out.

## Preflight
Statement in `protocol/AMENDMENTS.md` (2026-12-08, 07:33 UTC): no new simulation; the loop 6 preflight covers this
form (plain baseline, threshold 0.025: 0 of 5 worlds without programme passed, 5 of 5 with a planted programme,
with 20 cells; here 60 and 80). Said there as a departure from "one preflight per test".

## What follows, fixed now
- **Tissue-matched (either bridge):** the first evidence that a bridge is specific to its tissue. It earns one
  replication on yet other donors before any claim, and the matching CellGemma run (Jurkat) is proposed to the
  owner.
- **Generic:** the bridge exists as a ceiling for that tissue, and it is said each time that any measured line
  does as well. The predicted signatures are then judged by their share of the ceiling, not by tissue match.
- **No bridge:** said as such for that tissue. No change of setting is tried on these sections; a new setting
  needs a new autoresearch round on used sections and other fresh sections.
- Part B for the liver bridge (CellGemma's predicted HepG2 signatures, when the GPU run has ended) is read on these
  same sections with the same pairs, as a share of the measured HepG2 lead. It is described here so that it is
  not a new look: one line, `hepg2_cellgemma` plain, beside `hepg2_obs` cut to the same knockdowns; reported,
  not a gate.
- Either way a facts file is written.

## Limits known now
- Thymus: two slides; the number of donors is not checked here, and sections of one slide are not independent.
- Liver cancer after treatment (cabozantinib and nivolumab): necrosis and immune cells; not healthy liver.
  HepG2 is a liver cancer line, so the tissue is arguably the right one, but responders may hold little tumour.
- Jurkat is a leukaemia line; thymus holds developing T cells, not mature ones.
- A pass says that knockdown signatures carry gene programmes that vary across the tissue. It does not say that
  any knockdown happens in the tissue, nor anything clinical.
- The ceiling uses measured signatures. CellGemma has no predicted Jurkat set.

## Order
1. This file is committed alone.
2. One run: `python3 -I -B sim/orgacell_bridges_run.py --run <out dir> 6` at low priority.
3. A facts file whatever the result.
