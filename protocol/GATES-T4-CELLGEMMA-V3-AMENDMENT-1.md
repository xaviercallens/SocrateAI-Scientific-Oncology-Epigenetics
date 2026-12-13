# GATES-T4-CELLGEMMA-V3, amendment 1: start time only

Committed alone, 2026-12-05 about 18:15 UTC, **before any version-3 model call**
(no output directory exists). Written by a language model (Claude) on the owner's
instruction. Not human-checked.

## Owner's instruction
2026-12-05, after being offered to start at once or at 21:00 UTC:
« verifie gpu libre et lance maintenant ».

Checked at 18:13 UTC: no GPU compute process, 14,909 MiB free, shared lease free.

## The only change
Section 7: this one run may start at once instead of at 21:00 UTC.

## Unchanged
Everything else in `GATES-T4-CELLGEMMA-V3.md`: the draws and seeds (they do not
depend on the clock), 700 new tokens, 250 genes, the 240 threshold, all gates and
the pass rule, the 12,000 MiB cap, the 1,000 MiB floor, the shared lease, the
refusal on another compute process, "a breach means no resume", no new row after
01:30 UTC and a hard stop at 01:45 UTC. The run code and the frozen copy are not
edited; the floor-suspension text inside the code still names the 21:00-04:00
window and is left as it is so that the recorded hashes hold.

## Operational departures already known
- The llama-server on port 8294 was stopped by another session's user at 11:36 UTC.
  Nothing is paused for this run, and it is not restarted afterwards unless the
  owner asks (section 7 says "restored on any exit": nothing of this run's is
  there to restore).
- At the owner's request the two AutoevolveAI GPU cron jobs (02:00, 05:00 UTC)
  are paused.
