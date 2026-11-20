#!/usr/bin/env python3
"""G4j — does recovery follow the amount of H3K36me3 around a probe?
(protocol/PREREG-G4j-mark-dose.md)

    python3 sim/mark_dose.py DIR > results/mark_dose_log.txt

DIR as for sim/chromatin_lag.py. `python3 sim/mark_dose.py --selftest`
checks the coverage function on made-up intervals, without data.
"""
from __future__ import annotations

import gzip
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chromatin_lag import COLS, PEAKS, inside, load_peaks  # noqa: E402
from confirm_other_lines import F, MAN, auc  # noqa: E402

RNG = np.random.default_rng(2026)
SERIES = {"wild type": (1, 2, 5, 7), "1KO": (8, 9, 12, 14), "3BKO": (15, 16, 20, 22)}
W = 2500


def covered_upto(s, e, x):
    """Number of bases of the disjoint sorted intervals [s, e) lying below x."""
    cum = np.concatenate([[0], np.cumsum(e - s)])
    i = np.searchsorted(s, x, side="right")          # intervals starting at or before x
    part = np.where(i > 0, np.minimum(x, e[np.maximum(i - 1, 0)]) - s[np.maximum(i - 1, 0)], 0)
    return cum[np.maximum(i - 1, 0)] * (i > 0) + part


def dose(peaks, chrom, pos, w=W):
    c = np.zeros(len(pos))
    for ch in np.unique(chrom):
        if ch not in peaks:
            continue
        k = chrom == ch
        s, e = peaks[ch]
        c[k] = (covered_upto(s, e, pos[k] + w) - covered_upto(s, e, pos[k] - w)) / (2 * w)
    return c


def selftest() -> int:
    s, e = np.array([100, 1000]), np.array([200, 1500])
    x = np.array([0, 100, 150, 200, 600, 1000, 1250, 1500, 9000])
    want = np.array([0, 0, 50, 100, 100, 100, 350, 600, 600])
    got = covered_upto(s, e, x)
    ok = np.array_equal(got, want)
    d = dose({"1": (s, e)}, np.array(["1", "1", "2"]), np.array([150, 5000, 150]), w=100)
    ok &= np.allclose(d, [0.5, 0.0, 0.0])
    print("selftest", "PASS" if ok else f"FAIL {got} {d}")
    return 0 if ok else 1


def auc2(R, a, b):
    return auc(R[a], R[b]) if a.sum() >= 20 and b.sum() >= 20 else float("nan")


def rho(x, y):
    return spearmanr(x, y).statistic if len(x) >= 20 and np.ptp(x) > 0 else float("nan")


def boot(stat, chrom, n=1000):
    chs = np.unique(chrom)
    idx = {c: np.where(chrom == c)[0] for c in chs}
    out = [stat(np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])) for _ in range(n)]
    return np.nanpercentile(out, [2.5, 97.5])


def verdict(c):
    return "CONFIRMED" if c else "REFUTED"


def main() -> int:
    if sys.argv[1] == "--selftest":
        return selftest()
    d = Path(sys.argv[1])
    print("G4j — RECOVERY AGAINST THE AMOUNT OF H3K36me3 AROUND THE PROBE (dose c = fraction of position +/- 2,500 bases "
          "covered by called peaks)")
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "CHR", "MAPINFO", "UCSC_RefGene_Group"])
    man = man[(man["Infinium_Design_Type"] == "I") & man["MAPINFO"].notna()]
    chrom = man["CHR"].astype(str).to_numpy()
    pos = man["MAPINFO"].to_numpy(float).astype(int)
    grp = man["UCSC_RefGene_Group"].fillna("").to_numpy()
    tss = np.array(["TSS200" in g.split(";") for g in grp])
    body = np.array([("Body" in g.split(";")) and not ({"TSS200", "TSS1500", "5'UTR", "1stExon"} & set(g.split(";"))) for g in grp])

    pk = {line: load_peaks(d, PEAKS[line]["H3K36me3"]) for line in PEAKS}
    IN = {line: inside(pk[line], chrom, pos) for line in PEAKS}
    C = {line: dose(pk[line], chrom, pos) for line in PEAKS}
    NEAR = {line: ~IN[line] & (C[line] > 0) for line in PEAKS}
    FAR = {line: C[line] == 0 for line in PEAKS}
    k4 = inside(load_peaks(d, PEAKS["HCT116"]["H3K4me3"]), chrom, pos)
    pk_sh = load_peaks(d, PEAKS["HCT116"]["H3K36me3"], shift=1_000_000)
    in_sh, c_sh = inside(pk_sh, chrom, pos), dose(pk_sh, chrom, pos)
    for line in PEAKS:
        print(f"  {line} map: IN {100 * IN[line].mean():.1f} % of probes, NEAR {100 * NEAR[line].mean():.1f} %, FAR {100 * FAR[line].mean():.1f} % ; "
              f"IN probes with c = 0: {int((IN[line] & (C[line] == 0)).sum())}")

    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0).reindex(man.index)
    EL, R42, R68 = {}, {}, {}
    for name, ids in SERIES.items():
        cols = [f"SAMPLE {i}" for i in ids]
        B = df[cols].to_numpy(float)
        P = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
        ok = ~np.isnan(B).any(1) & (P <= 0.01).all(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            EL[name] = ok & (B[:, 0] >= 0.8) & (B[:, 1] <= B[:, 0] - 0.3)
            R42[name] = (B[:, 2] - B[:, 1]) / (B[:, 0] - B[:, 1])
            R68[name] = (B[:, 3] - B[:, 1]) / (B[:, 0] - B[:, 1])

    with gzip.open(d / F, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    need = [c for v in COLS.values() for c in v]
    use = [0] + [i for c in need for i in (header.index(c), header.index(c) + 1)]
    g = pd.read_csv(d / F, sep="\t", usecols=sorted(use), index_col=0, header=0)
    g.columns = [header[i] if not header[i].startswith("Detection") else header[i - 1] + "|p" for i in sorted(use)[1:]]
    g = g.reindex(man.index)
    EL2, R21 = {}, {}
    for line, (mock, a3, late) in COLS.items():
        m, x, y = (g[c].to_numpy(float) for c in (mock, a3, late))
        okp = ~np.isnan(m) & ~np.isnan(x) & ~np.isnan(y)
        for c in (mock, a3, late):
            okp &= g[c + "|p"].to_numpy(float) <= 0.01
        EL2[line] = okp & (m >= 0.8) & (x <= m - 0.2)
        with np.errstate(invalid="ignore", divide="ignore"):
            R21[line] = (y - x) / (m - x)

    H = "HCT116"
    wt = EL["wild type"]
    print("\nCONTROLS")
    ok = True
    c = k4[tss].mean() >= 3 * k4[body].mean() and IN[H][body].mean() > IN[H][tss].mean()
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] coordinates: in H3K4me3, TSS200 {100 * k4[tss].mean():.1f} % against gene body {100 * k4[body].mean():.1f} % ; "
          f"in H3K36me3, gene body {100 * IN[H][body].mean():.1f} % against TSS200 {100 * IN[H][tss].mean():.1f} %")
    a_sh = auc2(R42["wild type"], wt & ~in_sh & (c_sh > 0), wt & (c_sh == 0))
    r_sh = rho(c_sh[wt], R42["wild type"][wt])
    c = 0.45 <= a_sh <= 0.55 and abs(r_sh) <= 0.05
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] peaks moved by 1,000,000 bases: wild-type AUC(NEAR against FAR) {a_sh:.3f} (needs 0.45 to 0.55) ; "
          f"rho(c, R42) {r_sh:+.3f} (needs |rho| <= 0.05)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    def near_far(R, el, line, label, extra=None):
        """AUC(NEAR against FAR) on eligible probes not IN, with interval; None if too small."""
        k = el & ~IN[line] if extra is None else el & ~IN[line] & extra
        n = int((k & NEAR[line]).sum())
        if n < 200:
            print(f"  {label}: only {n} eligible NEAR probes (needs >= 200)")
            return None
        Rk, nk, fk, ch = R[k], NEAR[line][k], FAR[line][k], chrom[k]
        a = auc2(Rk, nk, fk)
        lo, hi = boot(lambda s: auc2(Rk[s], nk[s], fk[s]), ch)
        print(f"  {label}: NEAR {n}, FAR {int(fk.sum())} ; median R NEAR {np.median(Rk[nk]):.3f}, FAR {np.median(Rk[fk]):.3f} ; "
              f"AUC {a:.3f} [{lo:.3f}, {hi:.3f}]")
        return a, lo, hi

    print("\nPREDICTIONS")
    x, y, ch = C[H][wt], R42["wild type"][wt], chrom[wt]
    r1 = rho(x, y)
    lo, hi = boot(lambda s: rho(x[s], y[s]), ch)
    print(f"  wild type, {wt.sum()} eligible probes: rho(c, R42) {r1:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"S1 (not independent; rho >= 0.10, lower bound > 0): {verdict(r1 >= 0.10 and lo > 0)}")

    r = near_far(R42["wild type"], wt, H, "wild type, R42, probes not IN")
    s2 = None if r is None else (r[0] >= 0.55 and r[1] > 0.5)
    print(f"S2 (new; AUC >= 0.55, lower bound > 0.5): {'UNINFORMATIVE' if s2 is None else verdict(s2)}")
    near_far(R68["wild type"], wt, H, "  (beside it) wild type, R68, probes not IN")

    k = wt & IN[H]
    x, y, ch = C[H][k], R42["wild type"][k], chrom[k]
    r3 = rho(x, y)
    lo, hi = boot(lambda s: rho(x[s], y[s]), ch)
    print(f"  wild type, {k.sum()} eligible IN probes: rho(c, R42) {r3:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"S3 (new; rho > 0, lower bound > 0): {verdict(r3 > 0 and lo > 0)}")

    def contrast(a, b):
        k = EL[a] & EL[b] & ~IN[H]
        n = int((k & NEAR[H]).sum())
        if n < 200:
            print(f"  common set {a} & {b}: only {n} NEAR probes")
            return None
        Ra, Rb, nk, fk, ch = R42[a][k], R42[b][k], NEAR[H][k], FAR[H][k], chrom[k]
        da, db = auc2(Ra, nk, fk), auc2(Rb, nk, fk)
        lo, hi = boot(lambda s: auc2(Ra[s], nk[s], fk[s]) - auc2(Rb[s], nk[s], fk[s]), ch)
        print(f"  common set {a} & {b}, probes not IN: NEAR {n}, FAR {int(fk.sum())} ; AUC {a} {da:.3f}, AUC {b} {db:.3f} ; "
              f"difference {da - db:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        print(f"    median R42: {a} NEAR {np.median(Ra[nk]):.3f}, FAR {np.median(Ra[fk]):.3f} ; {b} NEAR {np.median(Rb[nk]):.3f}, FAR {np.median(Rb[fk]):.3f}")
        return da - db > 0 and lo > 0

    s4 = contrast("wild type", "3BKO")
    print(f"S4 (reader; difference > 0, lower bound > 0): {'UNINFORMATIVE' if s4 is None else verdict(s4)}")
    s5 = contrast("1KO", "3BKO")
    print(f"S5 (specificity; difference > 0, lower bound > 0): {'UNINFORMATIVE' if s5 is None else verdict(s5)}")

    r = near_far(R21[H], EL2[H], H, "GSE57342 HCT116, R21, probes not IN")
    s6 = None if r is None else (r[0] >= 0.55 and r[1] > 0.5)
    print(f"S6 (another laboratory; AUC >= 0.55, lower bound > 0.5): {'UNINFORMATIVE' if s6 is None else verdict(s6)}")
    r = near_far(R21["Caco-2"], EL2["Caco-2"], "Caco-2", "GSE57342 Caco-2, own map, R21, probes not IN")
    s7 = None if r is None else (r[0] >= 0.55 and r[1] > 0.5)
    print(f"S7 (another line; AUC >= 0.55, lower bound > 0.5): {'UNINFORMATIVE' if s7 is None else verdict(s7)}")
    r = near_far(R42["wild type"], wt, H, "wild type, R42, gene-body probes not IN", extra=body)
    s8 = None if r is None else (r[0] > 0.5 and r[1] > 0.5)
    print(f"S8 (gene body only; AUC > 0.5, lower bound > 0.5): {'UNINFORMATIVE' if s8 is None else verdict(s8)}")

    print("\nDESCRIPTIVE (tier X, no prediction)")
    edges = [(-1, 0, "c = 0"), (0, 0.1, "0 < c <= 0.1"), (0.1, 0.25, "0.1 < c <= 0.25"), (0.25, 0.5, "0.25 < c <= 0.5"), (0.5, 1, "c > 0.5")]
    for name in SERIES:
        e = EL[name]
        parts = []
        for lo_, hi_, lab in edges:
            k = e & (C[H] > lo_) & (C[H] <= hi_)
            parts.append(f"{lab}: n {int(k.sum())}, R42 {np.median(R42[name][k]) if k.sum() else float('nan'):.3f}, R68 {np.median(R68[name][k]) if k.sum() else float('nan'):.3f}")
        print(f"  {name}, medians by dose class: " + " ; ".join(parts))
    for w in (1000, 5000):
        cw = dose(pk[H], chrom, pos, w)
        k = wt & ~IN[H]
        print(f"  window +/- {w}: wild type, probes not IN, AUC(NEAR against FAR) of R42 {auc2(R42['wild type'][k], cw[k] > 0, cw[k] == 0):.3f} "
              f"(NEAR {int((cw[k] > 0).sum())})")

    print("\n" + "=" * 78)
    if s2 is None or s6 is None:
        print("VERDICT: UNINFORMATIVE (a main set is too small)")
    elif s2 and s6:
        print("VERDICT: recovery follows the mark beyond the called peaks, in two laboratories")
    elif s2:
        print("VERDICT: seen in one culture only; not reproduced")
    else:
        print("VERDICT: the association is confined to called peaks; the graded reading of s is not supported")
    return 0


if __name__ == "__main__":
    sys.exit(main())
