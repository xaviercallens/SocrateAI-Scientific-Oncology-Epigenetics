#!/usr/bin/env python3
"""G2.2 — true error of the fast solver against the validated enclosure
(protocol/PREREG-G2.2-G2.3-enclosure.md).

    python3 sim/solver_error.py > results/solver_error_log.txt

Reads results/enclosure_T_*.json (exact rationals) and
results/cvode_methylation.csv (floats printed with 17 digits, read back
exactly). Exact rational arithmetic; floats only for printing.
"""
from __future__ import annotations

import csv
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# |du/dt| <= (k3 + c) + (k1 + a), |dm/dt| <= (k2 + b) + (k4 + d) on the simplex
W = json.loads((ROOT / "data" / "witness.json").read_text())["constants"]
FMAX = max(int(W["k3"]) + int(W["c"]) + int(W["k1"]) + int(W["a"]),
           int(W["k2"]) + int(W["b"]) + int(W["k4"]) + int(W["d"]))


def main() -> int:
    enc = {}
    for name in ("T_lo", "T_hi"):
        d = json.loads((ROOT / "results" / f"enclosure_{name}.json").read_text())
        if not d["valid"]:
            print(f"BLOCKED: enclosure {name} is not valid")
            return 1
        enc[name] = [[Fr(x) for x in o] for o in d["outputs"]]
    rows = list(csv.DictReader((ROOT / "results" / "cvode_methylation.csv").open()))
    print("G2.2 — TRUE ERROR OF CVODE (Rust port, rusty-SUNDIALS @ 122b6e8) AGAINST THE ENCLOSURE")
    print(f"  {len(rows)} solver outputs ; atol = rtol/1000 ; bound used for the time rounding: |dx/dt| <= {FMAX}")
    print("  ratio = true error / (rtol*|y| + atol), given as a rigorous bracket [low, high]\n")
    print("trajectory  rtol   species  largest ratio [low, high]   at t      steps  rhs evals")
    worst_all = Fr(0)
    for name in ("T_lo", "T_hi"):
        for rtol_s in ("1e-4", "1e-6", "1e-8"):
            rtol = Fr(rtol_s)
            atol = rtol / 1000
            sel = [r for r in rows if r["trajectory"] == name and Fr(r["rtol"]) == rtol]
            best = {}
            for r in sel:
                t = Fr(float(r["t"]))
                o = min(enc[name], key=lambda e: abs(e[0] - t))
                slack = FMAX * abs(o[0] - t)
                u, m = Fr(float(r["u"])), Fr(float(r["m"]))
                vals = {"u": (u, o[1], o[3]), "m": (m, o[2], o[4]), "h": (1 - u - m, 1 - o[1] - o[2], o[5])}
                for sp, (cv, c, w) in vals.items():
                    w = w + (slack if sp != "h" else 2 * slack)
                    dist = abs(cv - c)
                    lo = max(Fr(0), dist - w) / (rtol * (abs(c) + w) + atol)
                    hi = (dist + w) / (rtol * max(Fr(0), abs(c) - w) + atol)
                    if sp not in best or hi > best[sp][1]:
                        best[sp] = (lo, hi, o[0])
            for sp in ("u", "m", "h"):
                lo, hi, t = best[sp]
                worst_all = max(worst_all, hi)
                print(f"{name:10s}  {rtol_s:5s}  {sp:7s}  [{float(lo):10.4f}, {float(hi):10.4f}]         "
                      f"{float(t):.3f}   {sel[-1]['steps']:>5s}  {sel[-1]['rhs_evals']:>6s}")
    print(f"\n  largest ratio over all cases (upper end of its bracket): {float(worst_all):.3f}")
    print(f"  exceeds 1: {worst_all > 1} ; exceeds 10: {worst_all > 10}")
    print("  The system is at most mildly stiff at these constants; this is not a stiff test.")
    print("  The enclosure rests on a lemma used in prose, not proved in Lean. Tier C.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
