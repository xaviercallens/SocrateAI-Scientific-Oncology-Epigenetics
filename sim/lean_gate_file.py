#!/usr/bin/env python3
"""Strict Lean gate for any single file (generic form of sim/lean_gate.py).

    LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages \\
        python3 sim/lean_gate_file.py lean/ToySwitch.lean name1 name2 ...

Controls (1 positive, 3 negative), producer gate (AutoevolveAI lean_runner),
examiner (direct `lean` in a second environment, separate parser), and a check
that every theorem name given on the command line is present and clean in both.
Nothing is downloaded or built.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lean_gate as g  # noqa: E402  (constants, controls, runners)


def main() -> int:
    src = Path(sys.argv[1]).resolve()
    required = sys.argv[2:]
    text = src.read_text(encoding="utf-8")
    print(f"STRICT LEAN GATE (generic) — {src.relative_to(g.ROOT)}")
    print(f"  sha256 {hashlib.sha256(src.read_bytes()).hexdigest()}")
    imps = re.findall(r"^import\s+(\S+)", g.strip_comments(text), flags=re.M)
    print(f"  imports ({len(imps)}): {', '.join(imps)} ; blanket 'import Mathlib': {'Mathlib' in imps}")
    print(f"  producer env {g.ENV_A} [{g.toolchain(g.ENV_A)}]")
    print(f"  examiner env {g.ENV_B} [{g.toolchain(g.ENV_B)}]")
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=g.RUNNER_REPO,
                         capture_output=True, text=True).stdout.strip()
    print(f"  lean_runner from {g.RUNNER_REPO} @ {rev}")
    print(f"  required theorems ({len(required)}): {', '.join(required)}\n")

    controls_ok = True
    with tempfile.TemporaryDirectory() as tmp:
        tmpd = Path(tmp)
        f = tmpd / "PositiveControl.lean"
        f.write_text(g.POSITIVE)
        rc, _, raw, dt = g.run_gate(f)
        controls_ok &= rc == 0
        print(f"[{'PASS' if rc == 0 else 'FAIL'}] positive control accepted (exit {rc}, {dt:.0f}s)")
        for name, body in g.NEGATIVES.items():
            f = tmpd / (re.sub(r"\W", "", name) + ".lean")
            f.write_text(body)
            rc, _, _, dt = g.run_gate(f)
            controls_ok &= rc != 0
            print(f"[{'PASS' if rc != 0 else 'FAIL'}] negative control rejected: {name} (exit {rc}, {dt:.0f}s)")

        f = tmpd / src.name
        f.write_bytes(src.read_bytes())
        print("\nPRODUCER GATE (byte-identical copy)")
        rc_p, data, raw_p, dt = g.run_gate(f)
        n_clean, n_all, bad = g.summarise(data)
        print(f"  gate exit {rc_p} ; {n_clean} of {n_all} theorems clean ({dt:.0f}s)")
        for b in bad:
            print("   -", b)
        if not data:
            print(raw_p[-3000:])
        clean_p = {d["theorem"].split(".")[-1] for d in data
                   if d["compiled"] and not d["has_sorry"] and not d["untrusted"]
                   and set(d["axioms"]) <= g.WHITELIST}

        print("\nEXAMINER (second environment, separate parser)")
        rc_e, found, raw_e, dt = g.run_examiner(f)
        sorry_seen = "declaration uses 'sorry'" in raw_e or "sorryAx" in raw_e
        clean_e = {k.split(".")[-1] for k, v in found.items() if set(v) <= g.WHITELIST}
        print(f"  lean exit {rc_e} ; sorry seen: {sorry_seen} ; {len(clean_e)} theorems printed clean ({dt:.0f}s)")
        if rc_e != 0:
            print(raw_e[-3000:])

    miss_p = [r for r in required if r not in clean_p]
    miss_e = [r for r in required if r not in clean_e]
    print(f"\n  required but not clean in producer gate: {miss_p}")
    print(f"  required but not clean in examiner: {miss_e}")
    prod_ok = rc_p == 0 and not miss_p and n_clean == n_all
    exam_ok = rc_e == 0 and not sorry_seen and not miss_e

    print("\nPRE-REGISTERED VERDICT")
    if not controls_ok:
        verdict = "UNINFORMATIVE (a control behaved wrongly)"
    elif not prod_ok:
        verdict = "NOT ESTABLISHED (a required theorem is missing, does not compile, or is not clean)"
    elif not exam_ok:
        verdict = "UNINFORMATIVE (producer gate clean, examiner fails or disagrees)"
    else:
        verdict = "ESTABLISHED (all required theorems clean in producer gate and examiner)"
    print(" ", verdict)
    print("  Valid for the Lean/Mathlib pins above only. No human has read the proofs.")
    return 0 if verdict.startswith("ESTABLISHED") else 1


if __name__ == "__main__":
    sys.exit(main())
