#!/usr/bin/env python3
"""G4g — confirmation on unseen data (protocol/PREREG-G4g-confirmation-other-lines.md).

    python3 sim/confirm_other_lines.py DIR > results/confirm_other_lines_log.txt

DIR holds GSE51810_average_beta.txt.gz, the GPL13534 manifest and
GSE57342_processed_data.txt.gz.
"""
from __future__ import annotations

import gzip
import hashlib
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parent.parent
F = "GSE57342_processed_data.txt.gz"
SHA = "7c33a357e6fd22bd2182f5b0abc7666890a06479c82b23474d0c9feeae1aa870"
MAN = "GPL13534_HumanMethylation450_15017482_v.1.1.csv.gz"
COLON = ["HCT116", "COLO201", "DLD1", "Lovo", "RKO", "SW480", "CACO2", "SW620", "SKCO1", "COLO205"]
RNG = np.random.default_rng(2026)


def auc(hi, lo):
    r = rankdata(np.concatenate([hi, lo]))
    return (r[:len(hi)].sum() - len(hi) * (len(hi) + 1) / 2) / (len(hi) * len(lo))


def frozen_sets(d: Path):
    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0)
    cols = [f"SAMPLE {i}" for i in range(1, 8)]
    B = df[cols].to_numpy(float)
    P = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
    ok = ~np.isnan(B).any(1) & (P <= 0.01).all(1)
    ctrl, d5, d42, d68 = B[:, 0], B[:, 1], B[:, 4], B[:, 6]
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "Relation_to_UCSC_CpG_Island"]).reindex(df.index)
    one = (man["Infinium_Design_Type"] == "I").to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        T = ok & (ctrl >= 0.8) & (d5 <= ctrl - 0.3) & one
        R = (d68 - d5) / (ctrl - d5)
        stay = T & ((d68 - d42) / 26 <= 0.001) & (R <= 0.5)
        back = T & (R >= 0.9)
    island = set(man.index[(man["Relation_to_UCSC_CpG_Island"] == "Island").to_numpy()])
    return set(df.index[stay]), set(df.index[back]), island


def main() -> int:
    d = Path(sys.argv[1])
    print("G4g — CONFIRMATION ON UNSEEN DATA: GSE57342 (azacitidine, another laboratory)")
    h = hashlib.sha256()
    with open(d / F, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 24), b""):
            h.update(blk)
    print(f"  {F} sha256 {'ok' if h.hexdigest() == SHA else 'MISMATCH'}")
    if h.hexdigest() != SHA:
        return 2
    stay, back, island = frozen_sets(d)
    saved = set((ROOT / "results" / "g4f_stay_sites_designI.txt").read_text().split())
    print(f"  frozen sets: STAY {len(stay)}, BACK {len(back)}")
    if stay != saved:
        print("[FAIL] STAY recomputed differs from the saved list\nVERDICT: UNINFORMATIVE")
        return 1
    print("[PASS] frozen sets: STAY recomputed equals results/g4f_stay_sites_designI.txt")

    with gzip.open(d / F, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    pos = {n: i for i, n in enumerate(header) if n and not n.startswith("Detection")}

    def find(tissue, line, kind, day):
        pat = {"mock": r"mock\d?", "aza": r"aza"}[kind]
        out = [n for n in pos if re.fullmatch(rf"{tissue}_{line}_(?:{pat}_(?:day|d)?{day}|d{day}_{pat})", n, flags=re.I)]
        return out[0] if len(out) == 1 else None

    plan = {}
    for line in COLON:
        mock = find("colon", line, "mock", 3) or find("colon", line, "mock", 1)
        plan[("colon", line)] = (mock, find("colon", line, "aza", 3), find("colon", line, "aza", 21), 21)
    others = sorted({(n.split("_")[0], n.split("_")[1].upper() if n.startswith("ovarian") else n.split("_")[1])
                     for n in pos if n.split("_")[0] in ("breast", "ovarian")})
    for tissue, line in others:
        plan[(tissue, line)] = (find(tissue, line, "mock", 3), find(tissue, line, "aza", 3), find(tissue, line, "aza", 10), 10)
    need = sorted({c for v in plan.values() for c in v[:3] if c})
    use = [0] + [i for c in need for i in (pos[c], pos[c] + 1)]
    df = pd.read_csv(d / F, sep="\t", usecols=sorted(use), index_col=0, header=0)
    names = [header[i] if not header[i].startswith("Detection") else header[i - 1] + "|p" for i in sorted(use)[1:]]
    df.columns = names
    is_stay = df.index.isin(stay)
    is_back = df.index.isin(back)
    is_isl = df.index.isin(island)

    def line_stats(key, restrict=None):
        mock, a3, late, _ = plan[key]
        if not (mock and a3 and late):
            return None
        m, x, y = (df[c].to_numpy(float) for c in (mock, a3, late))
        ok = ~np.isnan(m) & ~np.isnan(x) & ~np.isnan(y)
        for c in (mock, a3, late):
            ok &= df[c + "|p"].to_numpy(float) <= 0.01
        q = np.mean((m[ok] <= 0.2) | (m[ok] >= 0.8))
        hi = ok & (m >= 0.8)
        el = hi & (x <= m - 0.2)
        if restrict is not None:
            el = el & restrict
        with np.errstate(invalid="ignore", divide="ignore"):
            R = (y - x) / (m - x)
        s, b = el & is_stay, el & is_back
        res = {"quality": q, "elig_frac": el.sum() / max(hi.sum(), 1) if restrict is None else float("nan"),
               "nS": int(s.sum()), "nB": int(b.sum())}
        if res["nS"] >= 50 and res["nB"] >= 50:
            res["auc"] = auc(R[b], R[s])
            res["auc_depth"] = auc((m - x)[b], (m - x)[s])
            res["medS"], res["medB"] = float(np.median(R[s])), float(np.median(R[b]))
            res["_R"], res["_lab"] = np.concatenate([R[b], R[s]]), np.concatenate([np.ones(b.sum(), bool), np.zeros(s.sum(), bool)])
        return res

    def evaluable(r):
        return r is not None and "auc" in r and r["quality"] >= 0.60 and (np.isnan(r["elig_frac"]) or r["elig_frac"] >= 0.02)

    print("\nCOLORECTAL LINES, day 21 (registered)")
    print("line      | mock quality | eligible share | STAY n | BACK n | median R21 STAY | BACK | AUC | AUC on depth | evaluable")
    res = {}
    for line in COLON:
        r = line_stats(("colon", line))
        res[line] = r
        if r is None:
            print(f"{line:9s} | samples not matched: DROPPED")
            continue
        ev = evaluable(r)
        print(f"{line:9s} | {100 * r['quality']:5.1f} % | {100 * r['elig_frac']:5.1f} % | {r['nS']:5d} | {r['nB']:5d} | "
              + (f"{r['medS']:.3f} | {r['medB']:.3f} | {r['auc']:.3f} | {r['auc_depth']:.3f}" if "auc" in r else "  -   |   -   |   -   |   -  ")
              + f" | {'yes' if ev else 'no'}")

    print("\nCONTROLS")
    r0 = res["HCT116"]
    if not evaluable(r0):
        print("[FAIL] HCT116 not evaluable\nVERDICT: UNINFORMATIVE for C1 and the shuffle control")
        return 1
    sh = []
    for _ in range(200):
        p = RNG.permutation(r0["_lab"])
        sh.append(auc(r0["_R"][p], r0["_R"][~p]))
    c = np.mean(np.array(sh) >= 0.60) < 0.05
    print(f"[{'PASS' if c else 'FAIL'}] shuffled labels in HCT116: AUC >= 0.60 in {100 * np.mean(np.array(sh) >= 0.60):.1f} % of 200 shuffles ; range {min(sh):.3f} to {max(sh):.3f}")
    if not c:
        print("VERDICT: UNINFORMATIVE")
        return 1
    clean = 0.35 <= r0["auc_depth"] <= 0.65
    print(f"[{'PASS' if clean else 'CAVEAT'}] depth at day 3 in HCT116: AUC {r0['auc_depth']:.3f} "
          f"({'inside' if clean else 'OUTSIDE'} 0.35-0.65: R21 is {'not ' if clean else ''}confounded with depth)")

    print("\nPREDICTIONS")
    c1 = r0["auc"] >= 0.65
    print(f"C1 (HCT116, AUC >= 0.65): AUC {r0['auc']:.3f} -> {'CONFIRMED' if c1 else 'REFUTED'}{'' if clean else ' (with the depth caveat)'}")
    oth = [l for l in COLON[1:] if evaluable(res[l])]
    aucs = np.array([res[l]["auc"] for l in oth])
    if len(oth) < 5:
        print(f"C2: only {len(oth)} other lines evaluable -> UNINFORMATIVE")
        c2 = None
    else:
        c2 = np.median(aucs) >= 0.60 and np.mean(aucs >= 0.60) >= 2 / 3
        print(f"C2 (other colorectal lines): {len(oth)} evaluable ; AUCs {', '.join(f'{l} {a:.3f}' for l, a in zip(oth, aucs))} ; "
              f"median {np.median(aucs):.3f} ; {np.sum(aucs >= 0.60)} of {len(oth)} at or above 0.60 -> {'CONFIRMED' if c2 else 'REFUTED'}")
    ri = {l: line_stats(("colon", l), restrict=is_isl) for l in COLON}
    othi = [l for l in oth if ri[l] is not None and "auc" in ri[l]]
    if "auc" not in (ri["HCT116"] or {}) or len(othi) < 5:
        print("C3: too few island probes eligible -> UNINFORMATIVE")
        c3 = None
    else:
        ai = np.array([ri[l]["auc"] for l in othi])
        c3 = ri["HCT116"]["auc"] >= 0.60 and np.median(ai) >= 0.55
        print(f"C3 (CpG-island probes only): HCT116 AUC {ri['HCT116']['auc']:.3f} (STAY {ri['HCT116']['nS']}, BACK {ri['HCT116']['nB']}) ; "
              f"others {', '.join(f'{l} {a:.3f}' for l, a in zip(othi, ai))} ; median {np.median(ai):.3f} -> {'CONFIRMED' if c3 else 'REFUTED'}")

    print("\nDESCRIPTIVE (tier X): breast and ovarian lines, recovery at day 10")
    da = []
    for key in others:
        r = line_stats(key)
        if evaluable(r):
            da.append((key, r["auc"]))
    if da:
        v = np.array([a for _, a in da])
        print(f"  {len(da)} of {len(others)} lines evaluable ; AUC median {np.median(v):.3f}, range {v.min():.3f} to {v.max():.3f} ; "
              f"{np.sum(v >= 0.60)} at or above 0.60 ; {np.sum(v < 0.5)} below 0.5")
        for t in ("breast", "ovarian"):
            w = np.array([a for (tt, _), a in da if tt == t])
            if len(w):
                print(f"    {t}: {len(w)} lines, median {np.median(w):.3f}")

    print("\n" + "=" * 78)
    w = lambda c: "UNINFORMATIVE" if c is None else ("CONFIRMED" if c else "REFUTED")
    if not c1 and c2 is not None and not c2:
        print("VERDICT: the lead of G4f is NOT CONFIRMED on unseen data")
    elif c1 and c2:
        print(f"VERDICT: the lag is a property of the sites across colorectal lines, at 21 days (C1, C2 confirmed) ; C3 {w(c3)}")
    elif c1:
        print(f"VERDICT: the lag is reproducible in HCT116 across laboratories and drugs ; not shown to be general (C2 {w(c2)}, C3 {w(c3)})")
    else:
        print(f"VERDICT: C1 REFUTED, C2 {w(c2)} — see each prediction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
