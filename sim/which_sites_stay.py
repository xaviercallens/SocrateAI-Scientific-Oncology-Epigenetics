#!/usr/bin/env python3
"""G4f — which sites stay demethylated? (protocol/PREREG-G4f-which-sites-stay.md)

    python3 sim/which_sites_stay.py DIR > results/which_sites_stay_log.txt

DIR holds the two GEO files of G4e and the GPL13534 manifest.
"""
from __future__ import annotations

import hashlib
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parent.parent
MAN = "GPL13534_HumanMethylation450_15017482_v.1.1.csv.gz"
MAN_SHA = "df3d5009d9b5b878507ba330bbcd7d2012455f6d0aa92c2df897f53a28452c33"
PROM = {"TSS200", "TSS1500", "5'UTR", "1stExon"}
RNG = np.random.default_rng(2026)


def auc(hi, lo):
    """Probability that a value of `hi` exceeds a value of `lo` (ties count one half)."""
    r = rankdata(np.concatenate([hi, lo]))
    return (r[:len(hi)].sum() - len(hi) * (len(hi) + 1) / 2) / (len(hi) * len(lo))


def mh(stay, feat, strat):
    """Mantel-Haenszel odds ratio of `feat` for stay against not-stay, over strata."""
    num = den = 0.0
    for s in np.unique(strat):
        k = strat == s
        a = np.sum(stay[k] & feat[k]); b = np.sum(stay[k] & ~feat[k])
        c = np.sum(~stay[k] & feat[k]); d = np.sum(~stay[k] & ~feat[k])
        n = a + b + c + d
        if n:
            num += a * d / n; den += b * c / n
    return num / den if den else float("nan")


def boot(stay, feat, strat, chrom):
    chs = np.unique(chrom)
    idx = {c: np.where(chrom == c)[0] for c in chs}
    out = []
    for _ in range(1000):
        sel = np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])
        out.append(mh(stay[sel], feat[sel], strat[sel]))
    return np.nanpercentile(out, [2.5, 97.5])


def main() -> int:
    d = Path(sys.argv[1])
    print("G4f — WHICH SITES STAY DEMETHYLATED (GSE51810 wild type; replication in knockout series and in GSE149255)")
    got = hashlib.sha256((d / MAN).read_bytes()).hexdigest()
    print(f"  manifest sha256 {'ok' if got == MAN_SHA else 'MISMATCH'}")
    if got != MAN_SHA:
        return 2
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "CHR", "UCSC_RefGene_Name",
                               "UCSC_RefGene_Group", "Relation_to_UCSC_CpG_Island"])
    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0)

    def series(first, d5, d42, d68):
        cols = [f"SAMPLE {i}" for i in (first, d5, d42, d68)]
        B = df[cols].to_numpy(float)
        P = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
        ok = ~np.isnan(B).any(1) & (P <= 0.01).all(1)
        return B, ok

    # wild type: the G4e filter used all seven columns
    cols7 = [f"SAMPLE {i}" for i in range(1, 8)]
    B7 = df[cols7].to_numpy(float)
    P7 = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols7]].to_numpy(float)
    ok7 = ~np.isnan(B7).any(1) & (P7 <= 0.01).all(1)
    ctrl, d5, d42, d68 = B7[:, 0], B7[:, 1], B7[:, 4], B7[:, 6]
    with np.errstate(invalid="ignore", divide="ignore"):
        T = ok7 & (ctrl >= 0.8) & (d5 <= ctrl - 0.3)
        R = (d68 - d5) / (ctrl - d5)
        STAY = T & ((d68 - d42) / 26 <= 0.001) & (R <= 0.5)
        BACK = T & (R >= 0.9)
    ann = man.reindex(df.index)
    design = ann["Infinium_Design_Type"].fillna("?").to_numpy()
    rel = ann["Relation_to_UCSC_CpG_Island"].fillna("OpenSea").to_numpy()
    chrom = ann["CHR"].astype(str).to_numpy()
    grp = ann["UCSC_RefGene_Group"].fillna("").to_numpy()
    prom = np.array([bool(PROM & set(g.split(";"))) for g in grp])
    body = np.array([("Body" in g.split(";")) for g in grp]) & ~prom
    island = rel == "Island"
    print(f"  T {T.sum()} sites ; STAY {STAY.sum()} ; BACK {BACK.sum()} ; annotated {ann['CHR'].notna().sum()} of {len(df)} probes")

    print("\nCONTROLS")
    ok = True
    lowI = np.mean(ctrl[ok7 & island] <= 0.2); lowO = np.mean(ctrl[ok7 & (rel == 'OpenSea')] <= 0.2)
    c = lowI - lowO >= 0.30
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] annotation join: unmethylated in control, islands {100 * lowI:.1f} % against open sea {100 * lowO:.1f} % (needs a gap >= 30 points)")
    nI, nII = np.sum(STAY & (design == "I")), np.sum(STAY & (design == "II"))
    c = STAY.sum() >= 500 and nI >= 100 and nII >= 100
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] sizes: STAY {STAY.sum()} (design I {nI}, design II {nII}) (needs >= 500, >= 100, >= 100)")

    U = STAY | BACK
    st, isl, des, ch = STAY[U], island[U], design[U], chrom[U]
    or1 = mh(st, isl, des)
    sh = [mh(RNG.permutation(st), isl, des) for _ in range(200)]
    c = np.mean(np.array(sh) >= 2) < 0.05
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] shuffled labels, H1: odds ratio >= 2 in {100 * np.mean(np.array(sh) >= 2):.1f} % of 200 shuffles (needs < 5) ; range {min(sh):.2f} to {max(sh):.2f}")

    # H3 material
    h3 = {}
    for name, cols in (("series 2 (SAMPLE 8-14, '1KO')", (8, 9, 12, 14)), ("series 3 (SAMPLE 15-22, '3BKO')", (15, 16, 20, 22))):
        Bk, okk = series(*cols)
        with np.errstate(invalid="ignore", divide="ignore"):
            q = okk & (Bk[:, 0] >= 0.8) & (Bk[:, 1] <= Bk[:, 0] - 0.3)
            Rk = (Bk[:, 3] - Bk[:, 1]) / (Bk[:, 0] - Bk[:, 1])
        s, b = Rk[STAY & q], Rk[BACK & q]
        a = auc(b, s)
        lab = np.concatenate([np.ones(len(b), bool), np.zeros(len(s), bool)])
        val = np.concatenate([b, s])
        shA = []
        for _ in range(200):
            p = RNG.permutation(lab)
            shA.append(auc(val[p], val[~p]))
        h3[name] = (a, len(s), len(b), np.median(s), np.median(b), np.mean(np.array(shA) >= 0.70), np.median(Rk[T & q]))
    c = all(v[5] < 0.05 for v in h3.values())
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] shuffled labels, H3: AUC >= 0.70 in {[f'{100 * v[5]:.1f} %' for v in h3.values()]} of 200 shuffles (needs < 5)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        if "--explore-design-I" not in sys.argv:
            return 1
        # Added after the registered run (protocol/AMENDMENTS.md): everything below is then tier X.
        print("\n" + "#" * 78 + "\nEXPLORATORY CONTINUATION, NOT REGISTERED: design I probes only. Tier X. "
              "The words CONFIRMED / REFUTED below\nonly say on which side of the registered thresholds the numbers fall.\n" + "#" * 78)
        one = design == "I"
        print(f"  design I probes: {100 * np.mean(one[ok7]):.1f} % of the array ; {100 * np.mean(one[T]):.1f} % of T ; "
              f"{100 * np.mean(one[STAY]):.1f} % of STAY ; {100 * np.mean(one[BACK]):.1f} % of BACK")
        print(f"  within T, share that is STAY: design I {100 * np.sum(STAY & one) / np.sum(T & one):.2f} % ; "
              f"design II {100 * np.sum(STAY & ~one) / np.sum(T & ~one):.2f} %")
        print(f"  within T, median R(day 68): design I {np.median(R[T & one]):.3f} ; design II {np.median(R[T & ~one]):.3f}")
        T, STAY, BACK = T & one, STAY & one, BACK & one
        U = STAY | BACK
        st, isl, des, ch = STAY[U], island[U], design[U], chrom[U]
        or1 = mh(st, isl, des)
        h3 = {}
        for name, cols in (("series 2 (SAMPLE 8-14, '1KO')", (8, 9, 12, 14)), ("series 3 (SAMPLE 15-22, '3BKO')", (15, 16, 20, 22))):
            Bk, okk = series(*cols)
            with np.errstate(invalid="ignore", divide="ignore"):
                q = okk & (Bk[:, 0] >= 0.8) & (Bk[:, 1] <= Bk[:, 0] - 0.3)
                Rk = (Bk[:, 3] - Bk[:, 1]) / (Bk[:, 0] - Bk[:, 1])
            s, b = Rk[STAY & q], Rk[BACK & q]
            h3[name] = (auc(b, s), len(s), len(b), np.median(s), np.median(b), 0.0, np.median(Rk[T & q]))

    print("\nH3 — IS THE SET A PROPERTY OF THE SITES? (other cultures, same laboratory)")
    h3ok = True
    for name, (a, ns, nb, ms, mb, _, mall) in h3.items():
        print(f"  {name}: STAY sites qualifying {ns}, BACK {nb} ; median R(day 68) there: STAY {ms:.3f}, BACK {mb:.3f} "
              f"(all of T qualifying: {mall:.3f}) ; AUC {a:.3f}")
        h3ok &= a >= 0.70
    print(f"H3 (AUC >= 0.70 in both series): {'CONFIRMED' if h3ok else 'REFUTED'}")

    print("\nH4 — OTHER LABORATORY (nine clones, GSE149255)")
    cl = pd.read_csv(d / "GSE149255_unmethylated_methylated.txt.gz", sep="\t", index_col=0)
    Uc, Mc, Pc = (cl.iloc[:, i::3].to_numpy(float) for i in range(3))
    tot = Mc + Uc
    keep = ~np.isnan(tot).any(1) & (Pc <= 0.01).all(1) & (tot >= np.nanpercentile(tot, 5, axis=0)).all(1)
    beta = pd.DataFrame(Mc / (Mc + Uc + 100), index=cl.index)[keep]
    cm = beta.iloc[:, 2:].mean(1).reindex(df.index).to_numpy()
    mockc = beta.iloc[:, 0].reindex(df.index).to_numpy()
    s, b = cm[STAY & ~np.isnan(cm)], cm[BACK & ~np.isnan(cm)]
    a4 = auc(b, s)
    print(f"  mean beta over the clones: STAY median {np.median(s):.3f} ({len(s)} sites), BACK median {np.median(b):.3f} ({len(b)} sites) ; AUC {a4:.3f}")
    print(f"  (descriptive) mock bulk of that dataset: STAY median {np.nanmedian(mockc[STAY]):.3f}, BACK median {np.nanmedian(mockc[BACK]):.3f}")
    h4ok = a4 >= 0.65
    print(f"H4 (AUC >= 0.65): {'CONFIRMED' if h4ok else 'REFUTED'}")

    print("\nH1, H2 — ANNOTATION (STAY against BACK, Mantel-Haenszel over probe design, chromosome bootstrap)")
    lo, hi = boot(st, isl, des, ch)
    h1ok = or1 >= 2 and lo > 1
    print(f"  CpG island: STAY {100 * np.mean(island[STAY]):.1f} %, BACK {100 * np.mean(island[BACK]):.1f} % ; odds ratio {or1:.2f} [{lo:.2f}, {hi:.2f}]")
    print(f"H1 (odds ratio >= 2, lower bound > 1): {'CONFIRMED' if h1ok else 'REFUTED'}")
    V = U & (prom | body)
    or2 = mh(STAY[V], prom[V], design[V])
    lo2, hi2 = boot(STAY[V], prom[V], design[V], chrom[V])
    h2ok = or2 >= 1.5 and lo2 > 1
    print(f"  promoter (against gene body): STAY {100 * np.mean(prom[STAY & (prom | body)]):.1f} %, BACK {100 * np.mean(prom[BACK & (prom | body)]):.1f} % ; "
          f"odds ratio {or2:.2f} [{lo2:.2f}, {hi2:.2f}]")
    print(f"H2 (odds ratio >= 1.5, lower bound > 1): {'CONFIRMED' if h2ok else 'REFUTED'}")

    print("\nDESCRIPTIVE (tier X, not tested)")
    for lab, m in (("T", T), ("STAY", STAY), ("BACK", BACK)):
        cnt = Counter(x.split("_")[-1] for x in rel[m])
        print(f"  {lab:5s} island relation: " + "  ".join(f"{k} {100 * v / m.sum():.1f} %" for k, v in sorted(cnt.items())))
        g = Counter()
        for x in grp[m]:
            for y in set(x.split(";")) if x else {"intergenic"}:
                g[y] += 1
        print(f"  {lab:5s} gene region (a probe can count in several): " + "  ".join(f"{k} {100 * v / m.sum():.1f} %" for k, v in sorted(g.items())))
        print(f"  {lab:5s} design I {100 * np.mean(design[m] == 'I'):.1f} % ; chrX {100 * np.mean(chrom[m] == 'X'):.1f} % ; "
              f"control beta median {np.median(ctrl[m]):.3f} ; day-5 beta median {np.median(d5[m]):.3f}")
    print("  STAY / BACK ratio by chromosome (overall ratio %.3f):" % (STAY.sum() / BACK.sum()))
    print("    " + "  ".join(f"{c}:{np.sum(STAY & (chrom == c)) / max(np.sum(BACK & (chrom == c)), 1):.3f}"
                             for c in [str(i) for i in range(1, 23)] + ["X"]))
    genes = Counter()
    tot_g = Counter()
    names = ann["UCSC_RefGene_Name"].fillna("").to_numpy()
    for x in names[STAY]:
        for y in set(x.split(";")) - {""}:
            genes[y] += 1
    for x in names[T]:
        for y in set(x.split(";")) - {""}:
            tot_g[y] += 1
    print("  genes with the most STAY probes (STAY probes / probes of the gene in T):")
    print("    " + ", ".join(f"{g} {n}/{tot_g[g]}" for g, n in genes.most_common(30)))
    (ROOT / "results" / ("g4f_stay_sites_designI.txt" if "--explore-design-I" in sys.argv else "g4f_stay_sites.txt")).write_text("\n".join(df.index[STAY]) + "\n")
    print(f"  list of the {STAY.sum()} STAY probes written to results/")

    print("\n" + "=" * 78)
    if not h3ok and not h4ok:
        print("VERDICT: the set STAY is NOT SHOWN to be a property of the sites; H1 and H2 are reported, not interpreted")
    elif h3ok:
        print(f"VERDICT: the set is REPRODUCIBLE across cultures (H3) ; H4 {'CONFIRMED' if h4ok else 'REFUTED'} ; "
              f"H1 {'CONFIRMED' if h1ok else 'REFUTED'} ; H2 {'CONFIRMED' if h2ok else 'REFUTED'}")
    else:
        print(f"VERDICT: H3 REFUTED (not reproducible in both knockout series) ; H4 {'CONFIRMED' if h4ok else 'REFUTED'} ; "
              f"H1 {'CONFIRMED' if h1ok else 'REFUTED'}, H2 {'CONFIRMED' if h2ok else 'REFUTED'}: reported, weakly interpretable")
    return 0


if __name__ == "__main__":
    sys.exit(main())
