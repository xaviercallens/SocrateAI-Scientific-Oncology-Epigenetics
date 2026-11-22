# What was run again, and what came out

Written by a language model; not reviewed by a person.

On 22 November 2026, on the machine that produced the committed logs, three registered
tests were run again by `repro/verify_logs.py` in a throw-away copy of the repository at
commit `HEAD` of that moment, with the same data files. Durations aside, each new log is
identical to the committed one.

| Test | Result |
|---|---|
| E32 (known-answer trial, I-SPY2) | SAME |
| E28 (competition between blood clones) | SAME |
| E29 (switchable CpG sites) | SAME |

Final line of the tool: `REPRODUCTION AGREES`.

What this shows: these three scripts are deterministic on this machine and the committed
logs are what they print. What it does not show: the same on another machine or with other
library versions; anything about the long tests (E24-b, E26, E27 and earlier), which were
not run again; that the analyses are right.

The three runs took longer than the durations given in `repro/commands.psv` (more than ten
minutes in all), because other jobs were using the machine.
