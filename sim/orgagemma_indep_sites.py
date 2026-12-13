#!/usr/bin/env python3
"""Score OrgaGemma's metastatic-site rows against Riihimaki et al. 2018 (Cancer Med, CC BY 4.0),
as pre-registered in protocol/ORGAGEMMA-INDEPENDENT-SITES-PREREG.md.

Written 2026-12-06 by a language model (Claude). Not human-checked. Committed before the source's
numbers were read (its table structure was inspected with every digit masked).

Clarification fixed with this code, from the masked structure only: the rows "Total" (an aggregate)
and "Other" (a residual mix of primaries) are not primaries and are left out of the no-model
leave-one-out profile; a sensitivity analysis includes "Other". Colon <- "Colorectum" (no separate
colon row).

    python3 -I -B sim/orgagemma_indep_sites.py --selftest
    python3 -I -B sim/orgagemma_indep_sites.py --run SOURCE.xml OUT.json
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_indep_preflight as pf  # noqa: E402

S = pf.S  # Liver_Met, Lymph_Node_Met, Lung_Met, Bone_Met, Peritoneum_Met, Brain_Met
SITE_SRC = {"Liver_Met": "Liver", "Lung_Met": "Lung", "Bone_Met": "Bone",
            "Peritoneum_Met": "Peritoneum", "Brain_Met": "Nervous system"}
PRIMARY_SRC = {"Pancreas": "Pancreas", "Colon": "Colorectum", "Lung": "Lung", "Liver": "Liver",
               "Esophagus": "Esophagus"}
NOT_PRIMARY = ("Total", "Other")
SELF = {"Liver": "Liver_Met", "Lung": "Lung_Met"}
BOOT, SEED = 10_000, 0


def num(x: str) -> int:
    x = re.sub(r"[\s  ,]", "", x)
    return int(x) if x.isdigit() else 0


def parse(xml_path: str) -> dict:
    """{primary: {site: patients}}, men (Table 2) + women (Table 3) summed."""
    root = ET.parse(xml_path).getroot()
    out: dict = {}
    used = 0
    for tw in root.iter("table-wrap"):
        label = (tw.findtext("label") or "").strip()
        if label not in ("Table 2", "Table 3"):
            continue
        used += 1
        rows = [[("".join(c.itertext())).strip() for c in tr if c.tag in ("td", "th")]
                for tr in tw.iter("tr")]
        sites = rows[1][1:]  # after "Any metastasis"
        for r in rows[3:]:
            name = r[0]
            for j, site in enumerate(sites):
                out.setdefault(name, {}).setdefault(site, 0)
                out[name][site] += num(r[2 + 2 * j])
    if used != 2:
        raise SystemExit(f"expected Tables 2 and 3, found {used}")
    return out


def lung_plus_pleura(src: dict) -> dict:
    return {p: {**v, "Lung": v.get("Lung", 0) + v.get("Pleura", 0)} for p, v in src.items()}


def profile(counts: dict) -> np.ndarray:
    """6-vector over S; Lymph_Node_Met is 0 (not in the source, always dropped)."""
    return np.array([counts.get(SITE_SRC[s], 0) if s in SITE_SRC else 0 for s in S], float)


def keep(p):
    return [i for i, s in enumerate(S) if s != "Lymph_Node_Met" and s != SELF.get(p)]


def norm(v):
    v = np.asarray(v, float)
    return v / v.sum() if v.sum() > 0 else v


def tv(a, b):
    return 0.5 * float(np.abs(norm(a) - norm(b)).sum())


def boot_ci(d, seed=SEED, n=BOOT):
    d = np.asarray(d, float)
    rng = np.random.default_rng(seed)
    m = d[rng.integers(0, len(d), size=(n, len(d)))].mean(1)
    return [float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))]


def compare(arm_a: dict, arm_b: dict, src: dict, metric: str) -> dict:
    d = []
    for p in pf.OURS:
        k = keep(p)
        t = src[p][k]
        if metric == "tv":
            d.append(tv(arm_b[p][k], t) - tv(arm_a[p][k], t))  # >0: arm_a closer
        else:
            d.append(pf.spearman(arm_a[p][k], t) - pf.spearman(arm_b[p][k], t))
    return {"per_primary": dict(zip(pf.OURS, [round(x, 4) for x in d])), "mean": float(np.mean(d)),
            "ci95": boot_ci(d), "n_positive": int(sum(x > 0 for x in d)), "n": len(d)}


def score(raw: dict, include_other_in_loo=False) -> dict:
    src_all = {name: profile(c) for name, c in raw.items() if name != "Total"}
    pool = [n for n in src_all if include_other_in_loo or n not in NOT_PRIMARY]
    src = {p: src_all[PRIMARY_SRC[p]] for p in pf.OURS}
    loo = {p: np.mean([norm(src_all[n]) for n in pool if n != PRIMARY_SRC[p]], axis=0)
           for p in pf.OURS}
    og1, msk, pooled = pf.load_rows()
    v2 = {p: msk[p].copy() for p in pf.OURS}
    pooled_arm = {p: pooled.copy() for p in pf.OURS}
    out = {"n_primaries_in_loo_pool": len(pool), "loo_pool": pool}
    for metric in ("tv", "spearman"):
        out[metric] = {
            "v2_minus_NoModel_LOO_source": compare(v2, loo, src, metric),
            "v2_minus_NoModel_MSKMET_pooled": compare(v2, pooled_arm, src, metric),
            "v1_minus_NoModel_LOO_source": compare(og1, loo, src, metric),
            "v1_minus_v2": compare(og1, v2, src, metric),
        }
    out["source_profiles_kept_sinks"] = {
        p: {S[i]: round(float(norm(src[p][keep(p)])[j]), 4) for j, i in enumerate(keep(p))}
        for p in pf.OURS}
    out["source_patients_per_primary_kept_sinks"] = {p: int(src[p][keep(p)].sum()) for p in pf.OURS}
    return out


def run(xml_path: str, out_path: str) -> dict:
    raw = parse(xml_path)
    res = {"label": "OrgaGemma metastatic-site rows vs Riihimaki 2018 (independent registry); "
                    "pre-registered; research only",
           "gate_file": "protocol/ORGAGEMMA-INDEPENDENT-SITES-PREREG.md",
           "source": {"doi": "10.1002/cam4.1697", "pmcid": "PMC6246954", "licence": "CC BY 4.0",
                      "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6246954/fullTextXML",
                      "md5": hashlib.md5(open(xml_path, "rb").read()).hexdigest()},
           "extracted_counts_men_plus_women": raw,
           "primary": score(raw),
           "sensitivity_lung_plus_pleura": score(lung_plus_pleura(raw)),
           "sensitivity_other_in_loo": score(raw, include_other_in_loo=True)}
    p = res["primary"]["tv"]["v2_minus_NoModel_LOO_source"]
    res["verdict_v2"] = "PASS" if p["ci95"][0] > 0 else "FAIL"
    json.dump(res, open(out_path, "w"), indent=1, ensure_ascii=False)
    return res


SITES_T2 = ["Lung", "Pleura", "Other respiratory", "Peritoneum", "Liver", "Other G-I", "Urinary",
            "Skin", "Nervous system", "Bone", "Adrenal gland", "Other"]


def _mock_xml(path, tables):
    def table(label, rows, sites):
        head = "".join(f"<th>{s}</th>" for s in ["Any metastasis"] + sites)
        sub = "<th>N</th>" + "<th>N</th><th>%</th>" * len(sites)
        body = ""
        for name, counts in rows:
            cells = "".join(f"<td>{c:,}</td><td>1</td>".replace(",", " ") for c in counts)
            body += f"<tr><td>{name}</td><td>{sum(counts)}</td>{cells}</tr>"
        return (f"<table-wrap><label>{label}</label><table><tr><th>Primary</th><th>Loc</th></tr>"
                f"<tr>{head}</tr><tr>{sub}</tr>{body}</table></table-wrap>")
    xml = "<article>" + "".join(table(l, r, SITES_T2) for l, r in tables) + "</article>"
    open(path, "w").write(xml)


def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {info if not cond else ''}")

    og1, msk, pooled = pf.load_rows()
    # Synthetic source whose 5 primaries equal the MSK-MET rows (scaled to counts), plus
    # other primaries sharing one flat profile: v2 must win, and counts must parse.
    def counts_from(vec, n=5000):
        c = dict.fromkeys(SITES_T2, 0)
        for s, src_site in SITE_SRC.items():
            c[src_site] = int(round(vec[S.index(s)] * n))
        c["Pleura"] = 7
        return [c[s] for s in SITES_T2]

    rows = [("Total", [1] * 12)] + [(PRIMARY_SRC[p], counts_from(msk[p])) for p in pf.OURS] + \
           [(f"Other{i}", counts_from(pooled * 0 + 1 / 6)) for i in range(3)] + [("Other", [999] * 12)]
    with tempfile.TemporaryDirectory() as d:
        x = os.path.join(d, "m.xml")
        _mock_xml(x, [("Table 2", rows), ("Table 3", rows), ("Table 1", [("X", [5] * 12)])])
        raw = parse(x)
        ck("men + women summed; non-breaking thousands separator parsed",
           raw["Pancreas"]["Liver"] == 2 * int(round(msk["Pancreas"][0] * 5000)))
        ck("Table 1 ignored", "X" not in raw)
        r = score(raw)
        ck("Total and Other left out of the LOO pool", "Total" not in r["loo_pool"]
           and "Other" not in r["loo_pool"] and "Other0" in r["loo_pool"])
        v = r["tv"]["v2_minus_NoModel_LOO_source"]
        ck("v2 equal to the source beats the no-model LOO, CI above 0", v["ci95"][0] > 0, f"{v}")
        ck("own-organ sink dropped (liver primary has 4 sinks)",
           len(r["source_profiles_kept_sinks"]["Liver"]) == 4
           and "Liver_Met" not in r["source_profiles_kept_sinks"]["Liver"])
        ck("lymph node never scored", all("Lymph_Node_Met" not in v
                                          for v in r["source_profiles_kept_sinks"].values()))
        ck("lung + pleura sensitivity adds pleura", lung_plus_pleura(raw)["Colorectum"]["Lung"]
           == raw["Colorectum"]["Lung"] + 14)
        r2 = score(raw, include_other_in_loo=True)
        ck("sensitivity includes Other in the pool", "Other" in r2["loo_pool"])
    ck("TV of a profile with itself is 0", tv([1, 2, 3], [2, 4, 6]) == 0)
    ck("bootstrap CI of all-positive d is above 0", boot_ci([.1, .2, .15, .3, .05])[0] > 0)
    print(f"\nINDEPENDENT-SITES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["--run"]:
        r = run(sys.argv[2], sys.argv[3])
        print(json.dumps({k: r[k] for k in ("verdict_v2",)}, indent=1))
        sys.exit(0)
    print(__doc__)
