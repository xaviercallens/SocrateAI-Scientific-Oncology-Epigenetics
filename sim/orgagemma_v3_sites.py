#!/usr/bin/env python3
"""OrgaGemma v3 rows against a fresh independent source: Hara et al. 2025, Japanese autopsy registry.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Rules: protocol/ORGAGEMMA-V3-SITES-PREREG.md. This parser was written from the layout of the
supplementary spreadsheet only (reported by a screening agent that printed no site value) and
tested on a mock file; it was committed before the real file was downloaded.

Source: Hara A, et al. Oncology 2025;103:655-666, doi:10.1159/000542684, PMC12324694, CC BY-NC 4.0.
Spreadsheet: row 2 = headers (A primary, B ICD-10, C autopsies, then 48 organ columns "m_..."),
rows 3.. = primaries; organ cells are text "count (percent%), [frequency]". A metastatic organ is
"an invasion or distant metastasis"; there is no lymph-node column.

    python3 -I -B sim/orgagemma_v3_sites.py --selftest
    python3 -I -B sim/orgagemma_v3_sites.py --run SUPPL1.xlsx results/orgagemma_v3_sites_20261208.json
"""
from __future__ import annotations

import json
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402
import orgagemma_v3_preflight as pf  # noqa: E402

SOURCE_COL = {"Liver_Met": "m_Liver", "Lung_Met": "m_Trachea.Bronchus.Lungs", "Bone_Met": "m_Bone.Bone_marrow",
              "Peritoneum_Met": "m_Peritoneum.mesentery", "Brain_Met": "m_Brain_N"}
EXTRA_COL = {"Pleura_Met": "m_Pleura", "Adrenal_Met": "m_Adrenal_gland"}        # sensitivity only
SOURCE_ROWS = {   # v3 primary -> ICD-10 codes (column B, exact text) of the source rows that are summed
    "Oesophagus": ["C15"], "Stomach": ["C16"],
    "Colon": ["C18.0", "C18.2", "C18.4", "C18.6", "C18.7", "C18.8"],          # without the appendix (C18.1)
    "Rectum": ["C19_C20"], "Liver": ["C22"], "Gallbladder": ["C23"], "Pancreas": ["C25"], "Lung": ["C34"],
    "Mesothelioma": ["C45"], "Breast": ["C50"], "Corpus_uteri": ["C54"], "Ovary": ["C56"], "Prostate": ["C61"],
    "Testis": ["C62"], "Kidney": ["C64"], "Bladder": ["C67"], "Thyroid": ["C73"],
}
V2_NAME = {"Oesophagus": "Esophagus", "Colon": "Colon", "Lung": "Lung", "Liver": "Liver", "Pancreas": "Pancreas",
           "Breast": "Breast", "Prostate": "Prostate", "Ovary": "Ovary_HGSOC", "Corpus_uteri": "Endometrium"}
MIN_AUTOPSIES = 300
BOOT, SEED = 10000, 0
CELL = re.compile(r"^(\d+) \((\d+\.\d)%\), \[(\d+\.\d\d)\]$")
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


# ---------- reading the spreadsheet with the standard library ----------
def _xml(zf, name):
    raw = zf.read(name)
    if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
        raise SystemExit(f"{name}: document type declarations are refused")
    return ET.fromstring(raw)


def read_sheet(path):
    """{(row number, column letters): text} of the first worksheet. Numbers come back as text."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            for si in _xml(zf, "xl/sharedStrings.xml").iter(NS + "si"):
                runs = si.findall(NS + "t") + [t for r in si.findall(NS + "r") for t in r.findall(NS + "t")]
                shared.append("".join(t.text or "" for t in runs))      # phonetic runs (rPh) are left out
        sheets = sorted(n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))
        if len(sheets) != 1:
            raise SystemExit(f"expected one worksheet, found {len(sheets)}")
        out = {}
        for c in _xml(zf, sheets[0]).iter(NS + "c"):
            m = re.fullmatch(r"([A-Z]+)(\d+)", c.get("r", ""))
            if not m:
                continue
            t, v = c.get("t"), c.find(NS + "v")
            if t == "s" and v is not None:
                val = shared[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter(NS + "t"))
            else:
                val = v.text if v is not None else ""
            out[(int(m.group(2)), m.group(1))] = val
    return out


def parse(path):
    """Counts per source row. Returns {icd10: {"label", "autopsies", "counts": {header: count}}}, parse checks."""
    cells = read_sheet(path)
    head = {col: (txt or "").strip() for (r, col), txt in cells.items() if r == 2}
    by_name = {v: k for k, v in head.items()}
    if (head.get("A"), head.get("B"), head.get("C")) != ("Primary Malignancy", "ICD-10", "Actual_Case_number"):
        raise SystemExit(f"unexpected headers in A2:C2: {[head.get(x) for x in 'ABC']}")
    need = {**SOURCE_COL, **EXTRA_COL}
    missing = [h for h in need.values() if h not in by_name]
    if missing:
        raise SystemExit(f"organ columns not found: {missing}")
    organ_cols = [c for c, h in head.items() if h.startswith("m_")]
    rows, bad, consistent, total = {}, [], 0, 0
    for r in sorted({r for (r, _) in cells if r >= 3}):
        code = (cells.get((r, "B")) or "").strip()
        if not code:
            continue
        n = int(float(cells[(r, "C")]))
        counts = {}
        for c in organ_cols:
            m = CELL.match((cells.get((r, c)) or "").strip())
            if not m:
                bad.append(f"{c}{r}")
                continue
            counts[head[c]] = int(m.group(1))
            total += 1
            f = float(m.group(3))
            consistent += bool(n and min(abs(counts[head[c]] / n - f), abs(100 * counts[head[c]] / n - f)) <= 0.0051)
        if code in rows:
            raise SystemExit(f"ICD-10 code {code} appears twice")
        rows[code] = {"label": (cells.get((r, "A")) or "").strip(), "autopsies": n, "counts": counts}
    if bad:
        raise SystemExit(f"{len(bad)} organ cells do not match the expected text, first {bad[:5]}")
    return rows, {"source_rows": len(rows), "organ_columns": len(organ_cols), "cells": total,
                  "cells_where_bracket_equals_count_over_autopsies": consistent}


def tested(rows, model):
    """Primaries tested: a frozen v3 row, every source code present, at least MIN_AUTOPSIES autopsies."""
    out, why = {}, {}
    for p, codes in SOURCE_ROWS.items():
        if p not in model:
            why[p] = "no v3 row"
        elif any(c not in rows for c in codes):
            why[p] = "source row absent: " + ", ".join(c for c in codes if c not in rows)
        elif sum(rows[c]["autopsies"] for c in codes) < MIN_AUTOPSIES:
            why[p] = "fewer than %d autopsies" % MIN_AUTOPSIES
        else:
            out[p] = codes
    return out, why


def source_vector(rows, codes, cols):
    return np.array([sum(rows[c]["counts"][h] for c in codes) for h in cols], float)


def boot_ci(d, seed=SEED, n=BOOT):
    d = np.asarray(d, float)
    rng = np.random.default_rng(seed)
    m = d[rng.integers(0, len(d), size=(n, len(d)))].mean(1)
    return [float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))]


def summary(g, prim):
    g = np.asarray(g, float)
    lo, hi = boot_ci(g)
    return {"per_primary": {p: round(float(x), 4) for p, x in zip(prim, g)}, "mean": float(g.mean()),
            "ci95": [lo, hi], "n_positive": int((g > 0).sum()), "n": len(g)}


def load_v2():
    rows = {}
    with open(pf.V2_ROWS) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            rows[d["primary"]] = np.array([float(d[s]) for s in v3.S])
    return rows


def score(rows, model, v2=None, extra_model=None):
    """model: {primary: v3 profile over v3.S}. Returns the verdict and the reported comparisons."""
    prim_codes, why = tested(rows, model)
    prim = list(prim_codes)
    if len(prim) < 5:
        raise SystemExit(f"only {len(prim)} primaries can be tested")
    cols6 = [SOURCE_COL.get(s) for s in v3.S]                      # Lymph_Node_Met has no column: never kept
    src = {p: np.array([0.0 if h is None else sum(rows[c]["counts"][h] for c in prim_codes[p]) for h in cols6])
           for p in prim}
    g = pf.gains(model, src, prim)
    out = {"tested_primaries": prim, "not_tested": why,
           "verdict_arm": summary(g, prim),
           "source_records_kept_sinks": {p: int(src[p][pf.keep(p)].sum()) for p in prim},
           "source_profiles_kept_sinks": {p: {v3.S[i]: round(float(pf.norm(src[p][pf.keep(p)])[j]), 4)
                                              for j, i in enumerate(pf.keep(p))} for p in prim},
           "model_profiles_kept_sinks": {p: {v3.S[i]: round(float(pf.norm(model[p][pf.keep(p)])[j]), 4)
                                             for j, i in enumerate(pf.keep(p))} for p in prim}}
    lo = out["verdict_arm"]["ci95"][0]
    out["verdict"] = "PASS" if lo > 0 else "FAIL"
    pooled = np.mean([pf.norm(model[p]) for p in prim], axis=0)
    d_pool = [pf.tv(pooled[pf.keep(p)], src[p][pf.keep(p)]) - pf.tv(model[p][pf.keep(p)], src[p][pf.keep(p)]) for p in prim]
    out["reported"] = {"v3_minus_model_pooled_profile": summary(d_pool, prim)}
    if v2:
        sh = [p for p in prim if p in V2_NAME and V2_NAME[p] in v2]
        loo = {p: np.mean([pf.norm(src[q][pf.keep(p)]) for q in prim if q != p], axis=0) for p in sh}
        t3 = np.array([pf.tv(model[p][pf.keep(p)], src[p][pf.keep(p)]) for p in sh])
        t2 = np.array([pf.tv(v2[V2_NAME[p]][pf.keep(p)], src[p][pf.keep(p)]) for p in sh])
        tl = np.array([pf.tv(loo[p], src[p][pf.keep(p)]) for p in sh])
        out["reported"]["v2_minus_no_model_shared_primaries"] = summary(tl - t2, sh)
        out["reported"]["v3_minus_no_model_shared_primaries"] = summary(tl - t3, sh)
        out["reported"]["v3_minus_v2_shared_primaries"] = summary(t2 - t3, sh)
    if extra_model:                                                 # seven sites: pleura and adrenal added
        names = [s for s in v3.S if s in SOURCE_COL] + list(EXTRA_COL)
        heads = [SOURCE_COL.get(s) or EXTRA_COL[s] for s in names]
        d7 = []
        for p in prim:
            k = [i for i, s in enumerate(names) if v3.OWN.get(p) != s]
            sv = {q: source_vector(rows, prim_codes[q], heads)[k] for q in prim}
            loo7 = np.mean([pf.norm(sv[q]) for q in prim if q != p], axis=0)
            d7.append(pf.tv(loo7, sv[p]) - pf.tv(np.array([extra_model[p][s] for s in names], float)[k], sv[p]))
        out["reported"]["v3_minus_no_model_seven_sites"] = summary(d7, prim)
    return out


def load_counts(path=v3.FROZEN):
    """{primary: {site: patients}} over the five tested sinks and the two extra sites, from the frozen v3 file."""
    out = {}
    with open(path) as fh:
        head = fh.readline().rstrip("\n").split("|")
        for line in fh:
            d = dict(zip(head, line.rstrip("\n").split("|")))
            out[d["primary"]] = {s: float(d[f"n_{s}"]) for s in list(SOURCE_COL) + list(EXTRA_COL)}
    return out


def run(xlsx, out_path):
    rows, checks = parse(xlsx)
    model, n_met, icd = v3.load_frozen()
    res = score(rows, model, load_v2(), load_counts())
    used = {c for codes in SOURCE_ROWS.values() for c in codes if c in rows}
    out = {"label": "OrgaGemma v3 rows against Hara 2025 (Japanese autopsy registry); pre-registered; "
                    "written by a language model, not human-checked",
           "gate_file": "protocol/ORGAGEMMA-V3-SITES-PREREG.md",
           "source": {"citation": "Hara A, et al. Oncology 2025;103:655-666", "doi": "10.1159/000542684",
                      "licence": "CC BY-NC 4.0", "file_sha256": v3.sha256(xlsx), "parse_checks": checks},
           "extracted_counts": {c: {"label": rows[c]["label"], "autopsies": rows[c]["autopsies"],
                                    **{h: rows[c]["counts"][h] for h in list(SOURCE_COL.values()) + list(EXTRA_COL.values())}}
                                for c in sorted(used)},
           "model_patients": {p: n_met[p] for p in res["tested_primaries"]}, **res}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    v = res["verdict_arm"]
    print("tested primaries", len(res["tested_primaries"]), "| mean gain %+.4f CI [%+.4f, %+.4f] | positive %d/%d | %s"
          % (v["mean"], v["ci95"][0], v["ci95"][1], v["n_positive"], v["n"], res["verdict"]))
    return 0


# ---------- self-test on a mock spreadsheet ----------
def _col(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def mock_xlsx(path, headers, rows, legend="Metaststatic number (Proportion), [Frequency]"):
    """rows: [(label, code, autopsies, [counts per organ header])]; organ cells written as the source does."""
    strings, index = [], {}

    def s(text):
        if text not in index:
            index[text] = len(strings)
            strings.append(text)
        return f'<c r="{{ref}}" t="s"><v>{index[text]}</v></c>'

    xml_rows = [f'<row r="1">{s(legend).format(ref="D1")}</row>']
    hd = ["Primary Malignancy", "ICD-10", "Actual_Case_number"] + headers
    xml_rows.append('<row r="2">' + "".join(s(h).format(ref=f"{_col(i)}2") for i, h in enumerate(hd)) + "</row>")
    for k, (label, code, n, counts) in enumerate(rows):
        r = k + 3
        cells = [s(label).format(ref=f"A{r}"), s(code).format(ref=f"B{r}"), f'<c r="C{r}"><v>{n}</v></c>']
        tot = max(sum(c for c in counts if isinstance(c, int)), 1)
        for i, c in enumerate(counts):
            txt = c if isinstance(c, str) else "%d (%.1f%%), [%.2f]" % (c, 100 * c / tot, c / n)
            cells.append(s(txt).format(ref=f"{_col(i + 3)}{r}"))
        xml_rows.append(f'<row r="{r}">' + "".join(cells) + "</row>")
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("xl/worksheets/sheet1.xml", f"<worksheet {ns}><sheetData>" + "".join(xml_rows) + "</sheetData></worksheet>")
        zf.writestr("xl/sharedStrings.xml", f"<sst {ns}>" + "".join(
            "<si><t>" + t.replace("&", "&amp;").replace("<", "&lt;") + "</t></si>" for t in strings) + "</sst>")


def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    headers = ["m_Adrenal_gland", "m_Bone.Bone_marrow", "m_Brain_N", "m_Liver", "m_Peritoneum.mesentery", "m_Pleura",
               "m_Stomach", "m_Trachea.Bronchus.Lungs"]
    rng = np.random.default_rng(0)
    prim = ["Oesophagus", "Stomach", "Colon", "Rectum", "Liver", "Pancreas", "Lung", "Breast"]
    model = {p: pf.norm(rng.dirichlet(np.ones(6) * 2)) for p in prim}
    model["Thyroid"] = pf.norm(rng.dirichlet(np.ones(6)))
    model["Kidney"] = pf.norm(rng.dirichlet(np.ones(6)))

    def counts(p, scale=1000):                     # a source that agrees with the model on the five sinks
        m = model[p]
        return [50, int(scale * m[3]), int(scale * m[5]), int(scale * m[0]), int(scale * m[4]), 70, 5, int(scale * m[2])]

    rows = [("Oesophagus", "C15", 5000, counts("Oesophagus")), ("Stomach", "C16", 9000, counts("Stomach")),
            ("Caecum", "C18.0", 800, counts("Colon", 300)), ("Appendix", "C18.1", 400, [9] * 8),
            ("Ascending colon", "C18.2", 900, counts("Colon", 200)), ("Transverse colon", "C18.4", 500, counts("Colon", 100)),
            ("Descending colon", "C18.6", 400, counts("Colon", 100)), ("Sigmoid colon", "C18.7", 1500, counts("Colon", 250)),
            ("Overlapping colon", "C18.8", 60, counts("Colon", 50)), ("Rectosigmoid and rectum", "C19_C20", 3000, counts("Rectum")),
            ("Liver and intrahepatic bile ducts", "C22", 8000, counts("Liver")), ("Pancreas", "C25", 4000, counts("Pancreas")),
            ("Bronchus and lung", "C34", 9000, counts("Lung")), ("Breast", "C50", 2000, counts("Breast")),
            ("Thyroid gland", "C73", 120, counts("Thyroid")), ("Skin ", "C43_C44_C46", 900, [3] * 8)]
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "m.xlsx")
        mock_xlsx(p, headers, rows)
        parsed, checks = parse(p)
        ck("the mock spreadsheet is read: 16 rows, 8 organ columns, every bracket equals count over autopsies",
           checks == {"source_rows": 16, "organ_columns": 8, "cells": 128, "cells_where_bracket_equals_count_over_autopsies": 128}
           and parsed["C15"]["autopsies"] == 5000 and parsed["C43_C44_C46"]["label"] == "Skin"
           and parsed["C22"]["counts"]["m_Liver"] == int(1000 * model["Liver"][0]), checks)
        tp, why = tested(parsed, model)
        ck("tested primaries: source row present, a v3 row, enough autopsies (thyroid too small, kidney absent)",
           list(tp) == prim and why["Thyroid"].startswith("fewer") and why["Kidney"].startswith("source row absent")
           and why["Testis"] == "no v3 row", (list(tp), why))
        ck("colon is the sum of its subsites without the appendix",
           source_vector(parsed, tp["Colon"], ["m_Liver"])[0] == sum(int(s * model["Colon"][0]) for s in (300, 200, 100, 100, 250, 50)))
        res = score(parsed, model)
        g = res["verdict_arm"]
        ck("a source that agrees with the model passes, with every gain positive and no lymph-node sink",
           res["verdict"] == "PASS" and g["n_positive"] == g["n"] == 8 and "Lymph_Node_Met" not in res["source_profiles_kept_sinks"]["Colon"]
           and "Liver_Met" not in res["source_profiles_kept_sinks"]["Liver"] and "Lung_Met" not in res["source_profiles_kept_sinks"]["Lung"], g)
        ref = pf.gains(model, {q: np.array([parsed and source_vector(parsed, tp[q], [SOURCE_COL.get(s) or "m_Stomach"])[0] if s in SOURCE_COL else 0.0
                                            for s in v3.S]) for q in prim}, prim)
        ck("gains equal the preflight's formula on the extracted counts", np.allclose(ref, list(g["per_primary"].values()), atol=1e-4))
        swapped = {q: model[prim[(i + 3) % len(prim)]] for i, q in enumerate(prim)}
        bad = score(parsed, swapped)
        ck("a model whose rows belong to other primaries fails", bad["verdict"] == "FAIL" and bad["verdict_arm"]["mean"] < 0, bad["verdict_arm"])
        v2 = {"Esophagus": model["Stomach"], "Colon": model["Colon"], "Lung": model["Lung"], "Liver": model["Pancreas"],
              "Pancreas": model["Pancreas"], "Breast": model["Breast"]}
        extra = {q: {**{s: 1000 * model[q][v3.S.index(s)] for s in SOURCE_COL}, "Pleura_Met": 70, "Adrenal_Met": 50} for q in prim}
        full = score(parsed, model, v2, extra)
        rep = full["reported"]
        ck("reported comparisons: v3 against v2 on shared primaries (better where v2's row is another organ's), seven sites",
           rep["v3_minus_v2_shared_primaries"]["n"] == 6 and rep["v3_minus_v2_shared_primaries"]["per_primary"]["Oesophagus"] > 0
           and abs(rep["v3_minus_v2_shared_primaries"]["per_primary"]["Colon"]) < 1e-9
           and rep["v3_minus_no_model_seven_sites"]["n"] == 8 and rep["v3_minus_model_pooled_profile"]["mean"] > 0, rep.keys())
        q = os.path.join(d, "bad.xlsx")
        broken = [list(r) for r in rows]
        broken[0][3] = ["12 (3.0%)"] + counts("Oesophagus")[1:]
        mock_xlsx(q, headers, [tuple(r) for r in broken])
        try:
            parse(q)
            stopped = False
        except SystemExit:
            stopped = True
        ck("a cell that does not match the expected text stops the run", stopped)
        q2 = os.path.join(d, "nohead.xlsx")
        mock_xlsx(q2, [h for h in headers if h != "m_Liver"], [(a, b, n, c[:7]) for a, b, n, c in rows])
        try:
            parse(q2)
            stopped = False
        except SystemExit:
            stopped = True
        ck("a missing organ column stops the run", stopped)
    ck("bootstrap interval: seed 0, 10,000 draws, same form as the v2 test",
       boot_ci([0.1, 0.2, 0.3]) == boot_ci([0.1, 0.2, 0.3]) and BOOT == 10000 and SEED == 0)
    ck("every tested primary has a v3 rule with the same leading ICD-10 code",
       all(p in v3.PRIMARIES and c[0][:3] == v3.PRIMARIES[p]["icd10"][:3] for p, c in SOURCE_ROWS.items()))
    print(f"\nORGAGEMMA V3 SITES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], sys.argv[i + 2]))
    print(__doc__)
