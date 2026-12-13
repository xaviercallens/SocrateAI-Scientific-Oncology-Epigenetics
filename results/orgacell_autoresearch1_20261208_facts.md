# Bridge autoresearch, round 1: five hypotheses tried one at a time, none kept; the starting setting stays (EXPLORATORY, not a test)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

- Rule fixed before the first experiment: `protocol/AMENDMENTS.md`, 2026-12-08, 05:38 UTC (`0d67b44`). Code
  `sim/orgacell_autoresearch.py` (sha256 `defdab81…`). Run once, 06:15 to 07:20 UTC, 6 processes at low priority.
- Files: `orgacell_autoresearch1_20261208.json` (every experiment), `_ledger.tsv`, `_log.txt`.
- Mode: one fixed measure, one change at a time, keep or discard by a rule written before, every experiment
  logged (after Karpathy's "autoresearch"). Sections already read: healthy bone marrow (3 sections) and liver
  metastasis (2 sections). **Nothing here is a test.**
- Measure: mean z over two tissues and three measured signature sets (K562, HepG2, Jurkat), 99 relabelled copies,
  seed 20261208. Keep a change if mean z rises by at least 1.0 and the mean gain does not fall by more than 0.0005.

## Ledger
| experiment | change | mean z | mean gain | mean lead | decision |
|---|---|---|---|---|---|
| E0 | starting setting | 1.29 | +0.0665 | +0.0087 | start |
| H1 | signatures reduced to 10 components | 2.20 | +0.0265 | +0.0066 | discard (z +0.90, under 1.0; gain falls by 0.040) |
| H2 | neighbour-smoothed scores added | 1.46 | +0.0630 | +0.0077 | discard |
| H3 | signatures centred across knockdowns | 1.63 | +0.0690 | +0.0096 | discard (z +0.33) |
| H4 | 30 strongest genes per knockdown | 0.89 | +0.0336 | +0.0058 | discard |
| H5 | half of the spots, those richest in the matched cell type | 0.48 | +0.0268 | +0.0014 | discard |

**Final setting: the starting one.** No hypothesis was kept, so no second variant and no combination was run.
`sim/orgacell_bridges.py` keeps `SETTING` = the starting setting, now frozen for the registered tests.

## Per tissue, starting setting (z against 99 relabelled copies)
| tissue | K562 measured | HepG2 measured | Jurkat measured | K562 predicted by CellGemma |
|---|---|---|---|---|
| healthy bone marrow | −0.95 | +1.33 | +1.20 | −1.49 |
| liver metastasis | +3.22 | +1.78 | +1.19 | +1.28 |

- Share of the ceiling reached by CellGemma's K562 signatures in liver metastasis: 27 % (lead 0.0072 against
  0.0266 for the measured K562 signatures). In healthy marrow the measured K562 signatures carry no lead, so no
  share can be given.

## What it says (exploratory)
- **No easy improvement among the five.** The instrument is not much better after any single change.
- **H1 is the one worth a second look.** Reducing the signatures to 10 components gives the highest and most
  even z in liver metastasis (K562 2.9, HepG2 5.5, Jurkat 3.1) and brings healthy marrow from negative to slightly
  positive, but it divides the raw gain by more than two. The rule discards it: the gain matters as much as z.
- **H3 (centring) is harmless and slightly positive** (z +0.33, gain +0.003), far below the bar.
- **The blood bridge has no signal on these marrow sections** for its own line (K562 z −0.95); the other two lines
  do a little better there. This agrees with the earlier loops: the signal is generic, not tissue-matched.
- H4 and H5 lose: fewer genes or fewer spots cost more than they bring.

## Limits
- 99 copies per experiment: a z near 1 or 2 is itself uncertain by a few tenths. Differences under about 0.5 are
  noise. Only H1's difference (+0.90) is near the bar.
- Two tissues, five sections, all already read; the mean mixes a tissue with signal and one without.
- One change at a time: interactions between hypotheses were not explored, by design, since none was kept.
