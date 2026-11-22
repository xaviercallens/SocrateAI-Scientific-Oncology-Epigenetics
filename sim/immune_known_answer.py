#!/usr/bin/env python3
"""E38 — immunodeficiency as a known answer for R-pop (published tables of transplant recipients and of people with HIV; no new data).

Pre-registration: protocol/PREREG-E38-immunodeficiency-known-answer.md

R-pop (docs/MODELE-RESEAU.md, section 5, stage 1): h_k(a) = h_k^M(a) (1 - s_k E(a)); under immunodeficiency E -> E_d the risk of site k
is multiplied by SIR_k = (1 - s_k E_d) / (1 - s_k). Nothing in this test is fitted to the deaths of this programme.

Part A (SPECIFIC: site by site). Between two immunodeficient populations P and Q, R-pop implies SIR_Q,k - 1 = lambda (SIR_P,k - 1) with one
lambda = (1 - E_Q) / (1 - E_P) for every site (the ratio of excess risks is the same for every site; E_P need not be known). A1 tests that
strict form against a model with no structure; A2 allows one generic, non-immune factor c for the population (SIR_Q = c (1 + lambda (SIR_P - 1)))
and asks whether the transplant table predicts the HIV table at all; V asks whether the virus-driven sites follow another lambda.
Part B (GENERIC and SPECIFIC: all cancer deaths). The death-weighted excess Gamma = sum_k w_k (SIR_k - 1) (E_d = 0) is the slope of the
all-cancer death hazard on E; with Warny et al. 2020 as a calibration of the lymphopenic deficit of E, and two stated links between the
lymphocyte count and E, it gives the effect per standard deviation that E37 should have seen.

Usage:  python3 -P sim/immune_known_answer.py --selftest
        python3 -P sim/immune_known_answer.py --check-table TABLE.psv     (transcription checks K0-K3 only ; prints, writes nothing)
        python3 -P sim/immune_known_answer.py TABLE.psv                   (one run ; log results/immune_known_answer_log.txt)
Nothing here is about a person, a diagnosis, a screening or a treatment.
"""
from __future__ import annotations

import hashlib
import os
import sys
import tempfile
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):       # one core
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402
from scipy.optimize import minimize, minimize_scalar  # noqa: E402
from scipy.special import xlogy  # noqa: E402
from scipy.stats import binom, chi2, f as fdist, norm, rankdata  # noqa: E402

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
OUT = []
LOG = "immune_known_answer_log.txt"
TABLE_SHA = "d99cb73948693c71b4e699ebee8822e6da8d7457d0eed6c8318c7e0fc95265a0"          # filled in at registration ; K0
SEED = 38
N_MC, N_BOOT, N_PERM, N_POWER, N_NULL = 20000, 2000, 10000, 200, 200
SIGMA_SITE = 0.30                                  # gate world: non-immune site factors, log-normal (an assumption)
GATE_POWER, ALPHA = 0.80, 0.05
LAM_MAX = 50.0
C_TAIL = float(norm.ppf(0.025))                    # Warny: lymphopenia = below the 2.5th percentile
PHI_C = float(norm.pdf(C_TAIL))                    # 0.0584
M_TAIL = PHI_C / 0.025                             # 2.338 = mean distance (in SD) of the lymphopenic group below the reference group
E_T_READOUT = 0.5                                  # read-out only: immune control left in transplant recipients
# what E37 and E25 printed (checked against their logs by K5)
E37 = {"a": -0.018, "lo": -0.101, "hi": 0.065, "lr": 0.18, "p20": 0.86, "p13": 0.32}
E37_LINE = "lymphocytes (number)                   [already seen]  development 1999-2004                  11414 adults,  568 cancer deaths : a = -0.018 [-0.101, +0.065]"
E37_GATE = "[PASS] G1 power gate of P1 (a new marker with 0.20 per standard deviation planted is kept, each of the 14 new markers in turn, 100 worlds): 0.86 (at least 0.80 needed) ; with 0.13 planted (50 worlds): 0.32"
E25 = {"a": -0.0260, "lr": 0.31}
E25_LINE = "H2 lymphocyte count on conversion (log, per SD)                    18695 adults,  619 cancer deaths : a = -0.0260 interval not given (likelihood ratio under 1) ; likelihood ratio 0.31"
DOC_NUMBERS = {"T_total": 2.10, "T_nhl": 7.54, "T_lung": 1.97, "H_total": 1.69}   # quoted in docs/MODELE-RESEAU.md before this test

# ---------------------------------------------------------------- the sites (fixed in the pre-registration, section 2)
OTHER = {"lung": ["T3_lung_kidney", "T3_lung_liver", "T3_lung_heart"],          # recipients of another organ (section 2, rule R1)
         "kidney": ["T3_kidney_liver", "T3_kidney_heart", "T3_kidney_lung"],
         "liver": ["T3_liver_kidney", "T3_liver_heart", "T3_liver_lung"]}
NONVIRAL = [("lung", OTHER["lung"], ["H_lung"]), ("prostate", ["T_prostate"], ["H_prostate"]),
            ("colorectum", ["T_colorectum"], ["H_colon", "H_rectum"]), ("breast", ["T_breast"], ["H_breast"]),
            ("kidney", OTHER["kidney"], ["H_kidney"]), ("melanoma", ["T_melanoma"], ["H_melanoma"]),
            ("thyroid", ["T_thyroid"], ["H_thyroid"]), ("bladder", ["T_bladder"], ["H_bladder"]),
            ("pancreas", ["T_pancreas"], ["H_pancreas"]), ("oral cavity, not HPV", ["T_oral_other"], ["H_oral_nonhpv"]),
            ("lip", ["T_lip"], ["H_lip"]), ("myeloma", ["T_plasma"], ["H_myeloma"]), ("larynx", ["T_larynx"], ["H_larynx"]),
            ("esophagus", ["T_esophagus"], ["H_esophagus"]), ("uterus", ["T_uterus"], ["H_uterus"]),
            ("soft tissue", ["T_softtissue"], ["H_softtissue"]), ("salivary gland", ["T_salivary"], ["H_salivary"]),
            ("ovary", ["T_ovary"], ["H_ovary"]), ("small intestine", ["T_smallint"], ["H_smallint"]),
            ("brain", ["T_brain"], ["H_brain"]), ("testis", ["T_testis"], ["H_testis"]),
            ("intrahepatic bile duct", ["T_ihbd"], ["H_ihbd"]), ("gallbladder", ["T_gallbladder"], ["H_gallbladder"]),
            ("bones and joints", ["T_bones"], ["H_bones"]), ("mesothelioma", ["T_mesothelioma"], ["H_mesothelioma"]),
            ("myeloid leukaemias", ["T_aml", "T_cml", "T_acute_mono"], ["H_myeloid"])]
VIRAL = [("NHL", ["T_nhl"], ["H_adnhl", "H_nadnhl"]), ("Kaposi sarcoma", ["T_ks"], ["H_ks"]),
         ("Hodgkin lymphoma", ["T_hodgkin"], ["H_hodgkin"]), ("liver", OTHER["liver"], ["H_liver"]),
         ("anus", ["T_anus"], ["H_anus"]), ("cervix", ["T_cervix"], ["H_cervix"]), ("vulva", ["T_vulva"], ["H_vulva"]),
         ("vagina", ["T_vagina"], ["H_vagina"]), ("penis", ["T_penis"], ["H_penis"]),
         ("oropharynx (HPV)", ["T_oropharynx"], ["H_oral_hpv"])]
AMBIGUOUS = [("stomach", ["T_stomach"], ["H_stomach"]), ("nasopharynx", ["T_nasopharynx"], ["H_nasopharynx"])]
ALL_RECIPIENTS = {"lung": ["T_lung"], "kidney": ["T_kidney"], "liver": ["T_liver"]}
# Part B: death sites of Ward et al. 2019 (Annual Report to the Nation), Table 2 -> rows of the two SIR tables ; last field: haematological
DEATHS = [("lung", ["D_lung_m", "D_lung_f"], OTHER["lung"], ["H_lung"], False),
          ("prostate", ["D_prostate_m"], ["T_prostate"], ["H_prostate"], False),
          ("colon and rectum", ["D_colorectum_m", "D_colorectum_f"], ["T_colorectum"], ["H_colon", "H_rectum"], False),
          ("pancreas", ["D_pancreas_m", "D_pancreas_f"], ["T_pancreas"], ["H_pancreas"], False),
          ("liver and intrahepatic bile duct", ["D_liver_m", "D_liver_f"], OTHER["liver"] + ["T_ihbd"], ["H_liver", "H_ihbd"], False),
          ("leukaemia", ["D_leukemia_m", "D_leukemia_f"], ["T_aml", "T_cml", "T_cll", "T_all_leuk", "T_acute_other", "T_acute_mono"], ["H_myeloid"], True),
          ("urinary bladder", ["D_bladder_m", "D_bladder_f"], ["T_bladder"], ["H_bladder"], False),
          ("non-Hodgkin lymphoma", ["D_nhl_m", "D_nhl_f"], ["T_nhl"], ["H_adnhl", "H_nadnhl"], True),
          ("esophagus", ["D_esophagus_m", "D_esophagus_f"], ["T_esophagus"], ["H_esophagus"], False),
          ("kidney and renal pelvis", ["D_kidney_m", "D_kidney_f"], OTHER["kidney"] + ["T_renalpelvis"], ["H_kidney"], False),
          ("brain", ["D_brain_m", "D_brain_f"], ["T_brain"], ["H_brain"], False),
          ("stomach", ["D_stomach_m", "D_stomach_f"], ["T_stomach"], ["H_stomach"], False),
          ("myeloma", ["D_myeloma_m", "D_myeloma_f"], ["T_plasma"], ["H_myeloma"], True),
          ("oral cavity and pharynx", ["D_oral_m", "D_oral_f"], ["T_oropharynx", "T_oral_other", "T_salivary", "T_nasopharynx"],
           ["H_oral_hpv", "H_oral_nonhpv", "H_salivary", "H_nasopharynx"], False),
          ("melanoma", ["D_melanoma_m", "D_melanoma_f"], ["T_melanoma"], ["H_melanoma"], False),
          ("larynx", ["D_larynx_m"], ["T_larynx"], ["H_larynx"], False),
          ("soft tissue", ["D_softtissue_m", "D_softtissue_f"], ["T_softtissue"], ["H_softtissue"], False),
          ("bones and joints", ["D_bones_m"], ["T_bones"], ["H_bones"], False),
          ("breast", ["D_breast_f"], ["T_breast"], ["H_breast"], False),
          ("ovary", ["D_ovary_f"], ["T_ovary"], ["H_ovary"], False),
          ("corpus and uterus", ["D_uterus_f"], ["T_uterus"], ["H_uterus"], False),
          ("cervix", ["D_cervix_f"], ["T_cervix"], ["H_cervix"], False),
          ("gallbladder", ["D_gallbladder_f"], ["T_gallbladder"], ["H_gallbladder"], False)]
UNMAPPED_DEATH_ROWS = ["D_nonmelanoma_m"]
HIV_GROUPS = {"H_adc": ["H_ks", "H_adnhl", "H_cervix"],
              "H_vrnadc": ["H_oral_hpv", "H_anus", "H_liver", "H_merkel", "H_vagina", "H_vulva", "H_penis", "H_hodgkin"]}
T3_OF = {"T_nhl": ["T3_nhl_kidney", "T3_nhl_liver", "T3_nhl_heart", "T3_nhl_lung"], "T_lung": ["T3_lung_kidney", "T3_lung_liver", "T3_lung_heart", "T3_lung_lung"],
         "T_liver": ["T3_liver_kidney", "T3_liver_liver", "T3_liver_heart", "T3_liver_lung"], "T_kidney": ["T3_kidney_kidney", "T3_kidney_liver", "T3_kidney_heart", "T3_kidney_lung"]}

HEAD = ("E38 — IMMUNODEFICIENCY AS A KNOWN ANSWER FOR R-POP (published tables: transplant recipients, Engels et al. 2011 ; people with HIV, "
        "Hernandez-Ramirez et al. 2017 ; US cancer death rates, Ward et al. 2019 ; lymphopenia, Warny et al. 2020 ; read from a TRANSCRIPTION ; "
        "nothing fitted to the deaths of this programme ; E25 and E37 known beforehand ; no statement about a person)")


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the table
def read_table(path):
    """-> {row id: dict} ; numbers as floats (nan if empty), the printed strings kept for the rounding checks"""
    rows, header = {}, None
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("|")
        if header is None:
            header = f
            continue
        r = dict(zip(header, f))
        for k in ("observed", "expected", "value", "lo", "hi"):
            r["s_" + k] = r[k]
            r[k] = float(r[k]) if r[k] else float("nan")
        if r["row"] in rows:
            raise ValueError(f"row {r['row']} twice")
        rows[r["row"]] = r
    return rows


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def expected(r):
    """printed expected count, or observed / SIR where the authors do not print it"""
    return r["expected"] if not np.isnan(r["expected"]) else r["observed"] / r["value"]


def combine(rows, ids):
    """-> (observed, expected) of several rows taken together"""
    return float(sum(rows[i]["observed"] for i in ids)), float(sum(expected(rows[i]) for i in ids))


def site_data(rows, sites, override=None):
    """-> names, OT, ET, OH, EH (arrays) ; override: {site name: transplant rows} for a read-out"""
    names, d = [], []
    for name, t_ids, h_ids in sites:
        t_ids = (override or {}).get(name, t_ids)
        d.append(combine(rows, t_ids) + combine(rows, h_ids))
        names.append(name)
    a = np.array(d, float)
    return names, a[:, 0], a[:, 1], a[:, 2], a[:, 3]


def half_unit(s):
    return 0.5 * 10.0 ** (-len(s.split(".")[1])) if "." in s else 0.5


def poisson_ci(o):
    lo = chi2.ppf(0.025, 2 * o) / 2 if o > 0 else 0.0
    return lo, chi2.ppf(0.975, 2 * o + 2) / 2


def check_rows(rows):
    """K1, transcription arithmetic. -> (ok, list of failures, counts)"""
    bad, n = [], {"ratio": 0, "interval": 0, "sum": 0}
    for rid, r in rows.items():
        if r["kind"] != "SIR" or r["source"] not in ("engels2011", "hernandez2017"):
            continue
        o, v = r["observed"], r["value"]
        e = expected(r)
        if not np.isnan(r["expected"]):                                     # observed / expected = SIR within the rounding of the print
            tol = half_unit(r["s_value"]) + half_unit(r["s_expected"]) * o / e ** 2 + 1e-9
            n["ratio"] += 1
            if abs(o / e - v) > tol:
                bad.append(f"{rid}: {o:g}/{e:g} = {o / e:.3f}, printed {r['s_value']}")
        lo, hi = poisson_ci(o)                                              # the exact Poisson interval of the authors
        for got, s in ((lo / e, r["s_lo"]), (hi / e, r["s_hi"])):
            x = float(s)
            tol = 0.012 * x + half_unit(s) + half_unit(r["s_value"]) * x / v + (half_unit(r["s_expected"]) * x / e if r["s_expected"] else 0) + 1e-9
            n["interval"] += 1
            if abs(got - x) > tol:
                bad.append(f"{rid}: interval end {got:.3f}, printed {s}")
    t_rows = [r for r in rows.values() if r["source"] == "engels2011" and r["level"] == "row"]
    o_sum, e_sum = sum(r["observed"] for r in t_rows), sum(r["expected"] for r in t_rows)
    tot = rows["T_total"]
    n["sum"] += 2
    if o_sum != tot["observed"]:
        bad.append(f"Engels rows sum to {o_sum:g} cases, total printed {tot['observed']:g}")
    if abs(e_sum - tot["expected"]) > 0.05 * len(t_rows) + 0.05:
        bad.append(f"Engels rows sum to {e_sum:.1f} expected, total printed {tot['expected']:.1f}")
    for g, ids in HIV_GROUPS.items():
        n["sum"] += 2
        o, e = combine(rows, ids)
        if o != rows[g]["observed"]:
            bad.append(f"{g}: members sum to {o:g}, printed {rows[g]['observed']:g}")
        if abs(o / e - rows[g]["value"]) > 0.015 * rows[g]["value"] + half_unit(rows[g]["s_value"]):
            bad.append(f"{g}: members give SIR {o / e:.3f}, printed {rows[g]['s_value']}")
    h_rows = [r for r in rows.values() if r["source"] == "hernandez2017" and r["level"] == "row"]
    vun = sum(r["observed"] for r in h_rows if r["row"] not in sum(HIV_GROUPS.values(), []) and r["row"] != "H_poorly")
    n["sum"] += 3
    if vun != rows["H_vunadc"]["observed"]:
        bad.append(f"HIV virus-unrelated rows sum to {vun:g}, printed {rows['H_vunadc']['observed']:g}")
    if rows["H_vrnadc"]["observed"] + rows["H_vunadc"]["observed"] != rows["H_nadc"]["observed"]:
        bad.append("HIV: VRNADC + VUNADC is not NADC")
    if rows["H_adc"]["observed"] + rows["H_nadc"]["observed"] + rows["H_poorly"]["observed"] != rows["H_total"]["observed"]:
        bad.append("HIV: ADC + NADC + poorly specified is not all cancers")
    for main, subs in T3_OF.items():
        n["sum"] += 1
        if sum(rows[s]["observed"] for s in subs) > rows[main]["observed"]:
            bad.append(f"{main}: recipients of four organs exceed the row")
    for sex in ("m", "f"):
        n["sum"] += 1
        listed = sum(r["value"] for r in rows.values() if r["kind"] == "rate" and r["level"] == "row" and r["row"].endswith("_" + sex))
        if listed > rows["D_all_" + sex]["value"]:
            bad.append(f"death rates listed for sex {sex} sum to {listed:.1f}, above all sites")
    return not bad, bad, n


def needed_rows():
    ids = set(DOC_NUMBERS) | set(sum(HIV_GROUPS.values(), [])) | set(HIV_GROUPS) | set(UNMAPPED_DEATH_ROWS)
    ids |= {"H_vunadc", "H_nadc", "H_poorly", "D_all_m", "D_all_f", "W_nonhaem", "T_ks", "H_ks"}
    for sites in (NONVIRAL, VIRAL, AMBIGUOUS):
        for _, t, h in sites:
            ids |= set(t) | set(h)
    for v in list(ALL_RECIPIENTS.values()) + list(T3_OF.values()):
        ids |= set(v)
    for _, d, t, h, _ in DEATHS:
        ids |= set(d) | set(t) | set(h)
    return ids


def line_k0(got, want):
    ok = got == want
    say(f"[{'PASS' if ok else 'FAIL'}] K0 checksum of the transcription: sha256 {got[:16]}... ({'as registered' if ok else 'registered ' + want[:16] + '...'})")
    return ok


def line_k1(res):
    ok, bad, n = res
    say(f"[{'PASS' if ok else 'FAIL'}] K1 transcription arithmetic: {n['ratio']} ratios observed/expected, {n['interval']} interval ends against the exact Poisson "
        f"interval, {n['sum']} sums and totals ; failures: {len(bad)}" + ("" if ok else " ; " + " | ".join(bad[:6])))
    return ok


def line_k2(rows):
    miss = sorted(needed_rows() - set(rows))
    dup = len(set(tuple(t) for _, t, _ in NONVIRAL)) != len(NONVIRAL)
    ok = not miss and not dup and len(NONVIRAL) == 26 and len(VIRAL) == 10
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the registered sites resolve to rows of the table: {len(NONVIRAL)} virus-unrelated sites (26), {len(VIRAL)} virus-driven (10), "
        f"{len(AMBIGUOUS)} ambiguous, {len(DEATHS)} death sites ; missing rows: {', '.join(miss) if miss else 'none'}")
    return ok


def line_k3(rows, doc=DOC_NUMBERS):
    got = {k: rows[k]["value"] for k in doc}
    ok = all(abs(got[k] - doc[k]) < 1e-9 for k in doc) and rows["T_ks"]["value"] > 10 and rows["H_ks"]["value"] > 10 \
        and rows["D_all_m"]["value"] > rows["D_all_f"]["value"] > 0
    say(f"[{'PASS' if ok else 'FAIL'}] K3 orientation: the numbers quoted in docs/MODELE-RESEAU.md before this test are found (transplant all cancers {got['T_total']:.2f}, "
        f"NHL {got['T_nhl']:.2f}, lung {got['T_lung']:.2f} ; HIV all cancers {got['H_total']:.2f}) ; Kaposi sarcoma above 10 in both ({rows['T_ks']['value']:g}, {rows['H_ks']['value']:g})")
    return ok


def line_k5(texts):
    e37, e25 = texts
    ok = E37_LINE in e37 and E37_GATE in e37 and E25_LINE in e25
    say(f"[{'PASS' if ok else 'FAIL'}] K5 the numbers of this programme used here are printed in its logs: E37 lymphocytes a = {E37['a']:+.3f} [{E37['lo']:+.3f}, {E37['hi']:+.3f}], "
        f"power {E37['p20']:.2f} at 0.20 and {E37['p13']:.2f} at 0.13 (results/biomarker_panel_log.txt) ; E25 H2 a = {E25['a']:+.4f}, likelihood ratio {E25['lr']:.2f} "
        f"(results/coupling_loop_log.txt) : {'found' if ok else 'NOT found'}")
    return ok


# ---------------------------------------------------------------- Part A: the joint Poisson model of two SIR tables
def theta_hat(al, be, OT, ET, OH, EH):
    """for given (alpha, beta), the transplant SIR theta_k of each site that maximises the joint likelihood
    OT ~ Poisson(ET theta), OH ~ Poisson(EH (alpha + beta theta)) ; the log-likelihood is concave in theta: a root of a quadratic"""
    with np.errstate(all="ignore"):
        if be == 0:
            return np.where(al > 0, np.maximum(OT / ET, 1e-12), np.nan)
        a = -be * (ET + be * EH)
        b = be * (OT + OH) - al * (ET + be * EH)
        c = al * OT
        disc = b * b - 4 * a * c
        sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
        best, bestll = np.full(OT.shape, np.nan), np.full(OT.shape, -np.inf)
        for r in ((-b + sq) / (2 * a), (-b - sq) / (2 * a)):
            ok = np.isfinite(r) & (r > 0) & (al + be * r > 0)
            ll = np.where(ok, xlogy(OT, np.where(ok, r, 1)) - ET * r + xlogy(OH, np.where(ok, al + be * r, 1)) - EH * (al + be * r), -np.inf)
            take = ll > bestll
            best, bestll = np.where(take, r, best), np.where(take, ll, bestll)
        return best


def dev_terms(o, mu):
    with np.errstate(all="ignore"):
        return 2 * (xlogy(o, o) - xlogy(o, mu) - (o - mu))


def deviance(al, be, d):
    """deviance of the model (alpha, beta, theta profiled) against the saturated model (each site its own two SIR)"""
    OT, ET, OH, EH = d
    th = theta_hat(al, be, OT, ET, OH, EH)
    if not np.all(np.isfinite(th)):
        return np.inf
    v = float(np.sum(dev_terms(OT, ET * th) + dev_terms(OH, EH * (al + be * th))))
    return v if np.isfinite(v) else np.inf


def fit_strict(d):
    """R-pop with no other factor: SIR_HIV = 1 + lambda (theta - 1), lambda >= 0. -> (lambda, deviance)"""
    grid = np.concatenate([[0.0], np.logspace(-3, np.log10(LAM_MAX), 120)])
    dv = np.array([deviance(1 - g, g, d) for g in grid])
    i = int(np.argmin(dv))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    if hi > lo:
        r = minimize_scalar(lambda g: deviance(1 - g, g, d), bounds=(lo, hi), method="bounded", options={"xatol": 1e-7})
        if r.fun < dv[i]:
            return float(r.x), float(r.fun)
    return float(grid[i]), float(dv[i])


def fit_null(d):
    """no structure: theta_k free, one HIV SIR for every site. -> (alpha, deviance)"""
    OT, ET, OH, EH = d
    al = OH.sum() / EH.sum()
    return float(al), float(np.sum(dev_terms(OH, EH * al)))


def fit_generic(d, lam_start=None):
    """R-pop with one generic factor: SIR_HIV = alpha + beta theta (c = alpha + beta, lambda = beta / c). -> (alpha, beta, deviance)"""
    OT, ET, OH, EH = d
    a0, d0 = fit_null(d)
    starts = [(a0, 0.0)]
    if lam_start is not None:
        starts.append((1 - lam_start, lam_start))
    x, y = OT / ET, OH / EH
    bb = np.polyfit(x, y, 1)
    starts.append((float(bb[1]), float(bb[0])))
    best = (a0, 0.0, d0)
    for s in starts:
        if not np.isfinite(deviance(s[0], s[1], d)):
            continue
        r = minimize(lambda p: deviance(p[0], p[1], d), np.array(s, float), method="Nelder-Mead",
                     options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 4000})
        if r.fun < best[2]:
            best = (float(r.x[0]), float(r.x[1]), float(r.fun))
    return best


def perm_matrix(rng, k, n=N_PERM):
    return np.argsort(rng.random((n, k)), axis=1)


def spearman_perm(x, y, perms):
    """Spearman correlation and its one-sided permutation p-value (more positive than observed)"""
    rx, ry = rankdata(x), rankdata(y)
    rx, ry = (rx - rx.mean()) / np.sqrt(((rx - rx.mean()) ** 2).sum()), (ry - ry.mean()) / np.sqrt(((ry - ry.mean()) ** 2).sum())
    rho = float(rx @ ry)
    null = ry[perms] @ rx
    return rho, float((np.sum(null >= rho - 1e-12) + 1) / (len(perms) + 1))


def a2_rule(p_perm, beta, p_f):
    """A2 holds if (i) the one-sided permutation p of Spearman is under 0.05, (ii) beta > 0 and (iii) the F test p is under 0.05 (section 3)"""
    return bool(p_perm < ALPHA and beta > 0 and p_f < ALPHA)


def test_a2(d, perms):
    """A2: the transplant table predicts the HIV table (generic factor allowed). -> dict"""
    OT, ET, OH, EH = d
    k = len(OT)
    rho, p_perm = spearman_perm(OT / ET, OH / EH, perms)
    lam_s, _ = fit_strict(d)
    al, be, dg = fit_generic(d, lam_s)
    a0, dn = fit_null(d)
    phi = max(dg / (k - 2), 1.0)
    F = max(dn - dg, 0.0) / phi
    pF = float(fdist.sf(F, 1, k - 2))
    holds = a2_rule(p_perm, be, pF)
    return {"rho": rho, "p_perm": p_perm, "alpha": al, "beta": be, "D_gen": dg, "D_null": dn, "phi": phi, "F": F, "pF": pF, "holds": holds, "k": k}


def test_a1(d):
    lam, ds = fit_strict(d)
    k = len(d[0])
    p = float(chi2.sf(ds, k - 1))
    return {"lam": lam, "D": ds, "df": k - 1, "p": p, "holds": p > ALPHA}


def boot_lambda(rng, dv, dn, n=N_BOOT):
    """sites resampled within each group ; -> array of lambda_viral - lambda_unrelated"""
    out = np.empty(n)
    kv, kn = len(dv[0]), len(dn[0])
    for b in range(n):
        iv, i_n = rng.integers(0, kv, kv), rng.integers(0, kn, kn)
        out[b] = fit_strict(tuple(a[iv] for a in dv))[0] - fit_strict(tuple(a[i_n] for a in dn))[0]
    return out


def world_counts(rng, OT, ET, EH, theta, lam, c=1.0, sigma=SIGMA_SITE):
    """simulated table: transplant counts from theta ; HIV counts from c (1 + lambda (theta - 1)) times a log-normal site factor"""
    sir_h = c * np.maximum(1 + lam * (theta - 1), 1e-6) * np.exp(sigma * rng.standard_normal(len(theta)) - sigma ** 2 / 2)
    return rng.poisson(ET * theta).astype(float), ET, rng.poisson(EH * sir_h).astype(float), EH


def power_a2(rng, d, lam, perms, n=N_POWER):
    """gate G1: A2 holds in at least 80 % of worlds where R-pop with a generic factor holds, on the real expected counts"""
    OT, ET, OH, EH = d
    theta = np.maximum(OT / ET, 1e-3)
    hits = 0
    for _ in range(n):
        w = world_counts(rng, OT, ET, EH, theta, lam)
        hits += test_a2(w, perms)["holds"]
    return hits / n


def null_a2(rng, d, perms, n=N_NULL):
    """K4: HIV rows exchanged between sites ; -> number of loops where A2 holds"""
    OT, ET, OH, EH = d
    hits = 0
    for _ in range(n):
        hits += test_a2((OT, ET) + shuffle_hiv(rng, OH, EH), perms)["holds"]
    return hits


def shuffle_hiv(rng, OH, EH):
    """K4: the HIV rows (observed and expected together) exchanged at random between the sites"""
    p = rng.permutation(len(OH))
    return OH[p], EH[p]


def null_limit(n):
    return int(binom.ppf(0.99, n, ALPHA))


# ---------------------------------------------------------------- Part B: death-weighted sensitivity and the effect per SD
def death_sites(rows):
    """-> list of (name, rate, T rows, H rows, haem) and the unmapped rate"""
    out = [(n, sum(rows[i]["value"] for i in d), t, h, hm) for n, d, t, h, hm in DEATHS]
    total = rows["D_all_m"]["value"] + rows["D_all_f"]["value"]
    return out, total - sum(o[1] for o in out)


def excess(o, e):
    """R-pop cannot give SIR < 1 (s_k = 1 - 1/SIR_k in [0, 1)) ; an SIR below 1 counts as no excess"""
    return np.maximum(o / e - 1.0, 0.0)


def gamma_of(w, ex, e_d=0.0):
    """Gamma = slope of the all-cancer hazard on E at E = 1: sum_k w_k s_k / (1 - s_k) with s_k from SIR_k at E_d"""
    return float(np.sum(w * ex)) / (1.0 - e_d)


def link_l1(gamma_all, d_e):
    """linear link: E rises linearly with the standardised log lymphocyte count ; the lymphopenic group lies M_TAIL SD below the reference"""
    return -(np.minimum(d_e, 1.0) / M_TAIL) * gamma_all


def link_l2(gamma_all, d_e):
    """tail link: E is lower only below the 2.5th percentile ; the per-SD coefficient a straight line would find"""
    return -PHI_C * np.log1p(np.minimum(d_e, 1.0) * gamma_all)


def delta_e(hr, gamma_nh):
    """deficit of E of the lymphopenic group needed for Warny's hazard ratio: HR = 1 + dE Gamma (exact under R-pop)"""
    return (hr - 1.0) / gamma_nh if gamma_nh > 0 else np.inf


def part_b_draws(rows, rng, n=N_MC):
    """Monte Carlo over the observed counts (Jeffreys gamma) and Warny's interval. -> dict of arrays, and the point values"""
    sites, unm = death_sites(rows)
    rate = np.array([s[1] for s in sites])
    haem = np.array([s[4] for s in sites])
    w_all, w_nh = rate / rate.sum(), np.where(haem, 0, rate) / rate[~haem].sum()
    w_r = rows["W_nonhaem"]
    se = (np.log(w_r["hi"]) - np.log(w_r["lo"])) / (2 * norm.ppf(0.975))
    hr = np.concatenate([[w_r["value"]], np.exp(np.log(w_r["value"]) + se * rng.standard_normal(n))])

    def draw(ids, src_draw):
        o = np.array([rows[i]["observed"] for i in ids])
        e = sum(expected(rows[i]) for i in ids)
        g = rng.gamma(o[:, None] + 0.5, 1.0, (len(o), n)) if src_draw else None
        return np.concatenate([[o.sum()], g.sum(0)]) / e

    sir_t = np.array([draw(s[2], True) for s in sites])            # sites x (1 + n) ; column 0 = observed
    sir_h = np.array([draw(s[3], True) for s in sites])
    tot_t = draw(["T_total"], True)
    tot_h = draw(["H_total"], True)
    ex_t, ex_h = np.maximum(sir_t - 1, 0), np.maximum(sir_h - 1, 0)
    res = {"hr": hr, "w_all": w_all, "w_nh": w_nh, "sir_t": sir_t[:, 0], "sir_h": sir_h[:, 0], "unmapped": unm, "rate": rate}
    res["G_all_S"] = (w_all[:, None] * ex_t).sum(0)
    res["G_nh_S"] = (w_nh[:, None] * ex_t).sum(0)
    res["G_all_G"] = res["G_nh_G"] = tot_t - 1
    res["G_all_HS"] = (w_all[:, None] * ex_h).sum(0)
    res["G_all_HG"] = tot_h - 1
    for tag in ("S", "G"):
        de = (hr - 1) / res["G_nh_" + tag]
        res["dE_" + tag] = de
        res["L1_" + tag] = link_l1(res["G_all_" + tag], de)          # the same functions as the hand checks of the self-test (audit)
        res["L2_" + tag] = link_l2(res["G_all_" + tag], de)
    return res


def ci95(x):
    return float(np.percentile(x[1:], 2.5)), float(np.percentile(x[1:], 97.5))


def verdict_b(lo, hi, e37=E37):
    """REFUTED if the predicted interval lies below E37's interval ; SURVIVES if it lies inside it ; UNINFORMATIVE otherwise"""
    if hi < e37["lo"]:
        return "REFUTED"
    if lo >= e37["lo"] and hi <= e37["hi"]:
        return "SURVIVES"
    return "UNINFORMATIVE"


def verdict_w(lo, hi):
    if hi < 1:
        return "CONFIRMED"
    if lo > 1:
        return "REFUTED"
    return "UNINFORMATIVE"


# ---------------------------------------------------------------- printed lines
def fmt_sites(names, d):
    OT, ET, OH, EH = d
    return " ; ".join(f"{n} {o1 / e1:.2f}/{o2 / e2:.2f}" for n, o1, e1, o2, e2 in zip(names, OT, ET, OH, EH))


def line_gate(p, lam, n=N_POWER):
    ok = p >= GATE_POWER
    say(f"[{'PASS' if ok else 'FAIL'}] G1 power gate of A2 ({n} worlds on the real expected counts: transplant SIR as printed, HIV SIR = 1 + {lam:.3f} (SIR - 1) "
        f"(the generic lambda) times a log-normal site factor of {SIGMA_SITE:.2f}): {p:.2f} (at least {GATE_POWER:.2f} needed)")
    return ok


def line_k4(hits, n):
    lim = null_limit(n)
    ok = hits <= lim
    say(f"[{'PASS' if ok else 'FAIL'}] K4 null loops (HIV rows exchanged between the virus-unrelated sites, {n} loops): A2 holds in {hits} (limit {lim}, the 99th percentile of a count at a rate of 5 %)")
    return ok


def verdict_a1(r):
    v = "CONFIRMED" if r["holds"] else "REFUTED"
    say(f"A1 (strict R-pop on the {r['df'] + 1} virus-unrelated sites: one lambda, no other factor, SIR_HIV - 1 = lambda (SIR_transplant - 1) ; deviance against the saturated "
        f"model {r['D']:.1f} on {r['df']} degrees of freedom, p = {r['p']:.2g} (more than {ALPHA:.2f} needed) ; lambda = {r['lam']:.3f}): {v}")
    return v


def verdict_a2(r, gate_ok):
    if not gate_ok:
        v = "UNINFORMATIVE"
    else:
        v = "CONFIRMED" if r["holds"] else "REFUTED"
    c = r["alpha"] + r["beta"]
    lam = r["beta"] / c if c != 0 else float("nan")
    say(f"A2 (with one generic factor c, the transplant table predicts the HIV table, {r['k']} virus-unrelated sites: Spearman {r['rho']:+.3f}, one-sided permutation p = {r['p_perm']:.4f} "
        f"(under {ALPHA:.2f} needed) ; beta = {r['beta']:+.3f} (above 0 needed), deviance {r['D_null']:.1f} with no structure against {r['D_gen']:.1f}, dispersion {r['phi']:.2f}, "
        f"F = {r['F']:.2f}, p = {r['pF']:.2g} (under {ALPHA:.2f} needed) ; c = {c:.3f}, lambda = {lam:.3f}): {v}")
    return v


def v_rule(diffs):
    """V: CONFIRMED if the 2.5th percentile of the resampled difference is above 0 ; REFUTED otherwise. -> (verdict, lo, hi)"""
    lo, hi = float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))
    return ("CONFIRMED" if lo > 0 else "REFUTED"), lo, hi


def verdict_v(lv, ln, diffs):
    v, lo, hi = v_rule(diffs)
    say(f"V (the virus-driven sites follow a larger lambda than the virus-unrelated ones: lambda {lv:.3f} on {len(VIRAL)} virus-driven sites, {ln:.3f} on {len(NONVIRAL)} "
        f"virus-unrelated ; difference, sites resampled {len(diffs)} times, 95 % interval [{lo:+.3f}, {hi:+.3f}] (above 0 needed)): {v}")
    return v


def lines_generic_specific_a(rows, dn, dv, lam_n, lam_v):
    lam_gen = (rows["H_total"]["value"] - 1) / (rows["T_total"]["value"] - 1)
    agg = lambda d: (d[2].sum() / d[3].sum() - 1) / (d[0].sum() / d[1].sum() - 1)     # noqa: E731
    d_gen = deviance(1 - lam_gen, lam_gen, dn)
    _, d_best = fit_strict(dn)
    say(f"  GENERIC against SPECIFIC (Part A): generic lambda from the all-cancer SIRs ({rows['H_total']['value']:.2f} - 1) / ({rows['T_total']['value']:.2f} - 1) = {lam_gen:.3f} ; "
        f"from the summed virus-unrelated sites {agg(dn):.3f}, virus-driven {agg(dv):.3f} ; fitted site by site: virus-unrelated {lam_n:.3f}, virus-driven {lam_v:.3f} ; "
        f"on the virus-unrelated sites the generic lambda costs {d_gen - d_best:.1f} units of deviance against the fitted one")
    return lam_gen


def lines_sites(names, d, title):
    say(f"  {title} (transplant SIR / HIV SIR): {fmt_sites(names, d)}")


def lines_readouts_a(rows, perms):
    names, *d = site_data(rows, NONVIRAL, ALL_RECIPIENTS)
    r1, r2 = test_a1(tuple(d)), test_a2(tuple(d), perms)
    say(f"  read-out, all recipients for lung, kidney and liver (not rule R1): A1 lambda {r1['lam']:.3f}, deviance {r1['D']:.1f}, p = {r1['p']:.2g} ; "
        f"A2 Spearman {r2['rho']:+.3f}, p = {r2['p_perm']:.4f}, beta {r2['beta']:+.3f}, F p = {r2['pF']:.2g} : {'holds' if r2['holds'] else 'does not hold'}")
    names, *d = site_data(rows, AMBIGUOUS)
    lines_sites(names, tuple(d), "read-out, ambiguous sites (in neither group)")


def lines_b(res):
    say(f"  death sites (Ward et al. 2019, Table 2, sum of the male and female rates, per 100,000): {len(res['rate'])} mapped, {res['rate'].sum():.1f} ; "
        f"not mapped {res['unmapped']:.1f} (of which non-melanoma skin and the cancers not listed)")
    say("  " + " ; ".join(f"{n} w {w:.3f} SIR {t:.2f}/{h:.2f}" for (n, *_), w, t, h in zip(DEATHS, res["w_all"], res["sir_t"], res["sir_h"])))
    for tag, txt in (("G_all_S", "SPECIFIC, transplant, all cancer deaths"), ("G_nh_S", "SPECIFIC, transplant, deaths other than haematological"),
                     ("G_all_G", "GENERIC, transplant all-cancer SIR - 1"), ("G_all_HS", "read-out: SPECIFIC, HIV, all cancer deaths"),
                     ("G_all_HG", "read-out: GENERIC, HIV all-cancer SIR - 1")):
        lo, hi = ci95(res[tag])
        say(f"  Gamma ({txt}; E_d = 0): {res[tag][0]:.3f} [{lo:.3f}, {hi:.3f}]")
    g, gn = res["G_all_S"][0], res["G_nh_S"][0]
    rest0 = g * res["rate"].sum() / (res["rate"].sum() + res["unmapped"])
    rest1 = (g * res["rate"].sum() + res["unmapped"] * (res["G_all_G"][0])) / (res["rate"].sum() + res["unmapped"])
    say(f"  read-outs: unmapped deaths given no excess {rest0:.3f}, given the all-cancer excess {rest1:.3f} ; with E_T = {E_T_READOUT:.1f} instead of 0, Gamma doubles: "
        f"{g / (1 - E_T_READOUT):.3f} (all), {gn / (1 - E_T_READOUT):.3f} (not haematological)")


def line_w(res):
    out = {}
    for tag, txt in (("S", "SPECIFIC"), ("G", "GENERIC")):
        lo, hi = ci95(res["dE_" + tag])
        out[tag] = verdict_w(lo, hi)
        if tag == "S":
            say(f"W (Warny's lymphopenia hazard ratio for death from a cancer other than haematological, {res['hr'][0]:.2f}, fits under R-pop's immune ceiling, "
                f"{txt}: deficit of E needed {res['dE_S'][0]:.3f} [{lo:.3f}, {hi:.3f}] (under 1 needed)): {out[tag]}")
        else:
            say(f"  read-out, {txt}: deficit of E needed {res['dE_G'][0]:.3f} [{lo:.3f}, {hi:.3f}] : {out[tag].lower()}")
    return out["S"]


def lines_e25():
    se = abs(E25["a"]) / np.sqrt(E25["lr"])
    say(f"  read-out, E25 H2 (cell model, on conversion; interval derived here from the printed likelihood ratio, not printed by E25): a = {E25['a']:+.4f} "
        f"[{E25['a'] - 1.96 * se:+.3f}, {E25['a'] + 1.96 * se:+.3f}]")


def verdicts_b(res):
    out = {}
    for tag, txt in (("S", "SPECIFIC (death-weighted site SIRs)"), ("G", "GENERIC (all-cancer SIR)")):
        for link, ltxt in (("L1", "linear link"), ("L2", "tail link")):
            x = res[f"{link}_{tag}"]
            lo, hi = ci95(x)
            v = verdict_b(lo, hi)
            out[f"{link}_{tag}"] = v
            name = f"B{link[1]}-{tag}"
            say(f"{name} (R-pop, {txt}, {ltxt}, calibrated on Warny: predicted effect of lymphocytes on death from cancer {x[0]:+.3f} per SD [{lo:+.3f}, {hi:+.3f}] ; "
                f"E37 printed {E37['a']:+.3f} [{E37['lo']:+.3f}, {E37['hi']:+.3f}], power {E37['p20']:.2f} at 0.20 and {E37['p13']:.2f} at 0.13 ; "
                f"REFUTED if the predicted interval lies below {E37['lo']:+.3f}, SURVIVES if it lies inside E37's interval): {v}")
    return out


def stop(why):
    say(f"E38: UNINFORMATIVE ({why}) ; no verdict line")


# ---------------------------------------------------------------- the run
def analyse(path, rng, logs, want_sha=TABLE_SHA, doc=DOC_NUMBERS, n_power=N_POWER, n_null=N_NULL, n_boot=N_BOOT, n_mc=N_MC, n_perm=N_PERM, calls=None):
    """the whole test on one table. -> dict of verdicts (empty if a safeguard fails)"""
    res = {}
    rows = read_table(path)
    ok = line_k0(sha(path), want_sha)
    ok = line_k1(check_rows(rows)) and ok
    ok = line_k2(rows) and ok
    if not ok:
        stop("a safeguard of the table failed")
        return res
    ok = line_k3(rows, doc) and line_k5(logs)
    if not ok:
        stop("a safeguard failed")
        return res
    names_n, *dn = site_data(rows, NONVIRAL)
    names_v, *dv = site_data(rows, VIRAL)
    dn, dv = tuple(dn), tuple(dv)
    perms = perm_matrix(rng, len(NONVIRAL), n_perm)
    lam_gen = (rows["H_total"]["value"] - 1) / (rows["T_total"]["value"] - 1)
    gate = line_gate(power_a2(rng, dn, lam_gen, perms, n_power), lam_gen, n_power)
    if not line_k4(null_a2(rng, dn, perms, n_null), n_null):
        stop("K4 failed")
        return res
    if calls is not None:
        calls.append("A")
    lines_sites(names_n, dn, f"{len(NONVIRAL)} virus-unrelated sites")
    lines_sites(names_v, dv, f"{len(VIRAL)} virus-driven sites")
    r1 = test_a1(dn)
    res["A1"] = verdict_a1(r1)
    res["A2"] = verdict_a2(test_a2(dn, perms), gate)
    lam_v = fit_strict(dv)[0]
    res["V"] = verdict_v(lam_v, r1["lam"], boot_lambda(rng, dv, dn, n_boot))
    lines_generic_specific_a(rows, dn, dv, r1["lam"], lam_v)
    lines_readouts_a(rows, perms)
    if calls is not None:
        calls.append("B")
    b = part_b_draws(rows, rng, n_mc)
    lines_b(b)
    res["W"] = line_w(b)
    lines_e25()
    res.update(verdicts_b(b))
    return res


def guarded(fn):
    try:
        fn()
        return 0
    except (Exception, KeyboardInterrupt) as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        stop("the run stopped on an error ; any verdict line printed above it is void")
        return 1


def claim(log):
    """one run only: the log is created at the start of the real run ; a run that finds it there refuses to start"""
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E38 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


def read_logs(results):
    return tuple((results / n).read_text() if (results / n).exists() else "" for n in ("biomarker_panel_log.txt", "coupling_loop_log.txt"))


# ---------------------------------------------------------------- self-test (simulated tables only)
def fake_table(rng, theta_n=None, theta_v=None, lam_n=0.4, lam_v=2.0, c=1.0, sigma=0.0, indep=False, inverse=False, corrupt=None, e_scale=1.0):
    """a made-up table in the schema of the transcription, with every registered row and arithmetic that holds by construction"""
    lines = ["# simulated table for the self-test", "source|pmid|doi|location|row|label|sex|level|observed|expected|value|lo|hi|kind|note"]
    eT, eH = {}, {}
    ids_t = sorted({i for i in needed_rows() if i.startswith(("T_", "T3_"))} | {"T_skin_nonepi", "T_misc", "T_poorly", "T_biliary_other", "T_eye"})
    sir_t, sir_h = {}, {}
    k_n = len(NONVIRAL)
    th_n = theta_n if theta_n is not None else np.exp(rng.normal(0.4, 0.5, k_n))
    th_v = theta_v if theta_v is not None else np.exp(rng.normal(1.5, 0.8, len(VIRAL)))
    th_v = np.array(th_v, float)
    th_v[[n for n, _, _ in VIRAL].index("Kaposi sarcoma")] = 30.0          # K3 asks for Kaposi sarcoma above 10
    for group, th, lam in ((NONVIRAL, th_n, lam_n), (VIRAL, th_v, lam_v)):
        for (name, t_ids, h_ids), t in zip(group, th):
            if indep:
                h = np.exp(rng.normal(0.0, 0.5))
            elif inverse:
                h = c * max(1 - 0.5 * (t - 1), 0.05)
            else:
                h = c * max(1 + lam * (t - 1), 1e-3) * np.exp(sigma * rng.standard_normal() - sigma ** 2 / 2)
            for i in t_ids:
                sir_t[i] = t
            if name == "Kaposi sarcoma":
                h = max(h, 12.0)
            for i in h_ids:
                sir_h[i] = h
    lines_t = []
    for i in ids_t:
        if i == "T_total":
            continue
        e = round(float(rng.uniform(20, 300)) * e_scale, 1)
        s = sir_t.get(i, float(np.exp(rng.normal(0.3, 0.3))))
        eT[i] = (int(rng.poisson(e * s)) or 1, e)
    for main, subs in T3_OF.items():                       # the organ rows add up to less than the row
        o_sub = sum(eT[s][0] for s in subs)
        if eT[main][0] < o_sub:
            eT[main] = (o_sub + int(rng.integers(5, 40)), eT[main][1])
    for i, (o, e) in eT.items():
        lo, hi = poisson_ci(o)
        lvl = "sub" if i.startswith("T3_") else "row"
        lines_t.append(f"engels2011|0|x|Table 2|{i}|{i}|all|{lvl}|{o}|{e:.1f}|{o / e:.4f}|{lo / e:.4f}|{hi / e:.4f}|SIR|")
    rows_t = [(o, e) for i, (o, e) in eT.items() if not i.startswith("T3_")]
    O, E = sum(o for o, _ in rows_t), sum(e for _, e in rows_t)
    lo, hi = poisson_ci(O)
    lines_t.append(f"engels2011|0|x|Table 2|T_total|Total|all|group|{O}|{E:.1f}|{O / E:.4f}|{lo / E:.4f}|{hi / E:.4f}|SIR|")
    ids_h = sorted({i for i in needed_rows() if i.startswith("H_")} - set(HIV_GROUPS) - {"H_total", "H_vunadc", "H_nadc"})
    for i in ids_h:
        e = float(rng.uniform(20, 400)) * e_scale
        s = sir_h.get(i, float(np.exp(rng.normal(0.0, 0.3))))
        o = int(rng.poisson(e * s)) or 1
        eH[i] = (o, o / round(o / e, 4))
    def hline(i, lvl, o, e):
        lo, hi = poisson_ci(o)
        return f"hernandez2017|0|x|Table 2|{i}|{i}|all|{lvl}|{o}||{o / e:.4f}|{lo / e:.4f}|{hi / e:.4f}|SIR|"
    lines_h = [hline(i, "row", *eH[i]) for i in ids_h]
    grp = {g: (sum(eH[m][0] for m in ms), sum(eH[m][1] for m in ms)) for g, ms in HIV_GROUPS.items()}
    vun_ids = [i for i in ids_h if i not in sum(HIV_GROUPS.values(), []) and i != "H_poorly"]
    grp["H_vunadc"] = (sum(eH[i][0] for i in vun_ids), sum(eH[i][1] for i in vun_ids))
    grp["H_nadc"] = (grp["H_vrnadc"][0] + grp["H_vunadc"][0], grp["H_vrnadc"][1] + grp["H_vunadc"][1])
    grp["H_total"] = (grp["H_adc"][0] + grp["H_nadc"][0] + eH["H_poorly"][0], grp["H_adc"][1] + grp["H_nadc"][1] + eH["H_poorly"][1])
    lines_h += [hline(g, "group", o, e) for g, (o, e) in grp.items()]
    lines_d = []
    for i in sorted(i for i in needed_rows() if i.startswith("D_") and not i.startswith("D_all")):
        lines_d.append(f"ward2019|0|x|Table 2|{i}|{i}|{'male' if i.endswith('_m') else 'female'}|row|||{rng.uniform(0.5, 40):.1f}|||rate|")
    tot_m = sum(float(x.split("|")[10]) for x in lines_d if x.split("|")[4].endswith("_m")) + 20
    tot_f = sum(float(x.split("|")[10]) for x in lines_d if x.split("|")[4].endswith("_f")) + 15
    tot_m = max(tot_m, tot_f + 25)                                         # K3 asks for the male rate above the female rate
    lines_d += [f"ward2019|0|x|Table 2|D_all_m|All sites|male|group|||{tot_m:.1f}|||rate|", f"ward2019|0|x|Table 2|D_all_f|All sites|female|group|||{tot_f:.1f}|||rate|"]
    lines_w = ["warny2020|0|x|Abstract|W_nonhaem|w|all|row|||1.67|1.42|1.97|HR|"]
    text = "\n".join(lines + lines_t + lines_h + lines_d + lines_w) + "\n"
    if corrupt:
        text = corrupt(text)
    return text


def write_fake(tmp, name, text):
    p = Path(tmp) / name
    p.write_text(text)
    return p


def fake_logs(ok=True):
    return (E37_LINE + " (rate x 0.98)\n" + E37_GATE + " ; read\n", E25_LINE + " (bar 6.24)\n") if ok else ("", "")


def doc_of(rows):
    """the four quoted numbers as they stand in a made-up table (K3 then passes on it)"""
    return {k: rows[k]["value"] for k in DOC_NUMBERS}


def audit_checks(ok, tmp, p, rows, doc):
    """checks added by the independent audit of 2026-11-22 (no rule, bar or seed changed): the registered structure typed again from the
    pre-registration, the orientation of the two tables, degrees of freedom, each clause of A2 and V, the K4 shuffle, the K4 stop, the
    E25 read-out, the argument checks, and the Part B algebra"""
    fs = frozenset
    r1 = {"lung": ["T3_lung_kidney", "T3_lung_liver", "T3_lung_heart"], "kidney": ["T3_kidney_liver", "T3_kidney_heart", "T3_kidney_lung"],
          "liver": ["T3_liver_kidney", "T3_liver_heart", "T3_liver_lung"]}
    one = lambda *x: [(fs(["T_" + a]), fs(["H_" + a])) for a in x]                                         # noqa: E731
    reg_n = set(one("prostate", "breast", "melanoma", "thyroid", "bladder", "pancreas", "lip", "larynx", "esophagus", "uterus", "softtissue",
                    "salivary", "ovary", "smallint", "brain", "testis", "ihbd", "gallbladder", "bones", "mesothelioma"))
    reg_n |= {(fs(r1["lung"]), fs(["H_lung"])), (fs(r1["kidney"]), fs(["H_kidney"])), (fs(["T_colorectum"]), fs(["H_colon", "H_rectum"])),
              (fs(["T_oral_other"]), fs(["H_oral_nonhpv"])), (fs(["T_plasma"]), fs(["H_myeloma"])),
              (fs(["T_aml", "T_cml", "T_acute_mono"]), fs(["H_myeloid"]))}
    reg_v = set(one("ks", "hodgkin", "anus", "cervix", "vulva", "vagina", "penis"))
    reg_v |= {(fs(["T_nhl"]), fs(["H_adnhl", "H_nadnhl"])), (fs(r1["liver"]), fs(["H_liver"])), (fs(["T_oropharynx"]), fs(["H_oral_hpv"]))}
    got = lambda g: {(fs(t), fs(h)) for _, t, h in g}                                                    # noqa: E731
    ok["audit: the 26 virus-unrelated sites and their rows are those registered (rule R1 for lung and kidney)"] = got(NONVIRAL) == reg_n and len(NONVIRAL) == 26
    ok["audit: the 10 virus-driven sites and their rows are those registered (rule R1 for liver)"] = got(VIRAL) == reg_v and len(VIRAL) == 10
    used_a = set().union(*[t | h for t, h in reg_n | reg_v])
    ok["audit: stomach and nasopharynx in neither group, printed apart"] = (got(AMBIGUOUS) == set(one("stomach", "nasopharynx"))
                                                                           and not used_a & {"T_stomach", "H_stomach", "T_nasopharynx", "H_nasopharynx"})
    reg_d = {(fs(["D_lung_m", "D_lung_f"]), fs(r1["lung"]), fs(["H_lung"]), False), (fs(["D_prostate_m"]), fs(["T_prostate"]), fs(["H_prostate"]), False),
             (fs(["D_colorectum_m", "D_colorectum_f"]), fs(["T_colorectum"]), fs(["H_colon", "H_rectum"]), False),
             (fs(["D_pancreas_m", "D_pancreas_f"]), fs(["T_pancreas"]), fs(["H_pancreas"]), False),
             (fs(["D_liver_m", "D_liver_f"]), fs(r1["liver"] + ["T_ihbd"]), fs(["H_liver", "H_ihbd"]), False),
             (fs(["D_leukemia_m", "D_leukemia_f"]), fs(["T_aml", "T_cml", "T_cll", "T_all_leuk", "T_acute_other", "T_acute_mono"]), fs(["H_myeloid"]), True),
             (fs(["D_bladder_m", "D_bladder_f"]), fs(["T_bladder"]), fs(["H_bladder"]), False),
             (fs(["D_nhl_m", "D_nhl_f"]), fs(["T_nhl"]), fs(["H_adnhl", "H_nadnhl"]), True),
             (fs(["D_esophagus_m", "D_esophagus_f"]), fs(["T_esophagus"]), fs(["H_esophagus"]), False),
             (fs(["D_kidney_m", "D_kidney_f"]), fs(r1["kidney"] + ["T_renalpelvis"]), fs(["H_kidney"]), False),
             (fs(["D_brain_m", "D_brain_f"]), fs(["T_brain"]), fs(["H_brain"]), False),
             (fs(["D_stomach_m", "D_stomach_f"]), fs(["T_stomach"]), fs(["H_stomach"]), False),
             (fs(["D_myeloma_m", "D_myeloma_f"]), fs(["T_plasma"]), fs(["H_myeloma"]), True),
             (fs(["D_oral_m", "D_oral_f"]), fs(["T_oropharynx", "T_oral_other", "T_salivary", "T_nasopharynx"]),
              fs(["H_oral_hpv", "H_oral_nonhpv", "H_salivary", "H_nasopharynx"]), False),
             (fs(["D_melanoma_m", "D_melanoma_f"]), fs(["T_melanoma"]), fs(["H_melanoma"]), False),
             (fs(["D_larynx_m"]), fs(["T_larynx"]), fs(["H_larynx"]), False),
             (fs(["D_softtissue_m", "D_softtissue_f"]), fs(["T_softtissue"]), fs(["H_softtissue"]), False),
             (fs(["D_bones_m"]), fs(["T_bones"]), fs(["H_bones"]), False), (fs(["D_breast_f"]), fs(["T_breast"]), fs(["H_breast"]), False),
             (fs(["D_ovary_f"]), fs(["T_ovary"]), fs(["H_ovary"]), False), (fs(["D_uterus_f"]), fs(["T_uterus"]), fs(["H_uterus"]), False),
             (fs(["D_cervix_f"]), fs(["T_cervix"]), fs(["H_cervix"]), False), (fs(["D_gallbladder_f"]), fs(["T_gallbladder"]), fs(["H_gallbladder"]), False)}
    ok["audit: the 23 death sites, their rows and the 3 haematological ones are those registered"] = (
        {(fs(d), fs(t), fs(h), bool(hm)) for _, d, t, h, hm in DEATHS} == reg_d and len(DEATHS) == 23 and UNMAPPED_DEATH_ROWS == ["D_nonmelanoma_m"])
    # orientation of the two tables, and the HIV expected count observed / SIR
    hand = {"T_a": {"observed": 10.0, "expected": 5.0, "value": 2.0}, "H_a": {"observed": 30.0, "expected": float("nan"), "value": 3.0}}
    _, OT, ET, OH, EH = site_data(hand, [("a", ["T_a"], ["H_a"])])
    ok["audit: site_data puts the transplant table first, the HIV expected count is observed / SIR"] = (OT[0], ET[0], OH[0], EH[0]) == (10.0, 5.0, 30.0, 10.0)
    # degrees of freedom and the F test, recomputed independently on a made-up table of the real size
    _, *dn = site_data(rows, NONVIRAL)
    dn = tuple(dn)
    a1 = test_a1(dn)
    perms = perm_matrix(np.random.default_rng(3), 26, 2000)
    a2 = test_a2(dn, perms)
    d_null = float(np.sum(dev_terms(dn[2], dn[3] * dn[2].sum() / dn[3].sum())))
    phi = max(a2["D_gen"] / 24, 1.0)
    F = max(d_null - a2["D_gen"], 0.0) / phi
    rel = lambda x, y: y > 0 and abs(x / y - 1) < 1e-9                                                    # noqa: E731
    ok["audit: A1 deviance on 25 degrees of freedom (26 sites)"] = a1["df"] == 25 and rel(a1["p"], chi2.sf(a1["D"], 25)) and abs(
        a1["D"] - deviance(1 - a1["lam"], a1["lam"], dn)) < 1e-9
    ok["audit: A2 dispersion D_generic / 24 floored at 1, F on 1 and 24 degrees of freedom"] = (abs(a2["D_null"] - d_null) < 1e-6 and abs(a2["phi"] - phi) < 1e-12
                                                                                          and abs(a2["F"] - F) < 1e-9 and rel(a2["pF"], fdist.sf(F, 1, 24)))
    ok["audit: A2 rule, each clause by hand"] = (a2_rule(0.01, 0.2, 0.01) and not a2_rule(0.06, 0.2, 0.01) and not a2_rule(0.01, -0.2, 0.01)
                                                and not a2_rule(0.01, 0.0, 0.01) and not a2_rule(0.01, 0.2, 0.06) and a2["holds"] == a2_rule(a2["p_perm"], a2["beta"], a2["pF"]))
    OUT.clear()
    r_true = dict(a2, holds=True)
    ok["audit: A2 reads UNINFORMATIVE when the gate fails, whatever the data"] = verdict_a2(r_true, False) == "UNINFORMATIVE" and verdict_a2(r_true, True) == "CONFIRMED"
    # V by hand: 3 negative differences in 100 put the 2.5th percentile below 0
    d3, d2 = np.r_[np.full(97, 1.0), np.full(3, -1.0)], np.r_[np.full(98, 1.0), np.full(2, -1.0)]
    ok["audit: V rule by hand (2.5th percentile above 0)"] = v_rule(d3)[0] == "REFUTED" and v_rule(d2)[0] == "CONFIRMED" and verdict_v(1.0, 0.5, d3) == "REFUTED"
    # K4: observed and expected HIV counts move together
    oh, eh = np.arange(1.0, 27.0), np.arange(1.0, 27.0) * 10
    so, se_ = shuffle_hiv(np.random.default_rng(4), oh, eh)
    ok["audit: K4 exchanges whole HIV rows (observed and expected together)"] = np.allclose(se_ / so, 10.0) and not np.array_equal(so, oh)
    # K4 failing stops the run: null loops forced to fail
    real_null = globals()["null_a2"]
    try:
        globals()["null_a2"] = lambda *a, **k: 10 ** 6
        OUT.clear()
        r = analyse(p, np.random.default_rng(5), fake_logs(), want_sha=sha(p), doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
    finally:
        globals()["null_a2"] = real_null
    ok["audit: K4 failure in the run -> UNINFORMATIVE, no verdict"] = r == {} and "[FAIL] K4" in "\n".join(OUT) and any(
        line.startswith("E38: UNINFORMATIVE") for line in OUT) and not any(line[:2] in ("A1", "A2", "V ", "W ", "B1", "B2") for line in OUT)
    # E25 read-out: se = |a| / sqrt(LR) -> -0.0260 [-0.118, +0.066]
    OUT.clear()
    lines_e25()
    ok["audit: E25 read-out interval by hand"] = "[-0.118, +0.066]" in OUT[-1]
    # Part B algebra: under GENERIC with every deficit below 1, Gamma cancels from both links (B1-G and B2-G depend on Warny's interval only)
    b = part_b_draws(rows, np.random.default_rng(2), 400)
    below = np.all(b["dE_G"] < 1)
    ok["audit: GENERIC links reduce to -(HR - 1)/2.338 and -0.0584 ln HR when the deficit is under 1"] = bool(below) and np.allclose(
        b["L1_G"], -(b["hr"] - 1) / M_TAIL) and np.allclose(b["L2_G"], -PHI_C * np.log(b["hr"]))
    g_nh = gamma_of(b["w_nh"], np.maximum(b["sir_t"] - 1, 0))                      # point value, from the observed SIRs
    ok["audit: the deficit of E uses the Gamma of deaths other than haematological (Warny's outcome)"] = (abs(g_nh - b["G_nh_S"][0]) < 1e-12
        and abs(b["dE_S"][0] - (b["hr"][0] - 1) / g_nh) < 1e-12 and abs(b["dE_G"][0] - (b["hr"][0] - 1) / (rows["T_total"]["observed"] / rows["T_total"]["expected"] - 1)) < 1e-12)
    ok["audit: the cap at a deficit of 1 acts on the Monte Carlo draws too"] = np.allclose(link_l1(np.array([1.0, 1.0]), np.array([0.5, 3.0])), [-0.5 / M_TAIL, -1 / M_TAIL])
    # the real-run branch, in a directory of its own, on the made-up table: wrong file refused unclaimed ; a failed safeguard (K3 and K5
    # here: the made-up numbers and no programme logs) -> UNINFORMATIVE written to the log ; a second launch refused with exit code 3
    rd = Path(tmp) / "branch"
    rd.mkdir()
    lg = rd / LOG
    c_wrong = real_run(p, lg, want_sha="0" * 64)
    wrote_nothing = not lg.exists()
    c1 = real_run(p, lg, want_sha=sha(p), doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
    txt = lg.read_text() if lg.exists() else ""
    c2 = real_run(p, lg, want_sha=sha(p), doc=doc)
    ok["audit: real-run branch (wrong file refused unclaimed ; failed safeguard -> UNINFORMATIVE in the log ; second launch exit 3)"] = (
        c_wrong == 2 and wrote_nothing and c1 == 0 and txt.startswith(HEAD) and "[FAIL] K5" in txt and "E38: UNINFORMATIVE" in txt
        and "THE RUN HAS STARTED" not in txt and c2 == 3 and lg.read_text() == txt)
    # argument checks: a mistyped option never starts the run
    pa = parse_args
    ok["audit: argument checks"] = (pa(["--selftest"]) == ("selftest", None) and pa(["--check-table", str(p)]) == ("check", str(p)) and pa([str(p)]) == ("run", str(p))
                                    and pa(["--check", str(p)])[0] is None and pa(["--check-table"])[0] is None and pa([str(p), str(p)])[0] is None
                                    and pa(["--selftest", "--check-table", str(p)])[0] is None and pa(["-n", str(p)])[0] is None
                                    and pa([str(Path(tmp) / "absent.psv")])[0] is None and pa(["--selftest", str(p)])[0] is None)


def selftest() -> int:
    ok = {}
    rng = np.random.default_rng(380)
    # 1. the profiled likelihood: theta_hat is the maximiser (grid search agrees)
    OT, ET, OH, EH = np.array([30.0, 200.0, 5.0]), np.array([20.0, 100.0, 4.0]), np.array([50.0, 90.0, 3.0]), np.array([40.0, 70.0, 2.5])
    th = theta_hat(0.6, 0.5, OT, ET, OH, EH)
    grid = np.linspace(0.01, 10, 200001)
    ll = lambda t, k: xlogy(OT[k], t) - ET[k] * t + xlogy(OH[k], 0.6 + 0.5 * t) - EH[k] * (0.6 + 0.5 * t)   # noqa: E731
    ok["theta profiled = grid maximum"] = all(abs(th[k] - grid[np.argmax(ll(grid, k))]) < 1e-3 for k in range(3))
    thn = theta_hat(1.5, -0.2, OT, ET, OH, EH)
    ok["theta profiled, negative beta"] = all(abs(thn[k] - grid[np.argmax(np.where(1.5 - 0.2 * grid > 0, xlogy(OT[k], grid) - ET[k] * grid + xlogy(OH[k], np.maximum(1.5 - 0.2 * grid, 1e-300)) - EH[k] * (1.5 - 0.2 * grid), -np.inf))]) < 1e-3 for k in range(3))
    # 2. exact data from strict R-pop: lambda recovered, deviance 0
    th0 = np.array([1.0, 2.0, 3.0, 5.0, 0.9])
    E0 = np.full(5, 1e4)
    d0 = (E0 * th0, E0, E0 * (1 + 0.3 * (th0 - 1)), E0)
    lam, dv = fit_strict(d0)
    ok["strict lambda recovered on exact data"] = abs(lam - 0.3) < 1e-4 and dv < 1e-6
    al, be, dg = fit_generic((E0 * th0, E0, E0 * 0.7 * (1 + 0.3 * (th0 - 1)), E0))
    ok["generic c and lambda recovered on exact data"] = abs(al + be - 0.7) < 1e-3 and abs(be / (al + be) - 0.3) < 1e-3 and dg < 1e-4
    ok["null model deviance closed form"] = abs(fit_null(d0)[1] - deviance(fit_null(d0)[0], 0.0, d0)) < 1e-8
    # 3. Part B identities, hand-made: two sites, weights 1/2, SIR 3 and 0.8
    w, ex = np.array([0.5, 0.5]), excess(np.array([3.0, 0.8]), np.array([1.0, 1.0]))
    g = gamma_of(w, ex)
    ok["Gamma by hand (1.0 ; SIR under 1 counts 0)"] = abs(g - 1.0) < 1e-12 and ex[1] == 0
    s = 1 - 1 / np.array([3.0, 1.0])
    hm = w / (1 - s)                                         # h^M chosen so that the death shares at E = 1 are w
    H = lambda E: float(np.sum(hm * (1 - s * E)))            # noqa: E731
    ok["R-pop: all-cancer hazard ratio of a deficit dE is 1 + dE Gamma"] = abs(H(1 - 0.37) / H(1) - (1 + 0.37 * g)) < 1e-12
    ok["R-pop: slope of log hazard on E at E = 1 is -Gamma"] = abs((np.log(H(1 + 1e-6)) - np.log(H(1 - 1e-6))) / 2e-6 + g) < 1e-6
    ok["deficit of E from a hazard ratio"] = abs(delta_e(1.5, 1.0) - 0.5) < 1e-12 and delta_e(1.5, 0.0) == np.inf
    ok["linear link by hand"] = abs(link_l1(1.0, 0.5) - (-0.5 / 2.3378)) < 1e-3 and abs(M_TAIL - 2.3378) < 1e-3
    ok["tail link by hand"] = abs(link_l2(1.0, 0.5) - (-0.05845 * np.log(1.5))) < 1e-4
    z = rng.standard_normal(2_000_000)
    x = np.where(z < C_TAIL, np.log(1.5), 0.0)
    ok["tail link = least-squares slope on simulated z"] = abs(np.cov(x, z)[0, 1] / np.var(z) - link_l2(1.0, 0.5)) < 1.5e-3
    ok["linear link: lymphopenic group lies M_TAIL SD below the reference"] = abs(z[z < C_TAIL].mean() - z[(z >= C_TAIL) & (z <= -C_TAIL)].mean() + M_TAIL) < 0.01
    ok["cap: a deficit above 1 counts as 1"] = link_l1(1.0, 3.0) == link_l1(1.0, 1.0)
    # 4. verdict rules on hand-made numbers
    ok["verdict B"] = (verdict_b(-0.4, -0.2) == "REFUTED" and verdict_b(-0.05, -0.01) == "SURVIVES" and verdict_b(-0.15, -0.05) == "UNINFORMATIVE"
                       and verdict_b(-0.101, 0.065) == "SURVIVES" and verdict_b(-0.3, -0.1011) == "REFUTED")
    ok["verdict W"] = verdict_w(0.5, 0.9) == "CONFIRMED" and verdict_w(1.1, 2) == "REFUTED" and verdict_w(0.8, 1.3) == "UNINFORMATIVE"
    ok["null limit 18 of 200"] = null_limit(200) == 18
    # 5. the Spearman permutation test
    perms = perm_matrix(np.random.default_rng(1), 26, 4000)
    xx = np.arange(26.0)
    ok["Spearman: perfect order p minimal, reversed p near 1"] = spearman_perm(xx, xx, perms)[1] < 0.001 and spearman_perm(xx, -xx, perms)[1] > 0.99
    # 6. worlds: A1, A2, V on simulated tables of the real size
    rates = {}
    with tempfile.TemporaryDirectory() as tmp:
        def run_world(tag, n, **kw):
            hits = {"A1": 0, "A2": 0, "V": 0}
            for j in range(n):
                p = write_fake(tmp, f"{tag}{j}.psv", fake_table(rng, **kw))
                rows = read_table(p)
                _, *dn = site_data(rows, NONVIRAL)
                _, *dv = site_data(rows, VIRAL)
                dn, dv = tuple(dn), tuple(dv)
                hits["A1"] += test_a1(dn)["holds"]
                hits["A2"] += test_a2(dn, perms)["holds"]
                if "V" in tag:
                    diffs = boot_lambda(rng, dv, dn, 200)
                    hits["V"] += np.percentile(diffs, 2.5) > 0
            return {k: v / n for k, v in hits.items()}
        rates["strict R-pop holds, no site noise"] = run_world("s", 20, lam_n=0.4)
        rates["R-pop with c = 0.7, site noise 0.30"] = run_world("g", 20, lam_n=0.4, c=0.7, sigma=0.3)
        rates["R fails: HIV SIR independent of transplant"] = run_world("i", 40, indep=True)
        rates["R fails: HIV excess falls with transplant excess"] = run_world("r", 20, inverse=True)
        rates["V worlds: virus-driven lambda 2.0, unrelated 0.4"] = run_world("V1", 12, lam_n=0.4, lam_v=2.0, sigma=0.2)
        rates["V worlds: the same lambda 0.4 in both"] = run_world("V2", 12, lam_n=0.4, lam_v=0.4, sigma=0.2)
        for k, v in rates.items():
            print(f"  self-test world: {k}: A1 holds {v['A1']:.2f}, A2 holds {v['A2']:.2f}" + (f", V holds {v['V']:.2f}" if k.startswith("V") else ""))
        ok["A1 holds when strict R-pop holds (at least 0.80)"] = rates["strict R-pop holds, no site noise"]["A1"] >= 0.80
        ok["A1 fails with a generic factor and site noise (at most 0.10)"] = rates["R-pop with c = 0.7, site noise 0.30"]["A1"] <= 0.10
        ok["A2 holds when R-pop with c holds (at least 0.80)"] = rates["R-pop with c = 0.7, site noise 0.30"]["A2"] >= 0.80
        ok["A2 rarely holds when R fails (at most 0.10)"] = rates["R fails: HIV SIR independent of transplant"]["A2"] <= 0.10
        ok["A2 never holds when the relation is inverse"] = rates["R fails: HIV excess falls with transplant excess"]["A2"] == 0
        ok["V holds when virus-driven lambda is larger (at least 0.80)"] = rates["V worlds: virus-driven lambda 2.0, unrelated 0.4"]["V"] >= 0.80
        ok["V rarely holds when lambda is the same (at most 0.20)"] = rates["V worlds: the same lambda 0.4 in both"]["V"] <= 0.20
        # 7. the transcription checks: a made-up table passes ; corruptions are caught
        base = fake_table(rng, lam_n=0.4, c=0.8, sigma=0.3)
        p = write_fake(tmp, "base.psv", base)
        rows = read_table(p)
        doc = doc_of(rows)
        ok["K1 passes on a consistent table"] = check_rows(rows)[0]
        swap = lambda t: t.replace("|T_lung|T_lung|all|row|", "|T_lung|T_lung|all|row|9", 1)          # noqa: E731
        ok["K1 catches a mistyped count"] = not check_rows(read_table(write_fake(tmp, "c1.psv", swap(base))))[0]

        def bad_sir(t):
            out = []
            for line in t.splitlines():
                f = line.split("|")
                if len(f) > 10 and f[4] == "H_lung":
                    f[10] = f"{float(f[10]) * 1.3:.4f}"
                out.append("|".join(f))
            return "\n".join(out) + "\n"
        ok["K1 catches a mistyped SIR without an expected count (interval check)"] = not check_rows(read_table(write_fake(tmp, "c2.psv", bad_sir(base))))[0]
        # 8. the whole run on simulated tables: lines, order, stop paths
        OUT.clear()
        calls = []
        res = analyse(p, np.random.default_rng(5), fake_logs(), want_sha=sha(p), doc=doc, n_power=30, n_null=40, n_boot=200, n_mc=2000, n_perm=2000, calls=calls)
        txt = "\n".join(OUT)
        want = ["[PASS] K0", "[PASS] K1", "[PASS] K2", "[PASS] K3", "[PASS] K5", "G1 power gate", "K4 null loops", "virus-unrelated sites (transplant",
                "A1 (strict", "A2 (with one generic", "V (the virus-driven", "GENERIC against SPECIFIC", "read-out, all recipients", "read-out, ambiguous",
                "death sites (Ward", "Gamma (SPECIFIC, transplant, all", "Gamma (GENERIC", "W (Warny", "read-out, GENERIC: deficit", "read-out, E25",
                "B1-S", "B2-S", "B1-G", "B2-G"]
        pos = [txt.find(w_) for w_ in want]
        ok["whole run: every line printed, in the registered order"] = all(x >= 0 for x in pos) and pos == sorted(pos)
        ok["whole run: eight verdict lines"] = sorted(res) == sorted(["A1", "A2", "V", "W", "L1_S", "L2_S", "L1_G", "L2_G"]) and sum(
            1 for line in OUT if line[:2] in ("A1", "A2", "V ", "W ", "B1", "B2")) == 8
        ok["whole run: Part A is read after the gate and the null loops, Part B after Part A"] = calls == ["A", "B"] and txt.find("K4 null loops") < txt.find("A1 (strict")
        print("\n".join("    | " + line[:230] for line in OUT))
        # the same table, the generic numbers by hand
        b = part_b_draws(rows, np.random.default_rng(2), 200)
        ok["Part B: generic Gamma = transplant all-cancer SIR - 1"] = abs(b["G_all_G"][0] - (rows["T_total"]["observed"] / rows["T_total"]["expected"] - 1)) < 1e-9
        ok["Part B: weights sum to 1"] = abs(b["w_all"].sum() - 1) < 1e-12 and abs(b["w_nh"].sum() - 1) < 1e-12
        ok["Part B: haematological sites carry no weight for Warny"] = all(b["w_nh"][i] == 0 for i, s in enumerate(DEATHS) if s[4])
        sp = gamma_of(b["w_all"], np.maximum(b["sir_t"] - 1, 0))
        ok["Part B: specific Gamma = weighted sum of excess SIRs"] = abs(b["G_all_S"][0] - sp) < 1e-9
        ok["Part B: point predictions follow the link formulas"] = (abs(b["L1_S"][0] - link_l1(b["G_all_S"][0], b["dE_S"][0])) < 1e-12
                                                                    and abs(b["L2_G"][0] - link_l2(b["G_all_G"][0], b["dE_G"][0])) < 1e-12)
        # stop paths
        OUT.clear()
        r = analyse(p, np.random.default_rng(5), fake_logs(), want_sha="0" * 64, doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
        ok["stop: wrong checksum -> UNINFORMATIVE, no verdict"] = r == {} and any(line.startswith("E38: UNINFORMATIVE") for line in OUT) and not any(line[:2] in ("A1", "B1") for line in OUT)
        OUT.clear()
        pc = write_fake(tmp, "c3.psv", swap(base))
        r = analyse(pc, np.random.default_rng(5), fake_logs(), want_sha=sha(pc), doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
        ok["stop: K1 failure -> UNINFORMATIVE, no verdict"] = r == {} and "[FAIL] K1" in "\n".join(OUT)
        OUT.clear()
        r = analyse(p, np.random.default_rng(5), fake_logs(False), want_sha=sha(p), doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
        ok["stop: E37 or E25 numbers not in their logs (K5) -> UNINFORMATIVE"] = r == {} and "[FAIL] K5" in "\n".join(OUT)
        OUT.clear()
        pm = write_fake(tmp, "c4.psv", "\n".join(line for line in base.splitlines() if "|H_myeloid|" not in line) + "\n")
        r = analyse(pm, np.random.default_rng(5), fake_logs(), want_sha=sha(pm), doc=doc, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
        ok["stop: a registered row missing (K2) -> UNINFORMATIVE"] = r == {} and "[FAIL] K2" in "\n".join(OUT)
        OUT.clear()
        wrong = dict(doc, T_nhl=doc["T_nhl"] + 0.01)
        r = analyse(p, np.random.default_rng(5), fake_logs(), want_sha=sha(p), doc=wrong, n_power=5, n_null=5, n_boot=10, n_mc=50, n_perm=100)
        ok["stop: a quoted number not found (K3) -> UNINFORMATIVE"] = r == {} and "[FAIL] K3" in "\n".join(OUT)
        # gate failure: A2 UNINFORMATIVE, the rest read
        OUT.clear()
        pw = write_fake(tmp, "weak.psv", fake_table(rng, lam_n=0.4, sigma=0.3, e_scale=0.02))
        r = analyse(pw, np.random.default_rng(5), fake_logs(), want_sha=sha(pw), doc=doc_of(read_table(pw)), n_power=20, n_null=20, n_boot=50, n_mc=200, n_perm=1000)
        ok["gate failed -> A2 UNINFORMATIVE, other verdicts read"] = ("[FAIL] G1" in "\n".join(OUT) and r.get("A2") == "UNINFORMATIVE" and "A1" in r and "L1_S" in r) if r else False
        # K4 failure: no verdict (null loops forced to fail)
        OUT.clear()
        hits = 40
        ok["K4 line fails above the limit"] = not line_k4(hits, 200) and line_k4(18, 200)
        # an error in the middle: lines kept, no verdict
        OUT.clear()
        code = guarded(lambda: (say("a line"), read_table(Path(tmp) / "absent.psv")))
        ok["error in the middle: lines kept, no verdict"] = code == 1 and OUT[0] == "a line" and "STOPPED ON AN ERROR" in OUT[1] and len(OUT) > 2 and OUT[2].startswith("E38: UNINFORMATIVE")
        # one run only
        log = Path(tmp) / LOG
        first, again = claim(log), claim(log)
        ok["one run only"] = first and not again and log.read_text().startswith(HEAD) and "THE RUN HAS STARTED" in log.read_text()
        # check-table mode writes nothing
        before = set(os.listdir(tmp))
        OUT.clear()
        check_table(p, want_sha=sha(p), doc=doc)
        ok["check-table mode: K0 to K3 printed, nothing written"] = set(os.listdir(tmp)) == before and "[PASS] K3" in "\n".join(OUT) and not any(line.startswith("A1") for line in OUT)
        audit_checks(ok, tmp, p, rows, doc)
    OUT.clear()
    width = max(len(k) for k in ok)
    for k, v in ok.items():
        print(f"  {'PASS' if v else 'FAIL'}  {k:<{width}}")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", f"({sum(ok.values())} of {len(ok)} checks)")
    return 0 if all(ok.values()) else 1


def check_table(path, want_sha=TABLE_SHA, doc=DOC_NUMBERS):
    """K0-K3 only: the transcription against itself and against the numbers quoted before the test ; no comparison between the two populations"""
    rows = read_table(path)
    a = line_k0(sha(path), want_sha)
    b = line_k1(check_rows(rows))
    c = line_k2(rows)
    d = line_k3(rows, doc)
    return a and b and c and d


USAGE = ("usage: python3 -P sim/immune_known_answer.py --selftest\n"
         "       python3 -P sim/immune_known_answer.py --check-table TABLE.psv\n"
         "       python3 -P sim/immune_known_answer.py TABLE.psv   (the one run ; the script must be in sim/, beside results/)")


def parse_args(argv):
    """-> (mode, table) with mode in selftest, check, run ; or (None, message). Any other option, or a second path, is refused:
    a mistyped option must never start the one run (audit, 2026-11-22)"""
    opts = [a for a in argv if a.startswith("-")]
    args = [a for a in argv if not a.startswith("-")]
    if any(o not in ("--selftest", "--check-table") for o in opts) or len(opts) > 1:
        return None, f"unknown or repeated option {' '.join(opts)}"
    if opts == ["--selftest"]:
        return ("selftest", None) if not args else (None, "--selftest takes no argument")
    if len(args) != 1:
        return None, "one table path expected"
    if not Path(args[0]).is_file():
        return None, f"{args[0]} is not a file"
    return ("check" if opts else "run"), args[0]


def main() -> int:
    mode, table = parse_args(sys.argv[1:])
    if mode is None:
        print(f"{table}\n{USAGE}")
        return 2
    if mode == "selftest":
        return selftest()
    if mode == "check":
        return 0 if check_table(table) else 1
    log = HERE.parent / "results" / LOG
    if not log.parent.is_dir():
        print(f"no results/ directory beside sim/\n{USAGE}")
        return 2
    return real_run(table, log)


def real_run(table, log, want_sha=TABLE_SHA, **kw):
    """the one run: checksum before the claim (audit: a wrong file does not spend the run ; K0 is still read in the run), claim, analyse,
    log rewritten at the end. kw: smaller loop sizes, for the self-test only"""
    if sha(table) != want_sha:
        print(f"{table}: sha256 {sha(table)[:16]}... is not the registered transcription ({want_sha[:16]}...) ; nothing was computed and nothing was written")
        return 2
    if not claim(log):
        return 3
    rng = np.random.default_rng(SEED)
    OUT.clear()
    say(HEAD)
    code = guarded(lambda: analyse(table, rng, read_logs(Path(log).parent), want_sha=want_sha, **kw))
    Path(log).write_text("\n".join(OUT) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
