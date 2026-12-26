#!/usr/bin/env python3
"""Run registered analyses again in a throw-away copy of the repository and compare each new log with the committed one.

    python3 repro/verify_logs.py DATA_ROOT E32 E28        # the tests to run again (names of repro/commands.psv)
    python3 repro/verify_logs.py --selftest

The committed logs are never touched: the copy is made with `git archive` in a temporary directory, and the scripts
write their log inside that copy. Lines that only report a duration are ignored. A difference is not hidden: it is printed.
This is a reproduction by a reader. It is not a second run of a registered test: verdicts stay those of the committed logs.
"""
from __future__ import annotations

import difflib
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMING = re.compile(r"(CPU time|run time|real\s|user\s|sys\s|\b\d+(\.\d+)? ?(s|min)\b\s*$|; \d+ s$)")


def commands(text):
    out = {}
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            fields = line.split("|")
            if len(fields) != 4:
                raise ValueError(f"command table: 4 fields separated by | expected, {len(fields)} found in line {line!r}")
            name, minutes, cmd, log = fields
            out[name] = (minutes, cmd, log)
    return out


def strip(text: str) -> list[str]:
    return [line.rstrip() for line in text.splitlines() if not TIMING.search(line)]


def compare(old: str, new: str) -> list[str]:
    """-> list of differing lines (empty if the two logs agree once durations are set aside)."""
    return [line for line in difflib.unified_diff(strip(old), strip(new), "committed", "reproduced", lineterm="", n=0)
            if line[:1] in "+-" and line[:3] not in ("+++", "---")]


def selftest():
    a = "K1 ok\nvalue 0.937\nCPU time of this run: 113 s\n"
    tests = [("identical logs agree", compare(a, a) == []),
             ("a different duration is ignored", compare(a, a.replace("113 s", "250 s")) == []),
             ("a different number is reported", len(compare(a, a.replace("0.937", "0.938"))) == 2),
             ("a missing line is reported", len(compare(a, "K1 ok\n")) >= 1),
             ("the command table is read", "E32" in commands((ROOT / "repro" / "commands.psv").read_text()))]
    for n, ok in tests:
        print(("[PASS] " if ok else "[FAIL] ") + n)
    print("SELFTEST " + ("PASS" if all(o for _, o in tests) else "FAIL"))
    return 0 if all(o for _, o in tests) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    data, wanted = str(Path(sys.argv[1]).resolve()), sys.argv[2:]
    table = commands((ROOT / "repro" / "commands.psv").read_text())
    bad = 0
    with tempfile.TemporaryDirectory(prefix="elenchus-repro-") as tmp:
        subprocess.run(f"git -C '{ROOT}' archive HEAD | tar -x -C '{tmp}'", shell=True, check=True)
        for name in wanted:
            minutes, cmd, log = table[name]
            new = Path(tmp) / log
            if new.exists():
                new.unlink()                                  # inside the throw-away copy only
            print(f"{name}: running (about {minutes} min) ...", flush=True)
            env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
            r = subprocess.run(cmd.replace("DATA", data), shell=True, cwd=tmp, env=env, capture_output=True, text=True)
            if not new.exists():
                print(f"[FAIL] {name}: no log written (exit {r.returncode}) {r.stderr[-300:]}")
                bad += 1
                continue
            diff = compare((ROOT / log).read_text(errors="replace"), new.read_text(errors="replace"))
            if diff:
                bad += 1
                print(f"[DIFF] {name}: {len(diff)} line(s) differ from the committed log")
                for line in diff[:12]:
                    print("    " + line[:200])
            else:
                print(f"[SAME] {name}: the reproduced log equals the committed one, durations aside")
    print("REPRODUCTION " + ("AGREES" if not bad else f"DIFFERS for {bad} test(s)"))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
