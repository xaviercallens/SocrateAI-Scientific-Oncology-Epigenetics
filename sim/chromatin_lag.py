#!/usr/bin/env python3
"""G4h — does the line's own chromatin predict which sites lag?
(protocol/PREREG-G4h-chromatin.md)

    python3 sim/chromatin_lag.py DIR > results/chromatin_lag_log.txt

DIR holds the files of G4f and G4g, and DIR/encode the ENCODE peak files.
"""
from __future__ import annotations

import gzip
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from confirm_other_lines import F, MAN, auc, frozen_sets  # noqa: E402

RNG = np.random.default_rng(2026)
PEAKS = {
    "HCT116": {"H3K36me3": ["ENCFF108HPY", "ENCFF506OSH"], "H3K27me3": ["ENCFF255ARD"], "H3K4me3": ["ENCFF982EZU", "ENCFF699VYO"],
               "H3K9me3": ["ENCFF723YDW"], "H2AFZ": ["ENCFF782UBH"], "H3K27ac": ["ENCFF282NVG"], "H3K4me1": ["ENCFF505EDN"]},
    "Caco-2": {"H3K36me3": ["ENCFF190DNT"], "H3K27me3": ["ENCFF604KXO"], "H3K4me3": ["ENCFF876QHF"]},
}
SHA = {"ENCFF108HPY": "11f52960", "ENCFF190DNT": "02c6ae49", "ENCFF255ARD": "c31d2e13", "ENCFF282NVG": "0546a896",
       "ENCFF505EDN": "d9c5bbeb", "ENCFF506OSH": "7cb0b475", "ENCFF604KXO": "b0474313", "ENCFF699VYO": "24f61d62",
       "ENCFF723YDW": "c2546e87", "ENCFF782UBH": "5f00623c", "ENCFF876QHF": "791c6030", "ENCFF982EZU": "6db9cf7c"}
COLS = {"HCT116": ("colon_HCT116_Mock_D3", "colon_HCT116_AZA_D3", "colon_HCT116_AZA_D21"),
        "Caco-2": ("colon_CACO2_Mock_D3", "colon_CACO2_AZA_D3", "colon_CACO2_AZA_D21")}


def load_peaks(d, accs, shift=0):
    iv = {}
    for a in accs:
        raw = (d / "encode" / f"{a}.bed.gz").read_bytes()
        if not hashlib.sha256(raw).hexdigest().startswith(SHA[a]):
            raise SystemExit(f"BLOCKED: checksum of {a}")
        for line in gzip.decompress(raw).decode().splitlines():
            c, s, e = line.split("\t")[:3]
            iv.setdefault(c.replace("chr", ""), []).append((int(s) + shift, int(e) + shift))
    out = {}
    for c, lst in iv.items():
        lst.sort()
        ms, me = [], []
        for s, e in lst:
            if ms and s <= me[-1]:
                me[-1] = max(me[-1], e)
            else:
                ms.append(s); me.append(e)
        out[c] = (np.array(ms), np.array(me))
    return out


def inside(peaks, chrom, pos):
    res = np.zeros(len(pos), bool)
    for c in np.unique(chrom):
        if c not in peaks:
            continue
        k = chrom == c
        s, e = peaks[c]
        i = np.searchsorted(s, pos[k], side="left") - 1          # last start < pos
        ok = i >= 0
        r = np.zeros(k.sum(), bool)
        r[ok] = pos[k][ok] <= e[i[ok]]
        res[k] = r
    return res


def odds(a_feat, b_feat):
    """Odds ratio of the feature in group a against group b."""
    a, b, c, d = a_feat.sum(), (~a_feat).sum(), b_feat.sum(), (~b_feat).sum()
    return (a * d) / (b * c) if b * c else float("nan")


def boot_or(isa, feat, chrom, n=1000):
    chs = np.unique(chrom)
    idx = {c: np.where(chrom == c)[0] for c in chs}
    out = []
    for _ in range(n):
        sel = np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])
        out.append(odds(feat[sel][isa[sel]], feat[sel][~isa[sel]]))
    return np.nanpercentile(out, [2.5, 97.5])


def auc_feat(R, feat):
    return auc(R[feat], R[~feat]) if feat.sum() >= 20 and (~feat).sum() >= 20 else float("nan")


def main() -> int:
    d = Path(sys.argv[1])
    print("G4h — CHROMATIN OF THE LINE AND RECOVERY AFTER DEMETHYLATION (ENCODE maps, hg19, untreated cells)")
    stay, back, _ = frozen_sets(d)
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "CHR", "MAPINFO", "UCSC_RefGene_Group"])
    man = man[(man["Infinium_Design_Type"] == "I") & man["MAPINFO"].notna()]
    chrom = man["CHR"].astype(str).to_numpy()
    pos = man["MAPINFO"].to_numpy(float).astype(int)
    grp = man["UCSC_RefGene_Group"].fillna("").to_numpy()
    tss = np.array(["TSS200" in g.split(";") for g in grp])
    body = np.array([("Body" in g.split(";")) and not ({"TSS200", "TSS1500", "5'UTR", "1stExon"} & set(g.split(";"))) for g in grp])
    is_stay, is_back = man.index.isin(stay), man.index.isin(back)
    print(f"  design I probes with a position: {len(man)} ; STAY {is_stay.sum()} ; BACK {is_back.sum()}")
    IN = {line: {mark: inside(load_peaks(d, accs), chrom, pos) for mark, accs in marks.items()} for line, marks in PEAKS.items()}

    print("\nCONTROLS")
    ok = True
    for line in PEAKS:
        k4, k36 = IN[line]["H3K4me3"], IN[line]["H3K36me3"]
        c = k4[tss].mean() >= 3 * k4[body].mean() and k36[body].mean() > k36[tss].mean()
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] coordinates, {line}: in H3K4me3, TSS200 {100 * k4[tss].mean():.1f} % against gene body {100 * k4[body].mean():.1f} % ; "
              f"in H3K36me3, gene body {100 * k36[body].mean():.1f} % against TSS200 {100 * k36[tss].mean():.1f} %")
    U = is_stay | is_back
    sh = inside(load_peaks(d, PEAKS["HCT116"]["H3K36me3"], shift=1_000_000), chrom, pos)
    or_sh = odds(sh[is_back], sh[is_stay])
    c = 0.8 <= or_sh <= 1.25
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] peaks moved by 1,000,000 bases: K1 odds ratio {or_sh:.2f} (needs 0.8 to 1.25)")
    a, b = IN["HCT116"]["H3K36me3"], IN["Caco-2"]["H3K36me3"]
    only = (a ^ b).sum() / max((a | b).sum(), 1)
    k5_ok = only >= 0.10
    print(f"[{'PASS' if k5_ok else 'FAIL'}] the two H3K36me3 maps differ: HCT116 {100 * a.mean():.1f} % of probes, Caco-2 {100 * b.mean():.1f} % ; "
          f"{100 * only:.1f} % of probes in either map are in only one (needs >= 10)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nK1, K2 — FROZEN SETS OF HCT116 AGAINST HCT116 MARKS")
    f = IN["HCT116"]["H3K36me3"]
    or1 = odds(f[is_back], f[is_stay])
    lo, hi = boot_or(is_back[U], f[U], chrom[U])
    k1 = or1 >= 2 and lo > 1
    print(f"  H3K36me3: BACK {100 * f[is_back].mean():.1f} %, STAY {100 * f[is_stay].mean():.1f} % ; odds ratio BACK/STAY {or1:.2f} [{lo:.2f}, {hi:.2f}]")
    print(f"K1 (odds ratio >= 2, lower bound > 1): {'CONFIRMED' if k1 else 'REFUTED'}")
    f = IN["HCT116"]["H3K27me3"]
    or2 = odds(f[is_stay], f[is_back])
    lo, hi = boot_or(is_stay[U], f[U], chrom[U])
    k2 = or2 >= 1.5 and lo > 1
    print(f"  H3K27me3: STAY {100 * f[is_stay].mean():.1f} %, BACK {100 * f[is_back].mean():.1f} % ; odds ratio STAY/BACK {or2:.2f} [{lo:.2f}, {hi:.2f}]")
    print(f"K2 (odds ratio >= 1.5, lower bound > 1): {'CONFIRMED' if k2 else 'REFUTED'}")
    print("  descriptive (tier X), odds ratio STAY/BACK for the other HCT116 marks: " + " ; ".join(
        f"{m} {odds(IN['HCT116'][m][is_stay], IN['HCT116'][m][is_back]):.2f} (STAY {100 * IN['HCT116'][m][is_stay].mean():.1f} %, BACK {100 * IN['HCT116'][m][is_back].mean():.1f} %)"
        for m in ("H3K4me3", "H3K9me3", "H2AFZ", "H3K27ac", "H3K4me1")))

    print("\nK3, K4, K5 — RECOVERY AT DAY 21 IN GSE57342, ALL ELIGIBLE DESIGN I PROBES")
    with gzip.open(d / F, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    need = [c for v in COLS.values() for c in v]
    use = [0] + [i for c in need for i in (header.index(c), header.index(c) + 1)]
    df = pd.read_csv(d / F, sep="\t", usecols=sorted(use), index_col=0, header=0)
    df.columns = [header[i] if not header[i].startswith("Detection") else header[i - 1] + "|p" for i in sorted(use)[1:]]
    df = df.reindex(man.index)
    res = {}
    for line, (mock, a3, late) in COLS.items():
        m, x, y = (df[c].to_numpy(float) for c in (mock, a3, late))
        okp = ~np.isnan(m) & ~np.isnan(x) & ~np.isnan(y)
        for c in (mock, a3, late):
            okp &= df[c + "|p"].to_numpy(float) <= 0.01
        el = okp & (m >= 0.8) & (x <= m - 0.2)
        with np.errstate(invalid="ignore", divide="ignore"):
            R = (y - x) / (m - x)
        own = IN[line]["H3K36me3"][el]
        other = IN["Caco-2" if line == "HCT116" else "HCT116"]["H3K36me3"][el]
        Re, ch = R[el], chrom[el]
        a_own, a_oth = auc_feat(Re, own), auc_feat(Re, other)
        chs = np.unique(ch)
        idx = {c: np.where(ch == c)[0] for c in chs}
        diffs = []
        for _ in range(1000):
            sel = np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])
            diffs.append(auc_feat(Re[sel], own[sel]) - auc_feat(Re[sel], other[sel]))
        lo, hi = np.nanpercentile(diffs, [2.5, 97.5])
        # probes where the two maps disagree: the cleanest view of the cross-over
        o1, o2 = own & ~other, other & ~own
        res[line] = (a_own, a_oth, lo, hi)
        print(f"  {line}: eligible {el.sum()} ; in own H3K36me3 {100 * own.mean():.1f} %, in the other line's {100 * other.mean():.1f} %")
        print(f"    median R21: in own map {np.median(Re[own]):.3f}, outside {np.median(Re[~own]):.3f} ; AUC own map {a_own:.3f} ; AUC other line's map {a_oth:.3f} ; "
              f"difference {a_own - a_oth:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        print(f"    (descriptive) probes in own map only: {o1.sum()}, median R21 {np.median(Re[o1]) if o1.sum() else float('nan'):.3f} ; "
              f"in the other line's map only: {o2.sum()}, median R21 {np.median(Re[o2]) if o2.sum() else float('nan'):.3f} ; "
              f"in both {np.sum(own & other)}, median {np.median(Re[own & other]):.3f} ; in neither {np.sum(~own & ~other)}, median {np.median(Re[~own & ~other]):.3f}")
    k3 = res["HCT116"][0] >= 0.60
    k4 = res["Caco-2"][0] >= 0.60
    print(f"K3 (HCT116, own map, AUC >= 0.60): {'CONFIRMED' if k3 else 'REFUTED'}")
    print(f"K4 (Caco-2, own map, AUC >= 0.60): {'CONFIRMED' if k4 else 'REFUTED'}")
    if not k5_ok:
        print("K5: UNINFORMATIVE (maps too similar)")
        k5 = None
    else:
        k5 = all(r[0] > r[1] and r[2] > 0 for r in res.values())
        print(f"K5 (own map better than the other line's, in both lines, lower bound > 0): {'CONFIRMED' if k5 else 'REFUTED'}")

    print("\n" + "=" * 78)
    if k5:
        print("VERDICT: the line's own H3K36me3 map predicts the recovery better than the other line's map, in both lines")
    elif k3 and k4:
        print("VERDICT: H3K36me3 goes with recovery in both lines, but not in a line-specific way that these maps can show")
    elif not k1 and not k3:
        print("VERDICT: H3K36me3 does not explain the lag in these data")
    else:
        print("VERDICT: MIXED — see each prediction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
