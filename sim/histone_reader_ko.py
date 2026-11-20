#!/usr/bin/env python3
"""G4i — does the advantage of H3K36me3 depend on its reader?
(protocol/PREREG-G3.5-G4i-histone-input.md, part 2)

    python3 sim/histone_reader_ko.py DIR > results/histone_reader_ko_log.txt

DIR holds GSE51810_average_beta.txt.gz, the GPL13534 manifest and DIR/encode.
One culture per series, no replicate.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chromatin_lag import PEAKS, inside, load_peaks  # noqa: E402
from confirm_other_lines import MAN, auc  # noqa: E402

RNG = np.random.default_rng(2026)
SERIES = {"wild type": (1, 2, 5, 7), "1KO": (8, 9, 12, 14), "3BKO": (15, 16, 20, 22)}


def auc_in_out(R, f):
    return auc(R[f], R[~f]) if f.sum() >= 20 and (~f).sum() >= 20 else float("nan")


def boot(stat, chrom, n=1000):
    chs = np.unique(chrom)
    idx = {c: np.where(chrom == c)[0] for c in chs}
    out = [stat(np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])) for _ in range(n)]
    return np.nanpercentile(out, [2.5, 97.5])


def main() -> int:
    d = Path(sys.argv[1])
    print("G4i — H3K36me3 AND RECOVERY IN THREE CULTURES OF GSE51810 (wild type, '1KO', '3BKO'); design I probes; "
          "H3K36me3 map of untreated wild-type HCT116 (ENCODE)")
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "CHR", "MAPINFO", "UCSC_RefGene_Group"])
    man = man[(man["Infinium_Design_Type"] == "I") & man["MAPINFO"].notna()]
    chrom = man["CHR"].astype(str).to_numpy()
    pos = man["MAPINFO"].to_numpy(float).astype(int)
    grp = man["UCSC_RefGene_Group"].fillna("").to_numpy()
    tss = np.array(["TSS200" in g.split(";") for g in grp])
    body = np.array([("Body" in g.split(";")) and not ({"TSS200", "TSS1500", "5'UTR", "1stExon"} & set(g.split(";"))) for g in grp])
    k36 = inside(load_peaks(d, PEAKS["HCT116"]["H3K36me3"]), chrom, pos)
    k4 = inside(load_peaks(d, PEAKS["HCT116"]["H3K4me3"]), chrom, pos)
    k36_shift = inside(load_peaks(d, PEAKS["HCT116"]["H3K36me3"], shift=1_000_000), chrom, pos)
    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0).reindex(man.index)

    EL, RR = {}, {}
    for name, ids in SERIES.items():
        cols = [f"SAMPLE {i}" for i in ids]
        B = df[cols].to_numpy(float)
        P = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
        ok = ~np.isnan(B).any(1) & (P <= 0.01).all(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            EL[name] = ok & (B[:, 0] >= 0.8) & (B[:, 1] <= B[:, 0] - 0.3)
            RR[name] = (B[:, 3] - B[:, 1]) / (B[:, 0] - B[:, 1])
    print(f"  design I probes with a position: {len(man)} ; in H3K36me3: {100 * k36.mean():.1f} %")
    for name in SERIES:
        e = EL[name]
        print(f"  {name}: eligible {e.sum()} ; inside the mark {int(k36[e].sum())} ({100 * k36[e].mean():.1f} %) ; "
              f"median R(day 68) inside {np.median(RR[name][e & k36]):.3f}, outside {np.median(RR[name][e & ~k36]):.3f}")

    def common(a, b):
        return EL[a] & EL[b]

    print("\nCONTROLS")
    ok = True
    c = k4[tss].mean() >= 3 * k4[body].mean() and k36[body].mean() > k36[tss].mean()
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] coordinates: in H3K4me3, TSS200 {100 * k4[tss].mean():.1f} % against gene body {100 * k4[body].mean():.1f} % ; "
          f"in H3K36me3, gene body {100 * k36[body].mean():.1f} % against TSS200 {100 * k36[tss].mean():.1f} %")
    e = EL["wild type"]
    a_sh = auc_in_out(RR["wild type"][e], k36_shift[e])
    c = 0.45 <= a_sh <= 0.55
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] peaks moved by 1,000,000 bases: wild-type AUC {a_sh:.3f} (needs 0.45 to 0.55)")
    sizes = {n: int(k36[EL[n]].sum()) for n in SERIES}
    sizes["wild type & 3BKO"] = int(k36[common("wild type", "3BKO")].sum())
    sizes["1KO & 3BKO"] = int(k36[common("1KO", "3BKO")].sum())
    c = all(v >= 200 for v in sizes.values())
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] sizes, eligible probes inside the mark: {sizes} (needs >= 200 each)")
    print("  not done, stated weakness: one culture per series, so no shuffle of series labels and no replicate")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    a_wt = auc_in_out(RR["wild type"][e], k36[e])
    lo, hi = boot(lambda s: auc_in_out(RR["wild type"][e][s], k36[e][s]), chrom[e])
    d1 = a_wt >= 0.60
    print(f"  wild type, own eligible set: AUC {a_wt:.3f} [{lo:.3f}, {hi:.3f}]")
    print(f"D1 (not independent; AUC >= 0.60): {'CONFIRMED' if d1 else 'REFUTED'}")

    def contrast(a, b):
        k = common(a, b)
        Ra, Rb, f, ch = RR[a][k], RR[b][k], k36[k], chrom[k]
        da, db = auc_in_out(Ra, f), auc_in_out(Rb, f)
        lo, hi = boot(lambda s: auc_in_out(Ra[s], f[s]) - auc_in_out(Rb[s], f[s]), ch)
        print(f"  common set {a} & {b}: {k.sum()} probes, {int(f.sum())} inside the mark ; AUC {a} {da:.3f}, AUC {b} {db:.3f} ; "
              f"difference {da - db:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        print(f"    median R(day 68): {a} inside {np.median(Ra[f]):.3f}, outside {np.median(Ra[~f]):.3f} ; "
              f"{b} inside {np.median(Rb[f]):.3f}, outside {np.median(Rb[~f]):.3f}")
        return da - db, lo, hi, (Ra, Rb, f, ch)

    diff2, lo2, hi2, (Ra, Rb, f, ch) = contrast("wild type", "3BKO")
    d2 = diff2 > 0 and lo2 > 0
    print(f"D2 (AUC wild type - AUC 3BKO > 0, lower bound > 0): {'CONFIRMED' if d2 else 'REFUTED'}")
    diff3, lo3, hi3, _ = contrast("1KO", "3BKO")
    d3 = diff3 > 0 and lo3 > 0
    print(f"D3 (AUC 1KO - AUC 3BKO > 0, lower bound > 0): {'CONFIRMED' if d3 else 'REFUTED'}")
    loss = Ra - Rb
    did = np.median(loss[f]) - np.median(loss[~f])
    lo4, hi4 = boot(lambda s: np.median(loss[s][f[s]]) - np.median(loss[s][~f[s]]) if f[s].sum() >= 20 else np.nan, ch)
    d4 = did >= 0.10 and lo4 > 0
    print(f"  loss of recovery, wild type minus 3BKO, per probe: median inside the mark {np.median(loss[f]):.3f}, outside {np.median(loss[~f]):.3f} ; "
          f"difference {did:+.3f} [{lo4:+.3f}, {hi4:+.3f}]")
    print(f"D4 (difference >= 0.10, lower bound > 0): {'CONFIRMED' if d4 else 'REFUTED'}")
    e3 = EL["3BKO"]
    a_3b = auc_in_out(RR["3BKO"][e3], k36[e3])
    lo5, hi5 = boot(lambda s: auc_in_out(RR["3BKO"][e3][s], k36[e3][s]), chrom[e3])
    d5 = a_3b <= 0.55
    print(f"  3BKO, own eligible set: AUC {a_3b:.3f} [{lo5:.3f}, {hi5:.3f}]")
    print(f"D5 (strong form, expected to fail: AUC <= 0.55): {'CONFIRMED' if d5 else 'REFUTED'}")
    print("  descriptive (tier X):")
    contrast("wild type", "1KO")

    print("\n" + "=" * 78)
    if d2 and d3:
        print("VERDICT: the mark's advantage depends on the reader, in these three cultures; model H not refuted")
    elif d2:
        print("VERDICT: the advantage shrinks in both impaired lines: not specific to the reader")
    else:
        print("VERDICT: model H's reading of the mark is REFUTED for these data")
    return 0


if __name__ == "__main__":
    sys.exit(main())
