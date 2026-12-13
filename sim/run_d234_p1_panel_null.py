#!/usr/bin/env python3
"""Matched-random-panel null of the D234 P1 difference (curvature minus betweenness), on the two replication cohorts.

Written 2026-12-12 by a language model (Claude). Not human-checked. Rule: protocol/ORGASIM-TOPO-P1-PANEL-NULL-PREREG.md
(draft until the owner merges it) and the AMENDMENTS entry of 2026-12-12. It imports sim/run_d234_phase2.py UNCHANGED
(sha256 pinned below) and calls its own functions; nothing of the phase-2 rules changes.

For each cohort: the registered P1 difference on the curated top-30 panel (selected on half A), then the same P1 difference
on B frequency-matched random 30-gene panels (the phase-2 sampler, disjoint from the curated panel); empirical one-sided
p = (1 + #null >= observed) / (B + 1). Descriptive: it qualifies the reading of the replication, it does not undo it.

  python3 -I -B sim/run_d234_p1_panel_null.py --selftest
  python3 -I -B sim/run_d234_p1_panel_null.py --run --out-json OUT.json [--b 200]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import run_d234_phase2 as d  # noqa: E402

D234_SHA256 = "b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b"
COHORTS = ("crc_sysucc_2022", "coadread_tcga_pan_can_atlas_2018")
B_DEFAULT = 200
SEED = 20261212


def sha_file(p: str) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_pin() -> None:
    if sha_file(d.__file__) != D234_SHA256:
        raise d.RefusalError("run_d234_phase2.py differs from the pinned sha256")


def empirical_p(obs: float, null: np.ndarray) -> float:
    """Pure. One-sided: share of nulls at least as large as the observed difference, with the +1 correction."""
    null = np.asarray(null, dtype=float)
    return float((1 + (null >= obs).sum()) / (len(null) + 1))


def p1_diff(M: np.ndarray, cols: list[int], names: list[str], pids: list[str]) -> float:
    r = d._eval_p1_registered_cohort(M[:, cols].astype(np.float64), pids, [names[j] for j in cols],
                                     seed=1, m_boot=20, b_null=2)
    return float(r["obs_drop_diff_orc_minus_eb"])


def run_cohort(sid: str, b: int, fetcher=None, log=print) -> dict:
    c = (fetcher or d._fetch_cbioportal_cohort)(sid)
    M, names, pids = c["M_full"], c["all_genes"], c["patient_ids"]
    half_a, _ = d.split_half_indices(pids)
    panel = d._select_top30_panel_on_half_a(M, names, half_a, k_genes=30)
    obs = p1_diff(M, panel, names, pids)
    freqs = M[half_a].mean(axis=0)
    pset = set(panel)
    donors = [j for j in range(len(names)) if j not in pset and freqs[j] > 0.0]
    rng = np.random.default_rng(SEED + sum(map(ord, sid)))
    null = []
    t0 = time.time()
    for i in range(b):
        pick = d._sample_ll16_matched_panel(freqs, panel, donors, rng)
        null.append(p1_diff(M, pick, names, pids))
        if (i + 1) % 20 == 0:
            log(f"[null] {sid}: {i + 1}/{b} panels, {time.time() - t0:.0f}s", flush=True)
    null = np.array(null)
    return {"cohort_id": sid, "n_patients": len(pids), "b": b, "observed_p1_difference": obs,
            "null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)), "null_max": float(null.max()),
            "share_of_null_above_observed": float((null >= obs).mean()), "empirical_p_one_sided": empirical_p(obs, null),
            "panel_genes": [names[j] for j in panel], "null_values": [float(x) for x in null]}


def selftest() -> int:
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    check_pin()
    ck("run_d234_phase2.py sha256 matches the pin", True)
    ck("empirical p: observed above all 199 nulls gives 1/200", abs(empirical_p(1.0, np.zeros(199)) - 0.005) < 1e-12)
    ck("empirical p: observed below all nulls gives 1.0", empirical_p(-1.0, np.zeros(199)) == 1.0)
    ck("empirical p: a tie counts as at least as large", abs(empirical_p(0.0, np.zeros(9)) - 1.0) < 1e-12)
    rng = np.random.default_rng(0)
    M = (rng.random((120, 60)) < np.linspace(0.4, 0.02, 60)).astype(float)
    names = [f"G{i}" for i in range(60)]
    pids = [f"P{i:03d}" for i in range(120)]
    fake = {"M_full": M, "all_genes": names, "patient_ids": pids}
    a = run_cohort("synthetic", 2, fetcher=lambda s: fake, log=lambda *x, **k: None)
    b2 = run_cohort("synthetic", 2, fetcher=lambda s: fake, log=lambda *x, **k: None)
    ck("a synthetic cohort runs and is deterministic (observed and null values repeat)",
       a["observed_p1_difference"] == b2["observed_p1_difference"] and a["null_values"] == b2["null_values"])
    ck("two random panels were scored", len(a["null_values"]) == 2)
    print(f"\nD234 P1 PANEL-NULL SELF-TEST: {sum(ok)}/{len(ok)} pass\nsha256: {sha_file(os.path.abspath(__file__))}")
    return 0 if all(ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--out-json")
    ap.add_argument("--b", type=int, default=B_DEFAULT)
    a = ap.parse_args(argv)
    try:
        if a.selftest:
            return selftest()
        if a.run:
            check_pin()
            res = {"mode": "p1_panel_null", "b": a.b, "cohorts": {}}
            for sid in COHORTS:
                res["cohorts"][sid] = run_cohort(sid, a.b)
                if a.out_json:
                    Path(a.out_json + ".partial.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
                c = res["cohorts"][sid]
                print(sid, "observed", round(c["observed_p1_difference"], 4), "null mean", round(c["null_mean"], 4),
                      "p", round(c["empirical_p_one_sided"], 4), flush=True)
            if a.out_json:
                Path(a.out_json).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
            return 0
        ap.error("choose --selftest or --run")
    except d.RefusalError as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
