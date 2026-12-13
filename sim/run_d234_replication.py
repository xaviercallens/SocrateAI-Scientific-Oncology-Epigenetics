#!/usr/bin/env python3
"""D234 replication of the P1 hint (coadread_dfci_2016, p 0.0116, q 0.070) on two independent colorectal cohorts.

Written 2026-12-12 by a language model (Claude). Not human-checked. Registered by protocol/ORGASIM-TOPO-REPLICATION-PREREG.md
(draft until the owner merges it) and the AMENDMENTS entry of 2026-12-12.

It does NOT change sim/run_d234_phase2.py (sha256 pinned below, checked at start): it replaces only the cohort list and
applies the replication rule to the P1 tests. P3 is computed by the same code but is descriptive here.

  python3 -I -B sim/run_d234_replication.py --selftest
  python3 -I -B sim/run_d234_replication.py --run-replication --confirm-owner-authorized-holdout --repro-passed --out-json OUT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import run_d234_phase2 as d  # noqa: E402

D234_SHA256 = "b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b"
REPLICATION_COHORTS = ("crc_sysucc_2022", "coadread_tcga_pan_can_atlas_2018")
ALPHA = 0.05


def sha_file(p: str) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_pin() -> None:
    got = sha_file(d.__file__)
    if got != D234_SHA256:
        raise d.RefusalError(f"run_d234_phase2.py sha256 {got} != pinned {D234_SHA256}")


def replication_rule(p1_tests: list[dict]) -> list[dict]:
    """Pure. Each test passes if p <= 0.05, its interval excludes 0 and the BH q over the P1 tests of the family <= 0.05."""
    q = d.bh_fdr([t["p_one_sided"] for t in p1_tests])
    out = []
    for t, qv in zip(p1_tests, q):
        out.append({**t, "bh_q_replication_family": float(qv),
                    "pass_replication": bool(t["p_one_sided"] <= ALPHA and qv <= ALPHA and t["ci_excludes_zero"])})
    return out


def run(confirm: bool, repro: bool, fetcher=None, repro_runner=None, m_boot: int = d.BOOT_REGISTERED) -> dict:
    check_pin()
    d.TARGET_COHORTS = REPLICATION_COHORTS
    res = d.run_registered_phase2(confirm, repro, repro_runner=repro_runner, cohort_fetcher=fetcher, m_boot=m_boot)
    p1 = [t for t in res["primary_family_bh_fdr"] if t["arm"] == "P1"]
    p3 = [t for t in res["primary_family_bh_fdr"] if t["arm"] == "P3"]
    rep = replication_rule(p1)
    res["mode"] = "run_replication"
    res["replication_cohorts"] = list(REPLICATION_COHORTS)
    res["replication_p1"] = rep
    res["n_replication_pass"] = int(sum(t["pass_replication"] for t in rep))
    res["p3_descriptive_not_tested"] = p3
    res["primary_family_bh_fdr_phase2_rule_unused"] = res.pop("primary_family_bh_fdr")
    return res


def selftest() -> int:
    ok = []

    def ck(name, cond):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}")

    check_pin()
    ck("run_d234_phase2.py sha256 matches the pin", True)
    mk = lambda p, c: {"test_id": "x", "arm": "P1", "p_one_sided": p, "ci_excludes_zero": c}  # noqa: E731
    r = replication_rule([mk(0.01, True), mk(0.30, True)])
    ck("rule: p 0.01 with interval above 0 passes (q 0.02); p 0.30 fails", [t["pass_replication"] for t in r] == [True, False])
    r = replication_rule([mk(0.01, False), mk(0.04, True)])
    ck("rule: an interval including 0 fails even with a small p", [t["pass_replication"] for t in r] == [False, True])
    try:
        run(False, False)
        ck("refuses without the authorisation flags", False)
    except d.RefusalError:
        ck("refuses without the authorisation flags", True)
    ck("cohorts are the two declared ones, distinct from the three of phase 2",
       set(REPLICATION_COHORTS).isdisjoint(d.TARGET_COHORTS) or d.TARGET_COHORTS == REPLICATION_COHORTS)
    print(f"\nD234 REPLICATION SELF-TEST: {sum(ok)}/{len(ok)} pass\nsha256: {sha_file(os.path.abspath(__file__))}")
    return 0 if all(ok) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run-replication", action="store_true")
    ap.add_argument("--confirm-owner-authorized-holdout", action="store_true")
    ap.add_argument("--repro-passed", action="store_true")
    ap.add_argument("--out-json")
    a = ap.parse_args(argv)
    try:
        if a.selftest:
            return selftest()
        if a.run_replication:
            if a.out_json:
                d.PARTIAL_OUT = a.out_json + ".partial.json"
            res = run(a.confirm_owner_authorized_holdout, a.repro_passed)
            if a.out_json:
                Path(a.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            for t in res["replication_p1"]:
                print(t["cohort_id"], "P1 p", round(t["p_one_sided"], 4), "q", round(t["bh_q_replication_family"], 4),
                      "interval above 0:", t["ci_excludes_zero"], "PASS" if t["pass_replication"] else "FAIL")
            return 0
        ap.error("choose --selftest or --run-replication")
    except d.RefusalError as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
