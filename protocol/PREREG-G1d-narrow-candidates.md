# Pre-registration — G1d, screening of narrower candidate models

**Registered 2026-11-17, before any of the three texts was opened.** Loop
iteration 11. Written by a language model; not reviewed by a human.

## 1. Owner input recorded

After G1 closed with a negative note, the agent laid out three options and
recommended screening a narrower model first, starting with the TET against
DNMT3 model, with formal certificates of known results as the fallback. The
owner's reply, in full: "continue the loop to reach goal". This is read as
leave to follow the recommendation, not as an explicit choice among the
options; the owner can redirect at any time.

## 2. Candidates, in this order

1. TET against DNMT3 competition with a CpG-density threshold (*Biophys J*
   2026, PMID 41814656).
2. Methylation coupled to nucleosome occupancy (*Phys Rev E* 2016, PMID
   27415308).
3. PRC2 with the me0 to me3 ladder and transcription antagonism (Berry,
   Dean, Howard 2017, *Cell Systems*).

One candidate at a time; the next is opened only if the previous one is not
retained.

## 3. Requirements (from GOAL.md G1), all needed

- R1 the model equations can be read in an open text (journal open access,
  PubMed Central, arXiv or bioRxiv); otherwise **BLOCKED**;
- R2 a deterministic form exists or follows directly as the mean field of
  the stated reactions, with polynomial or rational right-hand side;
- R3 at most about six variables;
- R4 the paper claims bistability or a switch between two states;
- R5 a link to a cancer-relevant enzyme stated by the authors or evident
  from the enzymes named;
- R6 prior art: no proof, closed-form bistability region or rigorous
  enclosure for that model, in the paper itself or in the top 30 of a
  semantic screen run with `sim/lit_screen.py` on the G1c corpus with a
  probe naming that model. If the paper itself derives the bistability
  condition exactly, the candidate is **WITHDRAWN**.

## 4. Verdict table

| Outcome | Verdict |
|---|---|
| R1 fails | BLOCKED; next candidate |
| R2, R3, R4 or R5 fails | NOT SUITABLE, with the failing requirement; next candidate |
| R6 fails | WITHDRAWN; next candidate |
| All hold | **RETAINED (provisional)** as the G2 model; human confirmation owed |
| None of the three retained | fallback: certificate track on the published conditions (Micheelsen 2010, Jost 2014, Movilla Miangolarra and Howard 2024), each described as a certificate of a known result |

Under ambiguity, the reading against our hypothesis. The equations of a
retained model are transcribed into `program/MODEL.md` with their location
in the source, so that a person can check the transcription.

## 5. Limits

The agent reads and transcribes; a transcription error would propagate to
every later step, which is why the human check of `program/MODEL.md` is a
gate before any G3 claim about the published model.
