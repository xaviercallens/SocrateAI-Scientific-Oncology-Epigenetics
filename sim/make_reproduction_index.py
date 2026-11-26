#!/usr/bin/env python3
"""Builds docs/REPRODUCTION-INDEX.md from program/CLAIMS.psv and the verdict table of program/GOAL.md.

    python3 sim/make_reproduction_index.py            # writes docs/REPRODUCTION-INDEX.md
    python3 sim/make_reproduction_index.py --selftest

Only the tables are generated; the framing text is the TEMPLATE below (written by hand). Every row comes from the ledger, so the index cannot
claim a test the ledger does not hold.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "REPRODUCTION-INDEX.md"


def claims():
    rows = []
    for line in (ROOT / "program" / "CLAIMS.psv").read_text().splitlines():
        if not line or line.startswith("#") or line.startswith("id|"):
            continue
        f = line.split("|")
        if len(f) >= 8:
            rows.append(f)
    return rows


def short(text, n=230):
    t = re.sub(r"\s+", " ", text).strip()
    return (t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " ...").replace("|", "/")


def verdict_lines():
    return [l for l in (ROOT / "program" / "GOAL.md").read_text().splitlines() if l.startswith("| E")]


TEMPLATE_HEAD = (ROOT / "docs" / "REPRODUCTION-INDEX.head.md")


def build():
    head = TEMPLATE_HEAD.read_text()
    rows = claims()
    out = [head, "\n## 4. Index of every ledger claim: log and command\n",
           "Tier: A kernel-checked, C computed once by a script and audited by language-model agents, L cited, X unverified. `human` is `none` unless a named reviewer is recorded.\n",
           "| id | tier | claim (shortened) | evidence log | command |", "|---|---|---|---|---|"]
    for f in rows:
        out.append(f"| {f[0]} | {f[1]} | {short(f[2])} | `{f[3]}` | `{short(f[4], 120)}` |")
    out += ["\n## 5. Verdict table of the pre-registered tests (from `program/GOAL.md`)\n", "| test | result |", "|---|---|"]
    out += [l for l in verdict_lines()]
    out.append("\n" + (ROOT / "docs" / "REPRODUCTION-INDEX.tail.md").read_text())
    return "\n".join(out) + "\n"


def selftest():
    n = len(claims())
    ok = [n >= 90, all(f[0] and f[3] for f in claims()), len(verdict_lines()) > 20, short("a|b " * 200).count("|") == 0]
    print("PASS" if all(ok) else f"FAIL {ok}")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    OUT.write_text(build())
    print(f"wrote {OUT} ({len(claims())} claims, {len(verdict_lines())} verdict lines)")
