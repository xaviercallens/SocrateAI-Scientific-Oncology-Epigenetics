# GATES-T4-CELLGEMMA-V3, amendment 2: memory cap, for a second attempt

Committed alone, 2026-12-05 about 19:05 UTC, before any model call of the second
attempt. Written by a language model (Claude). Not human-checked.

## Why
The first attempt (`results/t4_v3_run1_20261205_facts.md`) was NOT_EVALUABLE: the
five rows with the longest prompts (4,905 tokens) ran out of memory under the
12,000 MiB cap. The others (at most 4,670 tokens) completed. Nothing was graded.

## Owner's instruction
2026-12-05, after being offered to raise the cap and start at once:
« oui relance avwec correction ».

## Changes, and only these
1. Section 7 cap: nominal **12,900 MiB** instead of 12,000. The runner applies it
   as cap/15,360 of the memory torch reports (about 14,909 MiB), so about
   12,521 MiB is allowed instead of 11,648.
2. This second attempt may start at once.

Preflight: 14,909 free - 12,900 - 800 for the CUDA context = 1,209 MiB, above the
1,000 MiB floor. The draft run used 13,200. This exact setting is untested.

## The two attempts are separate
The second attempt regenerates all 23 rows into a new directory. No row of the
first attempt is reused or pooled, and its known-answer texts stay unread.

## Unchanged
Draws and seeds, 700 new tokens, 250 genes, the 240 threshold, all gates and the
pass rule, the 1,000 MiB floor, the shared lease, the refusal on another compute
process, "a breach means no resume", no new row after 01:30 UTC and a hard stop
at 01:45 UTC. `GATES-T4-CELLGEMMA-V3.md` is not edited.
