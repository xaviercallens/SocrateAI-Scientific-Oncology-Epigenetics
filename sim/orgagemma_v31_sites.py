#!/usr/bin/env python3
"""OrgaGemma v3.1 (v3 rows + one calibration step per source) against US SEER data at diagnosis.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Rules: protocol/ORGAGEMMA-V31-SEER-PREREG.md. v3.1 = the frozen v3 rows; in a source, the level of
each site is learnt on the OTHER primaries of that source (leave one primary out), exactly as the
no-model profile is. The model then brings only what is specific to a primary.

Source: Hudock NL, et al. Commun Med 2023;3:76, doi:10.1038/s43856-023-00304-x, PMC10224927, CC BY 4.0,
Supplementary Data 3 (SEER 9 registries, diagnoses 2010-2018, ages 0-84, metastasis at diagnosis).
Sheets "Lung Met", "Liver Met", "Brain Met", "Bone Met". In each sheet a block per primary: a label
in column A, a row of ages, a row of headers (Rate, SE, Lower CI, Upper CI, Count, Pop per age), then
one row per year. Count of patients with the metastasis = sum of the "Count" cells of the block.
This parser was written from that layout only (a screening agent reported no site value) and tested
on a mock file; it was committed before the real file was downloaded.

    python3 -I -B sim/orgagemma_v31_sites.py --selftest
    python3 -I -B sim/orgagemma_v31_sites.py --run SUPPL3.xlsx results/orgagemma_v31_seer_20261208.json
"""
from __future__ import annotations

import json
import os
import re
import sys
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402
import orgagemma_v3_preflight as pf  # noqa: E402
import orgagemma_v3_sites as vs  # noqa: E402

SITES = ["Liver_Met", "Lung_Met", "Bone_Met", "Brain_Met"]
SHEET = {"Liver_Met": "Liver Met", "Lung_Met": "Lung Met", "Bone_Met": "Bone Met", "Brain_Met": "Brain Met"}
SEER_LABEL = {"Oesophagus": "Esophagus", "Stomach": "Stomach", "Colorectum": "Colon and Rectum",
              "Liver": "Liver and Intrahepatic Bile Duct", "Pancreas": "Pancreas", "Lung": "Lung and Bronchus",
              "Skin_melanoma": "Melanoma of the Skin", "Breast": "Breast", "Corpus_uteri": "Corpus Uteri",
              "Ovary": "Ovary", "Prostate": "Prostate", "Bladder": "Urinary Bladder", "Kidney": "Kidney and Renal Pelvis"}
MIN_RECORDS = 100       # source records over the kept sites, per primary
MIN_PRIMARIES = 10      # fewer testable primaries: no verdict (the preflight covers 13 and 10)
EPS = 1e-3              # added to shares before a ratio
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
P_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"
YEAR = re.compile(r"^(19|20)\d\d(\.0)?$")


# ---------- reading a workbook with several sheets, standard library only ----------
def col_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n


def read_workbook(path):
    """{sheet name: {(row, column number): text}}; numbers come back as text."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            for si in vs._xml(zf, "xl/sharedStrings.xml").iter(vs.NS + "si"):
                runs = si.findall(vs.NS + "t") + [t for r in si.findall(vs.NS + "r") for t in r.findall(vs.NS + "t")]
                shared.append("".join(t.text or "" for t in runs))
        rel = {r.get("Id"): r.get("Target") for r in vs._xml(zf, "xl/_rels/workbook.xml.rels").iter(P_NS + "Relationship")}
        out = {}
        for sh in vs._xml(zf, "xl/workbook.xml").iter(vs.NS + "sheet"):
            target = rel[sh.get(R_NS + "id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            cells = {}
            for c in vs._xml(zf, target).iter(vs.NS + "c"):
                m = re.fullmatch(r"([A-Z]+)(\d+)", c.get("r", ""))
                if not m:
                    continue
                t, v = c.get("t"), c.find(vs.NS + "v")
                if t == "s" and v is not None:
                    val = shared[int(v.text)]
                elif t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(vs.NS + "t"))
                else:
                    val = v.text if v is not None else ""
                cells[(int(m.group(2)), col_index(m.group(1)))] = val
            out[sh.get("name")] = cells
    return out


def parse_sheet(cells):
    """{primary label: {"count": patients with the metastasis, "years": n, "count_cells": n}}.
    A block = a label in column A, two rows below it a header row that holds "Count" cells, then
    year rows. Any "Count" cell of a year row that is not a whole number stops the run."""
    rows = sorted({r for (r, _) in cells})
    out = {}
    for r in rows:
        label = (cells.get((r, 1)) or "").strip()
        head = {c: (cells.get((r + 2, c)) or "").strip() for (rr, c) in cells if rr == r + 2}
        ccols = sorted(c for c, h in head.items() if h == "Count")
        if not label or YEAR.match(label) or not ccols:
            continue
        total, years, k = 0, 0, r + 3
        while YEAR.match((cells.get((k, 1)) or "").strip()):
            for c in ccols:
                txt = (cells.get((k, c)) or "").strip()
                if not re.fullmatch(r"\d+(\.0+)?", txt):
                    raise SystemExit(f"row {k}, column {c}: count cell is not a whole number")
                total += int(float(txt))
            years += 1
            k += 1
        if years == 0:
            raise SystemExit(f"block '{label}' at row {r} has no year row")
        if label in out:
            raise SystemExit(f"primary '{label}' appears twice in a sheet")
        out[label] = {"count": total, "years": years, "count_cells": len(ccols)}
    return out


def parse(path):
    wb = read_workbook(path)
    missing = [s for s in SHEET.values() if s not in wb]
    if missing:
        raise SystemExit(f"sheets not found: {missing}; present: {list(wb)}")
    return {site: parse_sheet(wb[sheet]) for site, sheet in SHEET.items()}


# ---------- scoring ----------
def keep(p, sites=SITES):
    return [i for i, s in enumerate(sites) if v3.OWN.get(p) != s]


def calibrate(model, source, prim, sites=SITES):
    """Calibrated rows (primaries x sites, 0 at the own organ, not normalised) and the factors.
    Factor of site i for primary p = geometric mean, over the OTHER primaries q that keep site i, of
    (source share of q at i + EPS) / (model share of q at i + EPS); shares are over q's kept sites."""
    M = np.array([[v3.OWN.get(p) != s for s in sites] for p in prim])
    raw = np.array([np.asarray(model[p], float) for p in prim])
    src = np.array([np.asarray(source[p], float) for p in prim])
    sm = raw * M
    sm = sm / sm.sum(1, keepdims=True)
    ss = src * M
    ss = ss / ss.sum(1, keepdims=True)
    L = np.log((ss + EPS) / (sm + EPS)) * M
    others = M.sum(0)[None, :] - M                    # how many other primaries keep the site
    F = np.exp((L.sum(0)[None, :] - L) / np.maximum(others, 1))
    return raw * F * M, F, M


def flat_model(model, prim):
    """A row with no primary-specific information: the mean of the model's rows, the same for all."""
    row = np.mean([pf.norm(np.asarray(model[p], float)) for p in prim], axis=0)
    return {p: row for p in prim}


def gains(model, source, prim, sites=SITES):
    """model, source: {primary: vector over sites}. Per primary, total-variation gains over the kept sites:
    plain        no-model profile (mean of the other primaries' source rows) against the v3 row;
    cal          no-model profile against the calibrated v3 row (verdict, first condition);
    cal_vs_flat  the calibrated common row against the calibrated v3 row (verdict, second condition);
    dist         distance between the calibrated v3 row and the source row; fac: the factors used."""
    pred, F, M = calibrate(model, source, prim, sites)
    flat, _, _ = calibrate(flat_model(model, prim), source, prim, sites)
    src = np.array([np.asarray(source[p], float) for p in prim])
    raw = np.array([np.asarray(model[p], float) for p in prim])
    out = {k: [] for k in ("plain", "cal", "cal_vs_flat", "dist")}
    fac = {}
    for j, p in enumerate(prim):
        k = np.flatnonzero(M[j])
        P = src[:, k] / src[:, k].sum(1, keepdims=True)
        loo = (P.sum(0) - P[j]) / (len(prim) - 1)
        s = src[j, k]
        d = pf.tv(pred[j, k], s)
        out["plain"].append(pf.tv(loo, s) - pf.tv(raw[j, k], s))
        out["cal"].append(pf.tv(loo, s) - d)
        out["cal_vs_flat"].append(pf.tv(flat[j, k], s) - d)
        out["dist"].append(d)
        fac[p] = {sites[i]: round(float(F[j, i]), 3) for i in k}
    res = {k: np.array(v) for k, v in out.items()}
    res["fac"] = fac
    return res


def model_vectors(sites=SITES):
    """v3 patient counts over the sites, plus the pooled colorectum row (colon + rectum)."""
    counts = {}
    with open(v3.FROZEN) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            counts[d["primary"]] = np.array([float(d[f"n_{s}"]) for s in sites])
    counts["Colorectum"] = counts["Colon"] + counts["Rectum"]
    return counts


def tested(parsed, model):
    out, why = [], {}
    for p, label in SEER_LABEL.items():
        if p not in model:
            why[p] = "no v3 row"
        elif any(label not in parsed[s] for s in SITES):
            why[p] = "source block absent in: " + ", ".join(SHEET[s] for s in SITES if label not in parsed[s])
        elif sum(parsed[SITES[i]][label]["count"] for i in keep(p)) < MIN_RECORDS:
            why[p] = "fewer than %d source records" % MIN_RECORDS
        else:
            out.append(p)
    return out, why


def verdict_of(g, prim):
    """PASS only if both 95 % intervals are above 0: against the no-model profile, and against the
    same calibration applied to a row that is the same for every primary."""
    v1, v2 = vs.summary(g["cal"], prim), vs.summary(g["cal_vs_flat"], prim)
    return v1, v2, ("PASS" if v1["ci95"][0] > 0 and v2["ci95"][0] > 0 else "FAIL")


def score(parsed, model):
    prim, why = tested(parsed, model)
    if len(prim) < MIN_PRIMARIES:
        raise SystemExit(f"only {len(prim)} primaries can be tested; at least {MIN_PRIMARIES} are needed for a verdict: {why}")
    src = {p: np.array([parsed[s][SEER_LABEL[p]]["count"] for s in SITES], float) for p in prim}
    g = gains(model, src, prim)
    v1, v2, verdict = verdict_of(g, prim)
    return {"tested_primaries": prim, "not_tested": why, "verdict_arm": v1, "verdict_arm_against_calibrated_common_row": v2,
            "verdict": verdict,
            "reported": {"v3_plain_minus_no_model": vs.summary(g["plain"], prim),
                         "calibrated_minus_plain": vs.summary(g["cal"] - g["plain"], prim),
                         "mean_distance_calibrated_row_to_source": float(g["dist"].mean())},
            "site_factors": g["fac"],
            "source_records_kept_sites": {p: int(src[p][keep(p)].sum()) for p in prim},
            "source_profiles_kept_sites": {p: {SITES[i]: round(float(pf.norm(src[p][keep(p)])[j]), 4)
                                               for j, i in enumerate(keep(p))} for p in prim},
            "model_profiles_kept_sites": {p: {SITES[i]: round(float(pf.norm(model[p][keep(p)])[j]), 4)
                                              for j, i in enumerate(keep(p))} for p in prim}}


def run(xlsx, out_path):
    parsed = parse(xlsx)
    res = score(parsed, model_vectors())
    blocks = {s: {lab: d for lab, d in parsed[s].items()} for s in SITES}
    out = {"label": "OrgaGemma v3.1 (v3 rows + leave-one-primary-out site calibration) against SEER at diagnosis "
                    "(Hudock 2023); pre-registered; written by a language model, not human-checked",
           "gate_file": "protocol/ORGAGEMMA-V31-SEER-PREREG.md",
           "source": {"citation": "Hudock NL, et al. Commun Med 2023;3:76", "doi": "10.1038/s43856-023-00304-x",
                      "licence": "CC BY 4.0", "file_sha256": v3.sha256(xlsx),
                      "parse_checks": {SHEET[s]: {"blocks": len(blocks[s]),
                                                  "years": sorted({d["years"] for d in blocks[s].values()}),
                                                  "count_cells_per_year": sorted({d["count_cells"] for d in blocks[s].values()})}
                                       for s in SITES}},
           "extracted_counts": {SHEET[s]: {lab: d["count"] for lab, d in blocks[s].items()} for s in SITES}, **res}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    v, w = res["verdict_arm"], res["verdict_arm_against_calibrated_common_row"]
    print("tested primaries", len(res["tested_primaries"]), "| against no-model: mean gain %+.4f CI [%+.4f, %+.4f], positive %d/%d"
          % (v["mean"], v["ci95"][0], v["ci95"][1], v["n_positive"], v["n"]),
          "| against calibrated common row: %+.4f CI [%+.4f, %+.4f], positive %d/%d | %s"
          % (w["mean"], w["ci95"][0], w["ci95"][1], w["n_positive"], w["n"], res["verdict"]))
    return 0


# ---------- self-test on a mock workbook ----------
def mock_workbook(path, sheets):
    """sheets: {sheet name: [(label, [[counts per age] per year])]}; layout as described for the source."""
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'

    def cell(r, c, text, num=False):
        ref = f"{vs._col(c - 1)}{r}"
        return f'<c r="{ref}"><v>{text}</v></c>' if num else f'<c r="{ref}" t="inlineStr"><is><t>{text}</t></is></c>'

    with zipfile.ZipFile(path, "w") as zf:
        wb, rels = [], []
        for i, (name, blocks) in enumerate(sheets.items(), 1):
            rows, r = [f'<row r="1">{cell(1, 1, "SEER mock")}</row>'], 3
            for label, years in blocks:
                n_age = len(years[0])
                rows.append(f'<row r="{r}">{cell(r, 1, label)}</row>')
                rows.append(f'<row r="{r + 1}">' + "".join(cell(r + 1, 2 + 6 * a, "%02d years" % a) for a in range(n_age)) + "</row>")
                rows.append(f'<row r="{r + 2}">' + "".join(cell(r + 2, 2 + 6 * a + j, h) for a in range(n_age)
                                                           for j, h in enumerate(["Rate", "SE", "Lower CI", "Upper CI", "Count", "Pop"])) + "</row>")
                for y, counts in enumerate(years):
                    k = r + 3 + y
                    cs = [cell(k, 1, str(2010 + y))]
                    for a, n in enumerate(counts):
                        cs += [cell(k, 2 + 6 * a, "0.5", True), cell(k, 3 + 6 * a, "~"), cell(k, 4 + 6 * a, "0.1", True),
                               cell(k, 5 + 6 * a, "0.9", True),
                               cell(k, 6 + 6 * a, n, isinstance(n, int)), cell(k, 7 + 6 * a, "100000", True)]
                    rows.append(f'<row r="{k}">' + "".join(cs) + "</row>")
                r += 3 + len(years) + 6
            zf.writestr(f"xl/worksheets/sheet{i}.xml", f"<worksheet {ns}><sheetData>" + "".join(rows) + "</sheetData></worksheet>")
            wb.append(f'<sheet name="{name}" sheetId="{i}" r:id="rId{i}"/>')
            rels.append(f'<Relationship Id="rId{i}" Type="t" Target="worksheets/sheet{i}.xml"/>')
        zf.writestr("xl/workbook.xml", f'<workbook {ns} xmlns:r="{R_NS[1:-1]}"><sheets>' + "".join(wb) + "</sheets></workbook>")
        zf.writestr("xl/_rels/workbook.xml.rels", f'<Relationships xmlns="{P_NS[1:-1]}">' + "".join(rels) + "</Relationships>")


def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    prim = list(SEER_LABEL)[:10]
    model = {p: rng.dirichlet(np.ones(4) * 3) * 1000 for p in prim}
    lev = np.array([1.3, 2.0, 0.7, 0.4])
    want = {p: np.round(model[p] * lev).astype(int) for p in prim}

    def blocks(site_i, bad=None):
        out = [("All Sites", [[5, 5, 5], [5, 5, 5]])]
        for p in prim:
            n = int(want[p][site_i])
            years = [[n // 4, n // 4, n // 4], [n - 3 * (n // 4), 0, 0]]
            if bad == p:
                years[0][1] = "^"
            out.append((SEER_LABEL[p], years))
        return out

    with tempfile.TemporaryDirectory() as d:
        p1 = os.path.join(d, "m.xlsx")
        mock_workbook(p1, {"Info": [], **{SHEET[s]: blocks(i) for i, s in enumerate(SITES)}})
        parsed = parse(p1)
        ck("the mock workbook is read: four sheets, a block per primary, counts summed over ages and years",
           all(len(parsed[s]) == 11 for s in SITES) and parsed["Liver_Met"]["Esophagus"]["count"] == want["Oesophagus"][0]
           and parsed["Brain_Met"]["All Sites"] == {"count": 30, "years": 2, "count_cells": 3}
           and all(parsed[s][SEER_LABEL[q]]["count"] == want[q][i] for i, s in enumerate(SITES) for q in prim), parsed["Liver_Met"])
        tp, why = tested(parsed, model)
        ck("tested primaries: a v3 row and a block in each of the four sheets",
           tp == prim and why[list(SEER_LABEL)[10]] == "no v3 row", (tp, why))
        res = score(parsed, model)
        ck("a source that is the model with its own site levels: the calibrated row passes both conditions",
           res["verdict"] == "PASS" and res["verdict_arm"]["n_positive"] == 10
           and res["verdict_arm_against_calibrated_common_row"]["ci95"][0] > 0
           and res["reported"]["calibrated_minus_plain"]["mean"] > 0.02
           and res["reported"]["mean_distance_calibrated_row_to_source"] < 0.03, res["verdict_arm"])
        fl = score(parsed, flat_model(model, prim))
        ck("a model with one common row for every primary cannot pass: its gain against itself is exactly 0",
           fl["verdict"] == "FAIL" and abs(fl["verdict_arm_against_calibrated_common_row"]["mean"]) < 1e-12, fl["verdict_arm"])
        ck("own organ dropped for liver and lung; no lymph node, no peritoneum",
           "Liver_Met" not in res["source_profiles_kept_sites"]["Liver"] and "Lung_Met" not in res["source_profiles_kept_sites"]["Lung"]
           and set(res["source_profiles_kept_sites"]["Breast"]) == set(SITES))
        swapped = {q: model[prim[(i + 4) % len(prim)]] for i, q in enumerate(prim)}
        ck("rows that belong to other primaries fail even with calibration", score(parsed, swapped)["verdict"] == "FAIL")
        p2 = os.path.join(d, "bad.xlsx")
        mock_workbook(p2, {SHEET[s]: blocks(i, bad="Stomach" if i == 2 else None) for i, s in enumerate(SITES)})
        try:
            parse(p2)
            stopped = False
        except SystemExit:
            stopped = True
        ck("a count cell that is not a whole number stops the run", stopped)
        p3 = os.path.join(d, "nosheet.xlsx")
        mock_workbook(p3, {SHEET[s]: blocks(i) for i, s in enumerate(SITES) if s != "Bone_Met"})
        try:
            parse(p3)
            stopped = False
        except SystemExit:
            stopped = True
        ck("a missing sheet stops the run", stopped)
    import orgagemma_v3_calibrated as vc
    five = pf.TESTED
    m5 = {q: rng.dirichlet(np.ones(5) * 3) * 1000 for q in prim}
    s5 = {q: m5[q] * np.array([1.2, 1.5, 0.8, 0.8, 0.4]) * np.exp(0.2 * rng.normal(size=5)) for q in prim}
    a = gains(m5, s5, prim, five)
    b = vc.calibrated_gains(m5, s5, prim)
    ck("the scoring is the one explored on the two used sources (same gains with the five-site list)",
       np.allclose(a["plain"], b[0]) and np.allclose(a["cal"], b[1]))
    if os.path.exists(v3.FROZEN):
        mv = model_vectors()
        ck("model vectors: every tested primary has a frozen v3 row; colorectum is colon plus rectum",
           all(q in mv for q in SEER_LABEL) and np.allclose(mv["Colorectum"], mv["Colon"] + mv["Rectum"]), [q for q in SEER_LABEL if q not in mv])
    print(f"\nORGAGEMMA V31 SITES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], sys.argv[i + 2]))
    print(__doc__)
