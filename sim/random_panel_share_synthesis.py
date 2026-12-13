#!/usr/bin/env python3
"""Cross-package synthesis of 'matched random panel share' rows (D226, D235-D245), CPU only.

Written by a language model (Claude), 2026-12-10. Descriptive, post hoc, NOT a registered test.

Reads only the *_summary.psv files already merged in results/. It reads values that the packages themselves
reported; it recomputes nothing from raw data. Share = the stated share of the curated panel's gain that
matched random panels reproduce (matched_null_share_pct or random_share_pct, the cell right after the metric name).

Families (not pooled together):
  A  curated panel vs matched random panels: D226, D235, D236-D245   -> the question asked
  B  geometry nulls (curvature, energy):     D230, D231              -> listed, not pooled
  C  OrgaGemma hypothesis screen:            D228                    -> listed, not pooled
Usage: python3 -I sim/random_panel_share_synthesis.py [--results DIR] [--out-prefix PATH] | --selftest
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
import statistics
import sys
from pathlib import Path

METRIC = re.compile(r"^(matched_null_share_pct(_delta_[a-z0-9_]+)?|random_share_pct)$")
FAMILY = {"d226": "A", "d235": "A", "d230": "B", "d231": "B", "d228": "C"}
for _n in range(236, 246):
    FAMILY[f"d{_n}"] = "A"
SKIP_GROUPS = {"d228"}  # no cohort/test label of the A kind


def parse_file(path: str) -> list[dict]:
    pkg = re.match(r".*/ext_(d\d+)_", path).group(1)
    if pkg not in FAMILY:
        return []
    out = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.reader(fh, delimiter="|"):
            for i, c in enumerate(r):
                if METRIC.match(c) and i + 1 < len(r):
                    try:
                        v = float(r[i + 1])
                    except ValueError:
                        continue
                    label = "|".join(x for x in r[:i] if x not in ("", "false", "true"))[:90]
                    out.append({"pkg": pkg, "family": FAMILY[pkg], "label": label, "metric": c, "share": v})
                    break
    return out


def summarise(vals: list[float]) -> dict:
    n = len(vals)
    if n == 0:
        return {"n": 0}
    s = sorted(vals)
    q = lambda p: s[min(n - 1, int(p * (n - 1) + 0.5))]
    clip = [min(100.0, max(0.0, v)) for v in vals]
    return {
        "n": n,
        "median": statistics.median(vals),
        "q25": q(0.25),
        "q75": q(0.75),
        "frac_ge_50": sum(v >= 50 for v in vals) / n,
        "frac_lt_35": sum(v < 35 for v in vals) / n,
        "frac_outside_0_100": sum(v < 0 or v > 100 for v in vals) / n,
        "median_clipped_0_100": statistics.median(clip),
        "mean_clipped_0_100": sum(clip) / n,
    }


def run(results_dir: str) -> dict:
    rows = []
    for f in sorted(glob.glob(results_dir + "/ext_d*_summary.psv")):
        rows += parse_file(f)
    A = [r for r in rows if r["family"] == "A"]
    pk = {}
    for r in A:
        pk.setdefault(r["pkg"], []).append(r["share"])
    per_pkg = {k: summarise(v) for k, v in sorted(pk.items(), key=lambda kv: int(kv[0][1:]))}
    pkg_medians = [v["median"] for v in per_pkg.values()]
    return {
        "n_rows": {f: sum(r["family"] == f for r in rows) for f in "ABC"},
        "family_A_rows": summarise([r["share"] for r in A]),
        "family_A_per_package": per_pkg,
        "family_A_median_of_package_medians": statistics.median(pkg_medians) if pkg_medians else None,
        "family_A_packages_with_median_ge_50": sum(m >= 50 for m in pkg_medians),
        "family_A_n_packages": len(pkg_medians),
        "rows": rows,
    }


def selftest() -> int:
    ok = []
    v = [10.0, 60.0, 120.0, -20.0]
    s = summarise(v)
    ok.append(s["n"] == 4 and s["frac_ge_50"] == 0.5 and s["frac_outside_0_100"] == 0.5)
    ok.append(abs(s["median_clipped_0_100"] - 35.0) < 1e-9)  # clipped: 10, 60, 100, 0 -> median (10+60)/2
    ok.append(METRIC.match("matched_null_share_pct_delta_within_auroc") is not None)
    ok.append(METRIC.match("flag_matched_null_share_ge_50pct") is None)
    ok.append(summarise([])["n"] == 0)
    print(f"SELF-TEST {sum(ok)}/{len(ok)}")
    return 0 if all(ok) else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=str(Path(__file__).resolve().parent.parent / "results"))
    ap.add_argument("--out-prefix", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    res = run(a.results)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=2))
    if a.out_prefix:
        Path(a.out_prefix + ".json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        with open(a.out_prefix + "_rows.psv", "w", encoding="utf-8") as fh:
            fh.write("family|package|test_label|metric|share_pct\n")
            for r in res["rows"]:
                fh.write(f"{r['family']}|{r['pkg']}|{r['label']}|{r['metric']}|{r['share']:.4f}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
