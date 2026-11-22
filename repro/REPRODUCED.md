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

## The data manifest

`repro/manifest.psv` lists 331 files (2.77 GB; 234 distinct contents). On 22 November 2026
`python3 repro/fetch.py DATA --check-only` found all of them on the author's machine with
the registered size and sha256 (`repro/check_only.txt`, last line `MANIFEST OK`).

The addresses were **reconstructed** afterwards: the repository kept no log of the original
downloads. For 30 files the address is confirmed by a checksum from the server or a second
download; for 301 it is confirmed only by the server announcing the same size, so the proof
is the sha256 that `fetch.py` computes after you download. One file (HGNC) is a moving
release and will stop matching. How each address was checked: `repro/url_status.tsv`.
