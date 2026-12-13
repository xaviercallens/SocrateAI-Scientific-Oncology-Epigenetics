#!/usr/bin/env python3
"""Recompute the teacher-forced summary of the 2026-12-04 fidelity comparison
with the fixed shared-support KL, from the two recorded GPU outputs. CPU only,
no model call. Writes a NEW file; the recorded comparison is left unchanged.

Written 2026-12-05 by a language model (Claude). Not human-checked.

    python3 -I -B t4_fidelity_kl_recompute.py REF_16BIT.json TEST_4BIT.json OUT.json
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t4_cellgemma_fidelity as f  # noqa: E402


def main(ref_path, test_path, out_path):
    ref, test = json.load(open(ref_path)), json.load(open(test_path))
    by_id = {r["id"]: r for r in test["rows"]}
    a_all, b_all = [], []
    for a in ref["rows"]:
        b = by_id.get(a["id"])
        if b is None:
            continue
        k = min(a["teacher_forced_positions"], b["teacher_forced_positions"])
        a_all += a["positions"][:k]
        b_all += b["positions"][:k]
    out = {"label": "MODEL PREDICTION; recomputed 2026-12-05 with the fixed KL; "
                    "reported, not a gate; the recorded comparison is unchanged",
           "ref": os.path.basename(ref_path), "test": os.path.basename(test_path),
           "fidelity_script_sha256": f.self_sha256() if hasattr(f, "self_sha256") else None,
           "teacher_forced": f.teacher_forced_summary(a_all, b_all)}
    json.dump(out, open(out_path, "w"), indent=1)
    print(json.dumps(out["teacher_forced"], indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
