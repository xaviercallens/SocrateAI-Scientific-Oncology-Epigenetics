#!/usr/bin/env python3
"""OrgaGemma v2 metastatic layer: per-primary site profiles, every weight from MSK-MET.

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

v2 replaces the D27 (v1) tropism edges, which dropped sinks and used three hand-set weights with no
cited source. v2 = the full 6-sink MSK-MET profile of each primary, as stored in
results/ext_d30_10organ_adversarial_countertests.json (CT-07). Blood_Marrow is not included (not a
solid-tumour metastasis). v1 is kept, marked superseded, for comparison only.

Tested once, against an independent registry (Riihimaki 2018; pre-registered, commit 13c8eca):
FAIL narrowly (TV gain over the no-model profile +0.112, CI [-0.008, +0.231], 4/5 primaries;
oesophagus loses: MSK-MET's row is esophagogastric). v2 beats v1 on 5/5 primaries. A v3 must not be
tuned on Riihimaki; it needs a fresh independent source.

    python3 -I -B sim/orgagemma_v2.py --selftest
    python3 -I -B sim/orgagemma_v2.py --write results/orgagemma_v2_metastatic_rows.psv
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
SINKS = ["Liver_Met", "Lymph_Node_Met", "Lung_Met", "Bone_Met", "Peritoneum_Met", "Brain_Met"]
FROZEN = os.path.join(RES, "orgagemma_v2_metastatic_rows.psv")
SOURCE = "ext_d30_10organ_adversarial_countertests.json:CT-07:upgraded_d30_10organ_empirical_gbody"


def from_source() -> dict:
    ct = json.load(open(os.path.join(RES, "ext_d30_10organ_adversarial_countertests.json")))
    ct = ct["adversarial_countertests_CT01_to_CT10"]["CT-07"]
    out = {}
    for r in ct["upgraded_d30_10organ_empirical_gbody"]:
        out[r["organ"]] = {"msk_met_cancer_type": r["msk_met_cancer_type"],
                           "n_metastasis": r["n_metastasis"],
                           "profile": [float(r["p_6sinks_conditional"][s]) for s in SINKS]}
    return out


def write(path: str = FROZEN) -> None:
    rows = from_source()
    with open(path, "w") as fh:
        fh.write("primary|msk_met_cancer_type|n_metastasis|" + "|".join(SINKS) +
                 "|provenance|version|data_origin|model_identity\n")
        for p, r in rows.items():
            fh.write("|".join([p, r["msk_met_cancer_type"], str(r["n_metastasis"])] +
                              [f"{x:.4f}" for x in r["profile"]] +
                              ["MSKMET_" + SOURCE, "v2", "real_public_msk_met_2022",
                               "OrgaGemma_v2_MSKMET_full_rows"]) + "\n")


def rows(path: str = FROZEN) -> dict:
    """{primary: np.array over SINKS}, from the frozen PSV."""
    out = {}
    with open(path) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            f = dict(zip(head, line.rstrip("\n").split("|")))
            out[f["primary"]] = np.array([float(f[s]) for s in SINKS])
    return out


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    r = rows()
    ck("10 primaries, Blood_Marrow absent", len(r) == 10 and "Blood_Marrow" not in r)
    ck("every profile sums to 1 (+-0.002)", all(abs(v.sum() - 1) < 2e-3 for v in r.values()),
       {p: v.sum() for p, v in r.items()})
    with open(FROZEN) as fh:
        lines = fh.read().splitlines()[1:]
    ck("every row's provenance is MSK-MET", all("|MSKMET_" in x for x in lines))
    src = from_source()
    ck("frozen file equals its source to 4 decimals",
       all(np.allclose(r[p], src[p]["profile"], atol=6e-5) for p in r))
    # Regression: the pre-registered independent test (13c8eca) from its stored extracted counts.
    sys.path.insert(0, HERE)
    import orgagemma_indep_sites as t
    saved = json.load(open(os.path.join(RES, "orgagemma_indep_sites_20261206.json")))
    redo = t.score(saved["extracted_counts_men_plus_women"])
    m = redo["tv"]["v2_minus_NoModel_LOO_source"]
    ck("regression: v2 vs Riihimaki reproduces 13c8eca (+0.1117, CI [-0.0077, +0.2312])",
       abs(m["mean"] - 0.1117) < 1e-4 and abs(m["ci95"][0] + 0.0077) < 1e-4, m)
    ck("v2 rows here are the arm scored there", all(
        np.allclose(r[p], t.pf.load_rows()[1][p], atol=6e-5) for p in t.pf.OURS))
    print(f"\nORGAGEMMA V2 SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--write"]:
        write(sys.argv[2])
        sys.exit(0)
    print(__doc__)
