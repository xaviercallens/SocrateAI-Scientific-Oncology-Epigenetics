#!/usr/bin/env python3
"""Strict Lean gate for lean/TopoStability.lean (protocol/PREREG-G0.2-lean-gate.md).

    python3 sim/lean_gate.py > results/lean_gate_log.txt

Producer gate : AutoevolveAI anse/formal/lean_runner.py (verify_file) in ENV_A.
Examiner      : direct `lake env lean` in ENV_B, parsed here with separate code.
Nothing is downloaded or built: both environments must already hold a built Mathlib.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lean" / "TopoStability.lean"
ENV_A = Path(os.environ.get("LEAN_ENV_A", "/mnt/data/xdev-cache/lean-env/qfenv"))
ENV_B = Path(os.environ.get("LEAN_ENV_B", "/mnt/data/home/xavkal/lean-builds/anse-formal-lake"))
RUNNER_REPO = Path(os.environ.get("ANSE_REPO", "/home/xavkal/AutoevolveAI"))
WHITELIST = {"propext", "Classical.choice", "Quot.sound"}
TIMEOUT = 1800

POSITIVE = "theorem pc_true (n : Nat) : n + 0 = n := rfl\n#print axioms pc_true\n"
NEGATIVES = {
    "N1 sorry": "theorem nc_sorry : (1 : Nat) = 2 := by sorry\n#print axioms nc_sorry\n",
    "N2 added axiom": "axiom nc_bad : False\ntheorem nc_axiom : (1 : Nat) = 2 := nc_bad.elim\n"
                      "#print axioms nc_axiom\n",
    "N3 no axioms line": "theorem nc_unprinted (n : Nat) : n + 0 = n := rfl\n",
}


def strip_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
    return re.sub(r"--.*", "", text)


def declared(text: str) -> list[str]:
    return re.findall(r"^(?:theorem|lemma)\s+(\S+)", strip_comments(text), flags=re.M)


def printed(text: str) -> list[str]:
    return re.findall(r"^#print axioms\s+(\S+)", strip_comments(text), flags=re.M)


def audit_copy(text: str) -> tuple[str, list[str]]:
    missing = [d for d in declared(text) if d not in printed(text)]
    marker = "end HoloAlg.TDA"
    head, sep, tail = text.rpartition(marker)
    if not sep:
        raise SystemExit("final 'end HoloAlg.TDA' not found")
    extra = "".join(f"#print axioms {m}\n" for m in missing)
    return head + extra + "\n" + sep + tail, missing


def toolchain(env: Path) -> str:
    # Amendment 2026-11-17: ENV_B is a bare .lake with no project files; its pin
    # is the one recorded by its Mathlib package.
    for f in (env / "lean-toolchain", env / ".lake" / "packages" / "mathlib" / "lean-toolchain"):
        if f.is_file():
            return f.read_text().strip()
    raise SystemExit(f"no lean-toolchain found for {env}")


def examiner_cmd_env() -> tuple[list[str], dict[str, str]]:
    """Amendment 2026-11-17: no lakefile in ENV_B, so call `lean` directly with LEAN_PATH."""
    libs = sorted(str(p) for p in (ENV_B / ".lake" / "packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=":".join(libs))
    return ["lean", "+" + toolchain(ENV_B)], env


def run_gate(path: Path) -> tuple[int, list[dict], str, float]:
    """Producer gate: lean_runner CLI. Returns (exit, parsed json, raw, seconds)."""
    t0 = time.time()
    p = subprocess.run(
        [sys.executable, "-m", "anse.formal.lean_runner", str(path), "--formal-dir", str(ENV_A)],
        cwd=RUNNER_REPO, capture_output=True, text=True, timeout=TIMEOUT + 120)
    raw = p.stdout + p.stderr
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError:
        data = []
    return p.returncode, data, raw, time.time() - t0


def run_examiner(path: Path) -> tuple[int, dict[str, list[str]], str, float]:
    """Independent check: compile in ENV_B and parse `#print axioms` output here."""
    t0 = time.time()
    cmd, env = examiner_cmd_env()
    p = subprocess.run(cmd + [str(path)], cwd=path.parent, env=env,
                       capture_output=True, text=True, timeout=TIMEOUT)
    raw = p.stdout + p.stderr
    found: dict[str, list[str]] = {}
    flat = re.sub(r"\s+", " ", raw)
    for m in re.finditer(r"'([^']+)' (depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", flat):
        found[m.group(1)] = [a.strip() for a in (m.group(3) or "").split(",") if a.strip()]
    return p.returncode, found, raw, time.time() - t0


def summarise(data: list[dict]) -> tuple[int, int, list[str]]:
    clean = [d for d in data if d["compiled"] and not d["has_sorry"] and not d["untrusted"]
             and set(d["axioms"]) <= WHITELIST]
    bad = [f'{d["theorem"]}: compiled={d["compiled"]} sorry={d["has_sorry"]} '
           f'untrusted={d["untrusted"]} axioms={d["axioms"]}' for d in data if d not in clean]
    return len(clean), len(data), bad


def main() -> int:
    text = SRC.read_text(encoding="utf-8")
    sha = hashlib.sha256(SRC.read_bytes()).hexdigest()
    decl, prt = declared(text), printed(text)
    print("STRICT LEAN GATE — lean/TopoStability.lean")
    print(f"  sha256 {sha}")
    print(f"  declared theorems {len(decl)} ; with #print axioms as shipped {len(prt)}")
    print(f"  producer env {ENV_A} [{toolchain(ENV_A)}]")
    print(f"  examiner env {ENV_B} [{toolchain(ENV_B)}]")
    runner_rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RUNNER_REPO,
                                capture_output=True, text=True).stdout.strip()
    print(f"  lean_runner from {RUNNER_REPO} @ {runner_rev}\n")

    controls_ok = True
    with tempfile.TemporaryDirectory(dir=os.environ.get("LEAN_GATE_TMP")) as tmp:
        tmpd = Path(tmp)

        f = tmpd / "PositiveControl.lean"
        f.write_text(POSITIVE)
        rc, data, raw, dt = run_gate(f)
        ok = rc == 0
        controls_ok &= ok
        print(f"[{'PASS' if ok else 'FAIL'}] positive control accepted (exit {rc}, {dt:.0f}s)")
        if not ok:
            print(raw[-1500:])

        for name, body in NEGATIVES.items():
            f = tmpd / (re.sub(r"\W", "", name) + ".lean")
            f.write_text(body)
            rc, data, raw, dt = run_gate(f)
            ok = rc != 0
            controls_ok &= ok
            print(f"[{'PASS' if ok else 'FAIL'}] negative control rejected: {name} (exit {rc}, {dt:.0f}s)")

        print("\nFILE AS SHIPPED (byte-identical copy)")
        f = tmpd / "TopoStability.lean"
        f.write_bytes(SRC.read_bytes())
        rc_raw, data_raw, raw_raw, dt = run_gate(f)
        n_clean, n_all, bad = summarise(data_raw)
        print(f"  gate exit {rc_raw} ; {n_clean} of {n_all} theorems clean ({dt:.0f}s)")
        for b in bad:
            print("   -", b)
        if not data_raw:
            print(raw_raw[-3000:])

        print("\nAUDIT COPY (shipped bytes + #print axioms for unprinted theorems)")
        acopy, missing = audit_copy(text)
        print(f"  added prints: {len(missing)} -> {', '.join(missing)}")
        f = tmpd / "TopoStabilityAudit.lean"
        f.write_text(acopy, encoding="utf-8")
        rc_a, data_a, raw_a, dt = run_gate(f)
        n_clean_a, n_all_a, bad_a = summarise(data_a)
        print(f"  producer gate exit {rc_a} ; {n_clean_a} of {n_all_a} theorems clean ({dt:.0f}s)")
        for b in bad_a:
            print("   -", b)
        if not data_a:
            print(raw_a[-3000:])

        print("\nEXAMINER (second environment, separate parser)")
        rc_e, found, raw_e, dt = run_examiner(f)
        has_sorry_warning = "declaration uses 'sorry'" in raw_e or "sorryAx" in raw_e
        e_clean = [d for d in decl if any(k == d or k.endswith("." + d) for k in found)
                   and all(set(v) <= WHITELIST for k, v in found.items()
                           if k == d or k.endswith("." + d))]
        print(f"  lean exit {rc_e} ; sorry seen: {has_sorry_warning} ; "
              f"{len(e_clean)} of {len(decl)} theorems clean ({dt:.0f}s)")
        for d in decl:
            if d not in e_clean:
                print("   - not clean or not printed:", d)
        if rc_e != 0:
            print(raw_e[-3000:])

    prod_ok = rc_a == 0 and n_all_a == len(decl) and n_clean_a == len(decl)
    exam_ok = rc_e == 0 and not has_sorry_warning and len(e_clean) == len(decl)
    dirty = any(d["has_sorry"] or d["untrusted"] for d in data_a)

    print("\nPRE-REGISTERED VERDICT")
    if not controls_ok:
        verdict = "UNINFORMATIVE (a control behaved wrongly)"
    elif not data_a or not any(d["compiled"] for d in data_a):
        verdict = "NOT ESTABLISHED at this pin (the file does not compile in the producer environment)"
    elif dirty:
        verdict = "REFUTED (a theorem depends on sorryAx or a non-whitelisted axiom)"
    elif prod_ok and exam_ok:
        verdict = "ESTABLISHED (all declared theorems clean in producer gate and examiner)"
    elif prod_ok:
        verdict = "UNINFORMATIVE (producer gate clean, examiner fails or disagrees)"
    else:
        verdict = "NOT ESTABLISHED (producer gate not clean on all declared theorems)"
    print(" ", verdict)
    print(f"  As shipped the file audits {len(prt)} of {len(decl)} theorems; README.md says 12.")
    print("  Valid for the Lean/Mathlib pins above only. No human has read the proofs.")
    return 0 if verdict.startswith("ESTABLISHED") else 1


if __name__ == "__main__":
    sys.exit(main())
