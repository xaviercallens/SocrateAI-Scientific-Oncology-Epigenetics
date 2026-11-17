#!/usr/bin/env python3
"""Gate for the claim ledger (program/CLAIMS.psv).

Usage:
    python3 sim/check_ledger.py              # check the ledger, exit 1 on any fault
    python3 sim/check_ledger.py --selftest   # controls: a good ledger passes,
                                             # each broken ledger is rejected

Rules enforced:
  R1  tier is one of A, C, L, X and the id starts with the tier letter
  R2  ids are unique
  R3  A and C rows name an evidence file that exists
  R4  C rows carry a command that regenerates the evidence
  R5  A rows have axioms = yes (strict Lean gate passed) and no `sorry`
      keyword outside comments in the evidence file
  R6  human is "none" or "<name> <YYYY-MM-DD>"
  R7  no claim text says "formally verified" below tier A
"""
from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "program" / "CLAIMS.psv"
FIELDS = ["id", "tier", "claim", "evidence", "command", "axioms", "human", "note"]
HUMAN_RE = re.compile(r"^(none|.+ \d{4}-\d{2}-\d{2})$")


def strip_lean_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
    return re.sub(r"--.*", "", text)


def check(ledger: Path, root: Path) -> list[str]:
    faults: list[str] = []
    seen: set[str] = set()
    rows = [ln for ln in ledger.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]
    if not rows or rows[0].split("|") != FIELDS:
        return [f"header must be {'|'.join(FIELDS)}"]
    for ln in rows[1:]:
        parts = ln.split("|")
        if len(parts) != len(FIELDS):
            faults.append(f"wrong field count ({len(parts)}): {ln[:60]}")
            continue
        r = dict(zip(FIELDS, parts))
        rid = r["id"]
        if r["tier"] not in {"A", "C", "L", "X"} or not rid.startswith(r["tier"]):
            faults.append(f"{rid}: R1 bad tier or id prefix")
        if rid in seen:
            faults.append(f"{rid}: R2 duplicate id")
        seen.add(rid)
        ev = root / r["evidence"] if r["evidence"] != "na" else None
        if r["tier"] in {"A", "C"} and (ev is None or not ev.is_file()):
            faults.append(f"{rid}: R3 evidence file missing")
        if r["tier"] == "C" and r["command"] == "na":
            faults.append(f"{rid}: R4 no regenerating command")
        if r["tier"] == "A":
            if r["axioms"] != "yes":
                faults.append(f"{rid}: R5 tier A without axiom audit")
            if ev is not None and ev.is_file() and re.search(
                    r"\b(sorry|admit)\b", strip_lean_comments(ev.read_text(encoding="utf-8"))):
                faults.append(f"{rid}: R5 evidence contains sorry/admit")
        if not HUMAN_RE.match(r["human"]):
            faults.append(f"{rid}: R6 human field malformed")
        if r["tier"] != "A" and "formally verified" in r["claim"].lower():
            faults.append(f"{rid}: R7 'formally verified' below tier A")
    return faults


def selftest() -> int:
    head = "|".join(FIELDS)
    good = "C-1|C|sum is right|ev.txt|python3 x.py|na|none|ok"
    broken = {
        "R1 bad tier": "Z-1|Z|c|na|na|na|none|n",
        "R2 duplicate": good + "\n" + good,
        "R3 missing evidence": "C-1|C|c|absent.txt|python3 x.py|na|none|n",
        "R4 no command": "C-1|C|c|ev.txt|na|na|none|n",
        "R5 no axiom audit": "A-1|A|c|ok.lean|na|no|none|n",
        "R5 sorry in proof": "A-1|A|c|bad.lean|na|yes|none|n",
        "R6 fake human": "C-1|C|c|ev.txt|python3 x.py|na|reviewed|n",
        "R7 overclaim": "X-1|X|formally verified result|na|na|na|none|n",
    }
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "ev.txt").write_text("log\n")
        (root / "ok.lean").write_text("-- no sorry here\ntheorem t : 1 = 1 := rfl\n")
        (root / "bad.lean").write_text("theorem t : 1 = 2 := by sorry\n")
        led = root / "l.psv"

        led.write_text(head + "\n" + good + "\nA-1|A|c|ok.lean|na|yes|A. Reader 2026-11-17|n\n")
        got = check(led, root)
        print(f"[{'PASS' if not got else 'FAIL'}] positive control: valid ledger accepted {got}")
        failures += bool(got)

        for name, body in broken.items():
            led.write_text(head + "\n" + body + "\n")
            got = check(led, root)
            print(f"[{'PASS' if got else 'FAIL'}] negative control rejected: {name}")
            failures += not got
    print("SELFTEST", "OK" if failures == 0 else f"FAILED ({failures})")
    return 1 if failures else 0


def main() -> int:
    if "--selftest" in sys.argv[1:]:
        return selftest()
    faults = check(LEDGER, ROOT)
    for f in faults:
        print("FAULT", f)
    rows = [ln.split("|")[1] for ln in LEDGER.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")][1:]
    print("ledger rows:", {t: rows.count(t) for t in "ACLX"})
    print("VERDICT:", "REJECTED" if faults else "ACCEPTED")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
