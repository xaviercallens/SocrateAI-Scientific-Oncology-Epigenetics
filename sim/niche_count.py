#!/usr/bin/env python3
"""E30 — niche-count: does a published niche size change the order of tissues?

Pre-registration: protocol/PREREG-E30-niche-count.md

The table of Tomasetti and Vogelstein (31 rows, unofficial transcription) gives, for each tissue, a lifetime
risk and a count "stem cells x divisions". Two corrections of the count are asked about, one at a time:
  N1  the count of the three colorectal rows multiplied by 1/7 (neutral mutant in a niche of 7 stem cells);
  N2  the stem-cell number of the two blood rows replaced by 100,000 (count multiplied by 1e5 / 1.35e8).
Unit: the tissue family (16 families). Metric: the gain in rank correlation between risk and count when the
corrected count replaces the raw count.

The power gate comes first and it binds. Risks are simulated on the real counts; the risk column of the
table is not parsed before a gate is open. If the corrected count is not preferred in 80 % of the tables
simulated in a world where it is true, the script prints "cannot be seen" and the real correlation is not
computed.

Usage:  python3 -P sim/niche_count.py --selftest
        python3 -P sim/niche_count.py TABLE.tsv            (one run; log in results/niche_count_log.txt)

One core. No clinical statement. Not a tool for a person.
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))

OUT: list[str] = []
SEED = 30
TABLE_SHA = "fbcd0cc033f364656a494d03ca35f56c8e20ee98cb650a04e8049f58455e98b5"
HEADER = ["Cancer_type", "Lifetime_cancer_incidence", "Total_cells_tissue", "Total_Stem_Cells", "Stem_cell_divisions_per_year",
          "Stem_cell_divisions_per_lifetime", "LSCD"]
PLANT_R = 0.81            # correlation stated in the abstract of Tomasetti and Vogelstein 2015 (doi 10.1126/science.1260825)
PUBLISHED = (0.81, 0.03)  # K2: the transcription must give back the published correlation, to this tolerance
POWER_BAR = 0.80
N_NULL, N_SIM = 2000, 2000
EPS = 1e-9
BLOOD_TABLE = 1.35e8      # stem cells of the blood rows in the table
NICHE, NICHE_LO, NICHE_HI = 7.0, 5.0, 10.0        # Nicholson et al. 2018, doi 10.1016/j.stem.2018.04.020
HSC, HSC_LO, HSC_HI = 1.0e5, 5.0e4, 2.0e5         # Lee-Six et al. 2018, doi 10.1038/s41586-018-0497-0 (geometric middle of the range)

FAMILY = {
    "ALL": "blood", "CLL": "blood",
    "BCC": "skin, basal cells",
    "Colorectal": "colon and rectum", "Colorectal_FAP": "colon and rectum", "Colorectal_Lynch": "colon and rectum",
    "Duodenum_adenocarcinoma": "small bowel", "Duodenum_adenocarcinoma_with_FAP": "small bowel", "Small_intestine_adenocarcinoma": "small bowel",
    "Esophageal_squamous_cell_carcinoma": "oesophagus",
    "Gallbladder_non_papillary_adenocarcinoma": "gallbladder",
    "Glioblastoma": "brain", "Medulloblastoma": "brain",
    "Head_neck_squamous_cell_carcinoma": "head and neck", "Head_neck_squamous_cell_carcinoma_with_HPV-16": "head and neck",
    "Hepatocellular_carcinoma": "liver", "Hepatocellular_carcinoma_with_HCV": "liver",
    "Lung_adenocarcinoma_(nonsmokers)": "lung", "Lung_adenocarcinoma_(smokers)": "lung",
    "Melanoma": "skin, melanocytes",
    "Osteosarcoma": "bone", "Osteosarcoma_of_arms": "bone", "Osteosarcoma_of_head": "bone", "Osteosarcoma_legs": "bone", "Osteosarcoma_plevis": "bone",
    "Ovarian_germ_cell": "ovary",
    "Pancreatic_ductal_adenocarcinoma": "pancreas", "Pancreatic_endocrine": "pancreas",
    "Testicular_germ_cell_cancer": "testis",
    "Thyroid_papillary/follicular_carcinoma": "thyroid", "Thyroid_medullary_carcinoma": "thyroid",
}
COLON = ("Colorectal", "Colorectal_FAP", "Colorectal_Lynch")
SMALL_BOWEL = ("Duodenum_adenocarcinoma", "Duodenum_adenocarcinoma_with_FAP", "Small_intestine_adenocarcinoma")
BLOOD = ("ALL", "CLL")

CORRECTIONS = [
    {"id": "N1", "rows": COLON, "factor": 1.0 / NICHE,
     "label": "colon niche: count x 1/7 on the three colorectal rows",
     "ask": "the count corrected by 1/7 on the colorectal family is preferred to the raw count of the table"},
    {"id": "N2", "rows": BLOOD, "factor": HSC / BLOOD_TABLE,
     "label": "blood stem cells: 100,000 in place of 135,000,000 on the two blood rows",
     "ask": "the count with 100,000 blood stem cells is preferred to the raw count of the table"},
]
VARIANTS = [
    {"of": "N1", "rows": COLON, "factor": 1.0 / NICHE_LO, "label": "niche of 5"},
    {"of": "N1", "rows": COLON, "factor": 1.0 / NICHE_HI, "label": "niche of 10"},
    {"of": "N1", "rows": COLON + SMALL_BOWEL, "factor": 1.0 / NICHE, "label": "niche of 7, small bowel corrected too (by analogy, no source)"},
    {"of": "N2", "rows": BLOOD, "factor": HSC_LO / BLOOD_TABLE, "label": "50,000 blood stem cells"},
    {"of": "N2", "rows": BLOOD, "factor": HSC_HI / BLOOD_TABLE, "label": "200,000 blood stem cells"},
]


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the table

def check_sum(data: bytes, expected: str = TABLE_SHA) -> bool:
    ok = hashlib.sha256(data).hexdigest() == expected
    say(f"[{'PASS' if ok else 'FAIL'}] K0 the transcribed table has the registered checksum")
    return ok


def _cells(text):
    return [line.split("\t") for line in text.replace("\r", "").strip("\n").split("\n")]


def parse_design(text):
    """Names, stem cells and counts. The risk column (second column) is not touched here."""
    rows = _cells(text)
    names = [r[0] for r in rows[1:]]
    stem = np.array([float(r[3]) for r in rows[1:]])
    lscd = np.array([float(r[6]) for r in rows[1:]])
    return rows[0], names, stem, lscd


def parse_risk(text):
    """The risk column. Called only when a gate is open."""
    return np.array([float(r[1].strip().rstrip("%")) for r in _cells(text)[1:]])


def check_structure(header, names, stem, lscd, family=FAMILY, need=(COLON, BLOOD), blood_stem=BLOOD_TABLE) -> bool:
    idx = {n: i for i, n in enumerate(names)}
    ok_names = list(header) == HEADER and len(names) == len(family) and set(names) == set(family)
    ok_num = bool(np.all(np.isfinite(lscd)) and np.all(lscd > 0))
    ok_colon = ok_names and len({float(lscd[idx[n]]) for n in need[0]}) == 1
    ok_blood = ok_names and all(abs(stem[idx[n]] / blood_stem - 1) < 0.01 for n in need[1])
    ok = ok_names and ok_num and ok_colon and ok_blood
    say(f"[{'PASS' if ok else 'FAIL'}] K1 the table has the registered header and the {len(family)} registered rows, positive counts, "
        f"one count for the colorectal rows, {blood_stem:.3g} stem cells on the blood rows")
    return ok


def make_design(names, lscd, family=FAMILY):
    fams = sorted(set(family[n] for n in names))
    return {"names": list(names), "x": np.log10(lscd), "fam_names": fams, "fam": np.array([fams.index(family[n]) for n in names])}


def corrected(design, corr):
    """log10 count of each row after the correction; mask of the rows moved."""
    moved = np.array([n in corr["rows"] for n in design["names"]])
    return design["x"] + np.where(moved, np.log10(corr["factor"]), 0.0), moved


def averaging(design, unit):
    """Matrix that turns rows into units (mean of the rows of a family, or the rows themselves)."""
    n = len(design["names"])
    if unit == "row":
        return np.eye(n)
    A = np.zeros((len(design["fam_names"]), n))
    A[design["fam"], np.arange(n)] = 1.0
    return A / A.sum(axis=1, keepdims=True)


# ---------------------------------------------------------------- statistics

def corr_rows(Y, x, ranks=True):
    """Correlation of each row of Y with x (rank correlation with mean ranks for ties, or plain correlation)."""
    Y = np.atleast_2d(np.asarray(Y, float))
    x = np.asarray(x, float)
    if ranks:
        Y, x = rankdata(Y, axis=1), rankdata(x)
    Yc = Y - Y.mean(axis=1, keepdims=True)
    xc = x - x.mean()
    den = np.sqrt((Yc ** 2).sum(axis=1) * (xc ** 2).sum())
    return (Yc @ xc) / np.where(den > 0, den, np.nan)


def gains(Yu, x_raw, x_cor, moved, ranks=True):
    """Gain = correlation with the corrected count minus correlation with the raw count, for each table.
    Also the smallest gain when one unit that is not corrected is left out."""
    d = corr_rows(Yu, x_cor, ranks) - corr_rows(Yu, x_raw, ranks)
    dmin = d.copy()
    for j in np.flatnonzero(~moved):
        keep = np.arange(len(x_raw)) != j
        dmin = np.minimum(dmin, corr_rows(Yu[:, keep], x_cor[keep], ranks) - corr_rows(Yu[:, keep], x_raw[keep], ranks))
    return d, dmin


def preferred(d, dmin, q95):
    """The registered rule: gain positive, above the 95th centile of the null tables, positive with any one other unit left out. A tie fails."""
    return (d > EPS) & (d > q95 + EPS) & (dmin > EPS)


def simulate(rng, x_true, fam, r, n):
    """n tables of log risk that follow x_true with correlation r over rows; half of the noise is shared within a family."""
    sig2 = float(np.var(x_true)) * (1.0 / r ** 2 - 1.0)
    u = rng.normal(0.0, np.sqrt(sig2 / 2), (n, int(fam.max()) + 1))
    e = rng.normal(0.0, np.sqrt(sig2 / 2), (n, len(x_true)))
    return x_true[None, :] + u[:, fam] + e


def assess(design, corr, rng, r=PLANT_R, unit="family", ranks=True, n_null=N_NULL, n_sim=N_SIM):
    """Null bar, power in the planted world, share flagged in the null world. Uses counts only, never the real risk."""
    xc, moved = corrected(design, corr)
    A = averaging(design, unit)
    xr_u, xc_u, moved_u = A @ design["x"], A @ xc, (A @ moved.astype(float)) > 0
    d0, _ = gains(simulate(rng, design["x"], design["fam"], r, n_null) @ A.T, xr_u, xc_u, moved_u, ranks)
    q95 = float(np.quantile(d0, 0.95))
    d1, m1 = gains(simulate(rng, xc, design["fam"], r, n_sim) @ A.T, xr_u, xc_u, moved_u, ranks)
    d2, m2 = gains(simulate(rng, design["x"], design["fam"], r, n_sim) @ A.T, xr_u, xc_u, moved_u, ranks)
    return {"q95": q95, "power": float(preferred(d1, m1, q95).mean()), "positive": float((d1 > EPS).mean()),
            "false": float(preferred(d2, m2, q95).mean()), "units": int(len(xr_u)),
            "changed": int(np.sum(np.abs(rankdata(xc_u) - rankdata(xr_u)) > EPS)), "agree": float(corr_rows(xc_u, xr_u)[0])}


# ---------------------------------------------------------------- printed lines

def gate(design, corr, rng, r=PLANT_R, n_sim=N_SIM):
    """The binding gate, on the counts of the table and simulated risks."""
    a = assess(design, corr, rng, r=r, n_sim=n_sim)
    say(f"\n{corr['id']} — {corr['label']}")
    say(f"  counts only: the correction changes the rank of {a['changed']} of {a['units']} families ; rank correlation between corrected and raw counts: {a['agree']:+.3f}")
    say(f"  null bar: 95th centile of the gain in {N_NULL} tables where risk follows the raw count: {a['q95']:+.3f}")
    say(f"  planted world (risk follows the corrected count, correlation {r}): corrected count preferred in {100 * a['power']:.1f} % of {n_sim} tables "
        f"(bar {100 * POWER_BAR:.0f} %) ; gain merely positive in {100 * a['positive']:.1f} %")
    say(f"  null world (risk follows the raw count): corrected count preferred in {100 * a['false']:.1f} % of {n_sim} tables")
    for label, kw in (("planted correlation 0.95", {"r": 0.95}), ("planted correlation 0.99", {"r": 0.99}),
                      ("plain correlation of logs in place of ranks", {"ranks": False}), ("rows as units in place of families", {"unit": "row"})):
        b = assess(design, corr, rng, **{"r": r, "n_sim": n_sim, **kw})
        say(f"    read-out, {label}: preferred in {100 * b['power']:.1f} % (planted), {100 * b['false']:.1f} % (null)")
    a["open"] = a["power"] >= POWER_BAR
    if a["open"]:
        say(f"  gate open: the real gain may be read for {corr['id']}")
    else:
        say(f"  cannot be seen: the harness does not prefer the corrected count in {100 * POWER_BAR:.0f} % of the planted tables ; "
            f"the real correlation is not computed for {corr['id']}")
    return a


def variant_line(design, var, rng, n_sim=N_SIM):
    a = assess(design, var, rng, n_sim=n_sim)
    say(f"    read-out, {var['of']} with {var['label']}: rank changed for {a['changed']} of {a['units']} families ; preferred in {100 * a['power']:.1f} % (planted), "
        f"{100 * a['false']:.1f} % (null)")
    return a


def real_gain(design, corr, y_rows):
    xc, moved = corrected(design, corr)
    A = averaging(design, "family")
    xr_u, xc_u, moved_u = A @ design["x"], A @ xc, (A @ moved.astype(float)) > 0
    yu = (A @ y_rows)[None, :]
    d, dmin = gains(yu, xr_u, xc_u, moved_u)
    return float(d[0]), float(dmin[0]), float(corr_rows(yu, xr_u)[0]), float(corr_rows(yu, xc_u)[0])


def reading(design, corr, a, y_rows, variants=()):
    """The real gain. Called only when the gate of this correction is open and K2 has passed."""
    d, dmin, rho_raw, rho_cor = real_gain(design, corr, y_rows)
    say(f"\n{corr['id']} — real table, {a['units']} families")
    say(f"  rank correlation between risk and count: raw {rho_raw:+.3f} ; corrected {rho_cor:+.3f} ; gain {d:+.3f} (null bar {a['q95']:+.3f})")
    say(f"  smallest gain when one family that is not corrected is left out: {dmin:+.3f}")
    fam_of = {design["fam_names"][f] for f, n in zip(design["fam"], design["names"]) if n in corr["rows"]}
    others = [f for f in design["fam_names"] if f not in fam_of]
    placebo = [real_gain(design, {"rows": tuple(n for n, g in zip(design["names"], design["fam"]) if design["fam_names"][g] == f), "factor": corr["factor"]}, y_rows)[0]
               for f in others]
    say(f"    read-out, the same factor moved to each other family in turn: {sum(p >= d - EPS for p in placebo)} of {len(placebo)} do at least as well")
    for v in variants:
        if v["of"] == corr["id"]:
            say(f"    read-out, {v['label']}: gain {real_gain(design, v, y_rows)[0]:+.3f}")
    return bool(preferred(np.array([d]), np.array([dmin]), a["q95"])[0])


def check_published(lscd, risk, published=PUBLISHED):
    """K2: the transcription gives back the published correlation over all rows (rank correlation, or correlation of the logs)."""
    target, tol = published
    rs = float(corr_rows(np.log10(risk), np.log10(lscd))[0])
    rp = float(corr_rows(np.log10(risk), np.log10(lscd), ranks=False)[0])
    ok = abs(rs - target) <= tol or abs(rp - target) <= tol
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the transcription gives back the published correlation over the {len(lscd)} rows: rank {rs:+.3f}, logs {rp:+.3f} "
        f"({target:.2f} expected, within {tol})")
    return ok


def verdict(corr, state):
    say(f"{corr['id']} ({corr['ask']}): {state}")
    return state


def analyse(text, rng, corrections=CORRECTIONS, variants=VARIANTS, family=FAMILY, need=(COLON, BLOOD), published=PUBLISHED, r=PLANT_R, n_sim=N_SIM, risk_loader=None):
    """Everything after the checksum. Returns the verdicts (empty if a safeguard failed)."""
    try:
        header, names, stem, lscd = parse_design(text)
    except (ValueError, IndexError):
        say("[FAIL] K1 the table cannot be read: a count is not a number, or a line is too short")
        say("E30: UNINFORMATIVE")
        return {}
    if not check_structure(header, names, stem, lscd, family, need):
        say("E30: UNINFORMATIVE")
        return {}
    design = make_design(names, lscd, family)
    say(f"  {len(names)} rows, {len(design['fam_names'])} tissue families ; unit: the family (mean of log10 over its rows)")
    say("\nGATE — counts of the table, simulated risks ; the risk column is not read")
    gates = {c["id"]: gate(design, c, rng, r=r, n_sim=n_sim) for c in corrections}
    say("\n  sensitivity of the gate (read-outs, counts only)")
    for v in variants:
        variant_line(design, v, rng, n_sim=n_sim)
    out = {}
    if not any(g["open"] for g in gates.values()):
        say("\n  no gate is open: the risk column of the table is not read")
        say("")
        for c in corrections:
            out[c["id"]] = verdict(c, "UNINFORMATIVE")
        return out
    say("\nREADING — at least one gate is open ; the risk column is read now, once")
    try:
        risk = (risk_loader or (lambda: parse_risk(text)))()
        ok = bool(len(risk) == len(lscd) and np.all(np.isfinite(risk)) and np.all(risk > 0))
    except (ValueError, IndexError):
        risk, ok = None, False
    if not ok:
        say("[FAIL] K2 the risk column cannot be read as positive numbers")
    if not (ok and check_published(lscd, risk, published)):
        say("E30: UNINFORMATIVE")
        return {}
    kept = {c["id"]: reading(design, c, gates[c["id"]], np.log10(risk), variants) for c in corrections if gates[c["id"]]["open"]}
    say("")
    for c in corrections:
        out[c["id"]] = verdict(c, "UNINFORMATIVE" if not gates[c["id"]]["open"] else ("CONFIRMED" if kept[c["id"]] else "REFUTED"))
    return out


TITLE = "E30 — NICHE-COUNT: DOES A PUBLISHED NICHE SIZE CHANGE THE ORDER OF TISSUES? (table of Tomasetti and Vogelstein 2015, unofficial transcription ; 31 rows)"


def run(data: bytes, rng, expected=TABLE_SHA, step=analyse, **kw):
    """The whole registered run on the bytes of a table: title, K0, then everything else. An error that stops the run is a failed safeguard."""
    say(TITLE)
    if not check_sum(data, expected):
        say("E30: UNINFORMATIVE")
        return {}
    try:
        return step(data.decode("utf-8"), rng, **kw)
    except Exception as e:                                   # no verdict line can precede this: verdicts are the last lines of analyse
        say(f"[FAIL] K1 the run stopped on an error ({type(e).__name__}) before any verdict")
        say("E30: UNINFORMATIVE")
        return {}


# ---------------------------------------------------------------- self-test (simulated tables only)

SYN_LOG_COUNT = {"blood": 11.1, "skin, basal cells": 12.4, "colon and rectum": 12.0, "small bowel": 10.2, "oesophagus": 9.1, "gallbladder": 7.9,
                 "brain": 8.4, "head and neck": 10.5, "liver": 11.4, "lung": 9.9, "skin, melanocytes": 11.5, "bone": 6.6, "ovary": 7.3,
                 "pancreas": 8.8, "testis": 9.5, "thyroid": 7.6}                      # invented numbers, not those of the table


def synthetic_table(rng, risk_follows=None, r=0.99, log_count=SYN_LOG_COUNT):
    """An invented table with the registered rows. risk_follows: a correction, or None for the raw count."""
    names = sorted(FAMILY)
    x = np.array([log_count[FAMILY[n]] + (0.0 if n in COLON else rng.uniform(-0.15, 0.15)) for n in names])
    design = make_design(names, 10 ** x)
    x_true = design["x"] if risk_follows is None else corrected(design, risk_follows)[0]
    y = simulate(rng, x_true, design["fam"], r, 1)[0]
    lines = ["\t".join(HEADER)]
    for n, xi, yi in zip(names, x, y):
        lines.append("\t".join([n, repr(float(10 ** (0.5 * yi - 8))), "1e10", repr(BLOOD_TABLE) if n in BLOOD else "1e7", "5", "400", repr(float(10 ** xi))]))
    return "\n".join(lines) + "\n"


def selftest() -> int:
    rng = np.random.default_rng(SEED)
    ok = []

    def check(label, cond):
        ok.append(bool(cond))
        print(f"[{'PASS' if cond else 'FAIL'}] {label}")

    print("SELF-TEST — invented tables only ; nothing of the real table is read ; no log is written\n")
    a5, b5 = np.array([1.0, 2, 3, 4, 5]), np.array([2.0, 1, 3, 4, 5])
    check("rank correlation on a known case (0.9), with ties (mean ranks), and row by row",
          abs(corr_rows(a5, b5)[0] - 0.9) < 1e-12 and abs(corr_rows(np.array([1.0, 1, 2]), np.array([1.0, 2, 3]))[0] - np.sqrt(3) / 2) < 1e-12
          and np.allclose(corr_rows(np.vstack([a5, a5[::-1]]), a5), [1.0, -1.0]))
    print("  (two K0 lines follow: one PASS, then one FAIL that is expected)")
    check("the checksum line accepts the right bytes and refuses others",
          check_sum(b"abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") and not check_sum(b"abd", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"))
    check("the 31 registered rows fall into 16 families ; the corrections name registered rows",
          len(FAMILY) == 31 and len(set(FAMILY.values())) == 16 and all(n in FAMILY for c in CORRECTIONS + VARIANTS for n in c["rows"]))

    text = synthetic_table(rng)
    header, names, stem, lscd = parse_design(text)
    design = make_design(names, lscd)
    A = averaging(design, "family")
    xc, moved = corrected(design, CORRECTIONS[0])
    i_col = design["fam_names"].index("colon and rectum")
    check("the family mean and the 1/7 correction are computed as registered",
          A.shape == (16, 31) and np.allclose(A.sum(axis=1), 1) and moved.sum() == 3 and abs((A @ xc)[i_col] - (SYN_LOG_COUNT["colon and rectum"] - np.log10(7))) < 1e-9
          and np.allclose((A @ xc)[np.arange(16) != i_col], (A @ design["x"])[np.arange(16) != i_col]))
    print("  (two K1 lines follow: one PASS, then one FAIL that is expected)")
    bad = text.replace("Colorectal_Lynch\t", "Colorectal_Lynxx\t")
    check("K1 accepts the invented table and refuses a table with a wrong row name", check_structure(header, names, stem, lscd) and not check_structure(*parse_design(bad)))
    print("\n--- K1 fails (a wrong row name): no verdict ; the FAIL line is expected ---")
    check("a safeguard that fails gives 'E30: UNINFORMATIVE' and no verdict", analyse(bad, rng, n_sim=200) == {} and OUT[-1] == "E30: UNINFORMATIVE" and not any(l.startswith("N1 (") for l in OUT))

    # a correction large enough to be seen: six families moved by a factor 1,000 (invented, for the self-test only)
    six = ("blood", "skin, basal cells", "colon and rectum", "liver", "skin, melanocytes", "head and neck")
    T1 = {"id": "T1", "rows": tuple(n for n in FAMILY if FAMILY[n] in six), "factor": 1e-3, "label": "self-test: six families x 1/1000",
          "ask": "the count corrected on six families is preferred to the raw count"}
    T0 = {"id": "T0", "rows": COLON, "factor": 0.99, "label": "self-test: a factor too small to change any rank", "ask": "the count x 0.99 on the colorectal family is preferred"}
    a = assess(design, T1, rng)
    print(f"\n  visible correction T1, correlation {PLANT_R}: power {100 * a['power']:.1f} %, null world flagged in {100 * a['false']:.1f} %, null bar {a['q95']:+.3f}")
    check("power is computed: a visible planted correction is preferred in at least 80 % of the tables", a["power"] >= POWER_BAR)
    check("the null world is flagged in at most 10 % of the tables", a["false"] <= 0.10)
    a0 = assess(design, T0, rng)
    check("a correction that changes no rank has power 0 and is never flagged", a0["changed"] == 0 and a0["power"] == 0 and a0["false"] == 0)

    # checks added by the audit: each part of the registered rule "preferred", the registered numbers, the unit of the real gain
    check("the registered numbers: bar 80 %, 2,000 null and 2,000 planted tables, seed 30, planted correlation 0.81, factors 1/7 and 1e5/1.35e8, K2 0.81 within 0.03",
          POWER_BAR == 0.80 and N_NULL == 2000 and N_SIM == 2000 and SEED == 30 and PLANT_R == 0.81 and PUBLISHED == (0.81, 0.03)
          and abs(CORRECTIONS[0]["factor"] - 1 / 7) < 1e-15 and abs(CORRECTIONS[1]["factor"] - 1e5 / 1.35e8) < 1e-18
          and CORRECTIONS[0]["rows"] == COLON and CORRECTIONS[1]["rows"] == BLOOD)
    pd_, pm_ = np.array([0.20, 0.05, 0.20, 0.0, 0.10, -0.10]), np.array([0.10, 0.01, -0.10, 0.0, 0.05, 0.05])
    check("'preferred' needs all three parts: gain positive, above the null bar (equal fails), positive with one family left out (a tie fails)",
          list(preferred(pd_, pm_, 0.10)) == [True, False, False, False, False, False] and list(preferred(pd_, pm_, -0.50)) == [True, True, False, False, True, False])
    yu = simulate(rng, xc, design["fam"], PLANT_R, 50) @ A.T
    xr_u, xc_u, moved_u = A @ design["x"], A @ xc, (A @ moved.astype(float)) > 0
    g_d, g_min = gains(yu, xr_u, xc_u, moved_u)
    from scipy.stats import spearmanr

    def by_hand(y, keep):
        return spearmanr(y[keep], xc_u[keep])[0] - spearmanr(y[keep], xr_u[keep])[0]

    everyone = np.ones(16, bool)
    hand_d = np.array([by_hand(y, everyone) for y in yu])
    hand_min = np.array([min([by_hand(y, everyone)] + [by_hand(y, np.arange(16) != j) for j in range(16) if j != i_col]) for y in yu])
    check("the gain and the smallest gain with one uncorrected family left out agree with a direct computation (scipy, 50 tables) ; the corrected family is never left out",
          moved_u.sum() == 1 and moved_u[i_col] and np.allclose(g_d, hand_d) and np.allclose(g_min, hand_min) and np.any(g_min < g_d - 1e-6))
    y_one = simulate(rng, xc, design["fam"], PLANT_R, 1)[0]
    fam_mean = lambda v: np.array([np.mean([v[k] for k, n in enumerate(design["names"]) if FAMILY[n] == f]) for f in design["fam_names"]])
    rg = real_gain(design, CORRECTIONS[0], y_one)
    check("the real gain is computed on the 16 family means, by rank",
          abs(rg[2] - spearmanr(fam_mean(y_one), fam_mean(design["x"]))[0]) < 1e-12 and abs(rg[3] - spearmanr(fam_mean(y_one), fam_mean(xc))[0]) < 1e-12
          and abs(rg[0] - (rg[3] - rg[2])) < 1e-12)
    d0_, _ = gains(simulate(np.random.default_rng(1), design["x"], design["fam"], PLANT_R, N_NULL) @ A.T, xr_u, xc_u, moved_u)
    a_n1 = assess(design, CORRECTIONS[0], np.random.default_rng(1))
    check("the null bar is the 95th centile of the null gains (same draws recomputed)", abs(a_n1["q95"] - float(np.quantile(d0_, 0.95))) < 1e-12)
    a_n2 = assess(design, CORRECTIONS[1], rng)
    check("on the invented table the null world is flagged in at most 10 % of the tables for the registered corrections N1 and N2", a_n1["false"] <= 0.10 and a_n2["false"] <= 0.10)

    calls = []

    def loader(t):
        def f():
            calls.append(1)
            return parse_risk(t)
        return f

    print("\n--- a planted world (risk follows T1), full run on an invented table ---")
    start = len(OUT)
    t_plant = synthetic_table(rng, risk_follows=T1)
    h, n_, s_, l_ = parse_design(t_plant)
    own = (float(corr_rows(np.log10(parse_risk(t_plant)), np.log10(l_))[0]), 0.03)
    res = analyse(t_plant, rng, corrections=[T1, T0], variants=[{"of": "T1", "rows": T1["rows"], "factor": 1e-2, "label": "factor 1/100"}], published=own, risk_loader=loader(t_plant))
    seg = OUT[start:]
    check("the planted correction is recovered: T1 CONFIRMED", res.get("T1") == "CONFIRMED")
    check("in the same run the invisible correction is 'cannot be seen', UNINFORMATIVE, and its real gain is not printed",
          res.get("T0") == "UNINFORMATIVE" and any("cannot be seen" in l and "T0" in l for l in seg) and not any(l.startswith("\nT0 — real table") for l in seg))
    check("the risk column was read once", len(calls) == 1)

    print("\n--- a null world (risk follows the raw count), full run on an invented table ---")
    t_null = synthetic_table(rng)
    own0 = (float(corr_rows(np.log10(parse_risk(t_null)), np.log10(parse_design(t_null)[3]))[0]), 0.03)
    res0 = analyse(t_null, rng, corrections=[T1], variants=[], published=own0)
    check("the null world is not flagged: T1 REFUTED", res0.get("T1") == "REFUTED")

    print("\n--- the binding gate: no visible correction, the risk column must stay unread ---")
    calls.clear()
    start = len(OUT)

    def forbidden():
        calls.append(1)
        raise AssertionError("the risk column was read behind a closed gate")

    res1 = analyse(t_plant, rng, corrections=[T0], variants=[], risk_loader=forbidden)
    seg = OUT[start:]
    check("closed gate: 'cannot be seen' printed, verdict UNINFORMATIVE, risk column not read, no real correlation printed",
          res1 == {"T0": "UNINFORMATIVE"} and len(calls) == 0 and any("cannot be seen" in l for l in seg) and not any("real table" in l or "K2" in l for l in seg))

    print("\n--- K2 fails (wrong published value): no verdict ; the FAIL line is expected ---")
    start = len(OUT)
    res2 = analyse(t_plant, rng, corrections=[T1], variants=[], published=(0.10, 0.03))
    seg = OUT[start:]
    check("K2 failing gives 'E30: UNINFORMATIVE' and no verdict line", res2 == {} and seg[-1] == "E30: UNINFORMATIVE" and not any(l.startswith("T1 (") for l in seg))
    print("\n--- the risk column cannot be read: no verdict ; the FAIL line is expected ---")
    start = len(OUT)
    res3 = analyse(t_plant, rng, corrections=[T1], variants=[], published=own, risk_loader=lambda: np.array([1.0, -1.0]))
    check("an unreadable risk column gives 'E30: UNINFORMATIVE' and no verdict line", res3 == {} and OUT[-1] == "E30: UNINFORMATIVE" and not any(l.startswith("T1 (") for l in OUT[start:]))

    print("\n--- the gate at the bar: a power just under 80 % closes it, 80 % opens it (the power is set by hand here) ---")
    saved = globals()["assess"]
    try:
        opened = []
        for pw in (0.7995, 0.80):
            globals()["assess"] = lambda *a_, **k_: {"q95": 0.0, "power": pw, "positive": pw, "false": 0.05, "units": 16, "changed": 1, "agree": 0.9}
            opened.append(gate(design, T0, rng)["open"])
    finally:
        globals()["assess"] = saved
    check("the gate is closed at 79.95 % and open at 80 %", opened == [False, True])

    print("\n--- the table cannot be parsed, the checksum is wrong, or the run stops on an error: no verdict ; the FAIL lines are expected ---")
    start = len(OUT)
    res5 = analyse(t_plant.replace("\t1e7\t", "\tabc\t"), rng, corrections=[T1], variants=[])
    check("a count that is not a number gives a K1 FAIL line, 'E30: UNINFORMATIVE' and no verdict line",
          res5 == {} and OUT[-1] == "E30: UNINFORMATIVE" and OUT[-2].startswith("[FAIL] K1") and not any(l.startswith("T1 (") for l in OUT[start:]))
    raw = t_plant.encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    start = len(OUT)
    res6 = run(raw, rng, expected="0" * 64, corrections=[T1], variants=[])
    check("the whole run with a wrong checksum: title, K0 FAIL, 'E30: UNINFORMATIVE', nothing else",
          res6 == {} and OUT[start] == TITLE and OUT[start + 1].startswith("[FAIL] K0") and OUT[start + 2:] == ["E30: UNINFORMATIVE"])
    start = len(OUT)

    def broken(text, rng, **kw):
        raise RuntimeError("planted error")

    res7 = run(raw, rng, expected=sha, step=broken)
    check("the whole run with an error planted after K0: a K1 FAIL line, 'E30: UNINFORMATIVE', no verdict line",
          res7 == {} and OUT[-1] == "E30: UNINFORMATIVE" and OUT[-2].startswith("[FAIL] K1") and not any(" (" in l and l.endswith(("CONFIRMED", "REFUTED")) for l in OUT[start:]))
    start = len(OUT)
    res8 = run(raw, rng, expected=sha, corrections=[T1], variants=[], published=own)
    check("the whole run on a planted table, through the same entry as the real run: title, K0 PASS, T1 CONFIRMED as the last line",
          res8 == {"T1": "CONFIRMED"} and OUT[start] == TITLE and OUT[start + 1].startswith("[PASS] K0") and OUT[-1].startswith("T1 (") and OUT[-1].endswith(": CONFIRMED"))

    print("\n--- the registered corrections N1 and N2 on an invented table with the registered rows (the real counts are not used) ---")
    res4 = analyse(synthetic_table(rng, risk_follows=CORRECTIONS[1], r=PLANT_R), rng, published=(0.81, 1.0))
    check("the registered run prints one verdict line for N1 and one for N2, from the three allowed words",
          set(res4) == {"N1", "N2"} and all(v in ("CONFIRMED", "REFUTED", "UNINFORMATIVE") for v in res4.values())
          and sum(l.startswith("N1 (") for l in OUT) >= 1 and sum(l.startswith("N2 (") for l in OUT) >= 1)
    print("\nSELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    data = Path(sys.argv[1]).read_bytes()
    run(data, np.random.default_rng(SEED))
    (HERE.parent / "results" / "niche_count_log.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
