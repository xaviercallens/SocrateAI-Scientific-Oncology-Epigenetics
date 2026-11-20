#!/usr/bin/env python3
"""G4k — the mark or the transcription?
(protocol/PREREG-G4k-transcription-or-mark.md)

    python3 sim/transcription_or_mark.py DIR > results/transcription_or_mark_log.txt

DIR as for sim/mark_dose.py, plus DIR/rna with the ENCODE gene
quantifications and the HGNC table. `--selftest` checks the stratified AUC
on made-up numbers, without data.
"""
from __future__ import annotations

import gzip
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chromatin_lag import COLS, PEAKS, load_peaks  # noqa: E402
from confirm_other_lines import F, MAN, auc  # noqa: E402
from mark_dose import dose  # noqa: E402

RNG = np.random.default_rng(2026)
SERIES = {"wild type": (1, 2, 5, 7), "3BKO": (15, 16, 20, 22)}
RNA = {"HCT116": ("ENCFF092ZUO", "ENCFF906KQM"), "Caco-2": ("ENCFF810HIG", "ENCFF351WNJ")}
SHA = {"ENCFF092ZUO": "aa36aac2", "ENCFF906KQM": "873350a3", "ENCFF810HIG": "92a7e326", "ENCFF351WNJ": "06a530ef",
       "hgnc_complete_set": "6df77ac3"}
DOSE_EDGES = [0, 0.1, 0.25, 0.5]


def checked(path, key):
    raw = path.read_bytes()
    if not hashlib.sha256(raw).hexdigest().startswith(SHA[key]):
        raise SystemExit(f"BLOCKED: checksum of {path.name}")
    return path


def strat_auc(R, a, b, strata):
    """Pair-weighted AUC of a against b within strata. Returns (auc, strata kept, strata left out, n of a kept)."""
    num = den = 0.0
    kept = out = na = 0
    for s in np.unique(strata):
        k = strata == s
        x, y = R[k & a], R[k & b]
        if len(x) < 20 or len(y) < 20:
            out += 1
            continue
        w = len(x) * len(y)
        num += auc(x, y) * w
        den += w
        kept += 1
        na += len(x)
    return (num / den if den else float("nan")), kept, out, na


def classes(x, n=10):
    """n classes of about equal size; equal values stay together."""
    r = rankdata(x, method="min") - 1
    return np.minimum((n * r / len(x)).astype(int), n - 1)


def selftest() -> int:
    R = np.array(list(range(40)) + list(range(100, 140)), float)
    st = np.repeat([0, 1], 40)
    a = np.tile(np.repeat([True, False], 20), 2)       # in each stratum the first 20 (the lower ones) are a
    v, kept, out, na = strat_auc(R, a, ~a, st)
    ok = v == 0.0 and kept == 2 and out == 0 and na == 40
    a2 = np.repeat([False, True], 40)                  # confounded with the stratum: nothing to compare within
    ok &= np.isnan(strat_auc(R, a2, ~a2, st)[0])
    ok &= list(classes(np.array([5, 5, 5, 5, 1, 2, 3, 4, 9, 9.0]), 5)) == [2, 2, 2, 2, 0, 0, 1, 1, 4, 4]
    print("selftest", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def boot(stat, chrom, n=1000):
    chs = np.unique(chrom)
    idx = {c: np.where(chrom == c)[0] for c in chs}
    out = [stat(np.concatenate([idx[c] for c in RNG.choice(chs, len(chs))])) for _ in range(n)]
    return np.nanpercentile(out, [2.5, 97.5])


def verdict(c):
    return "UNINFORMATIVE" if c is None else ("CONFIRMED" if c else "REFUTED")


def main() -> int:
    if sys.argv[1] == "--selftest":
        return selftest()
    d = Path(sys.argv[1])
    print("G4k — THE MARK OR THE TRANSCRIPTION? Recovery against H3K36me3 at fixed expression of the gene (gene-body probes naming one gene)")
    man = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                      usecols=["IlmnID", "Infinium_Design_Type", "CHR", "MAPINFO", "UCSC_RefGene_Name", "UCSC_RefGene_Group"])
    man = man[(man["Infinium_Design_Type"] == "I") & man["MAPINFO"].notna()]
    chrom = man["CHR"].astype(str).to_numpy()
    pos = man["MAPINFO"].to_numpy(float).astype(int)
    grp = man["UCSC_RefGene_Group"].fillna("").to_numpy()
    body = np.array([("Body" in g.split(";")) and not ({"TSS200", "TSS1500", "5'UTR", "1stExon"} & set(g.split(";"))) for g in grp])
    names = [set(str(x).split(";")) if isinstance(x, str) else set() for x in man["UCSC_RefGene_Name"]]
    single = body & np.array([len(s) == 1 for s in names])
    gene = np.array([next(iter(s)) if len(s) == 1 else "" for s in names])

    h = pd.read_csv(checked(d / "rna" / "hgnc_complete_set.txt", "hgnc_complete_set"), sep="\t", low_memory=False,
                    usecols=["symbol", "prev_symbol", "ensembl_gene_id"]).dropna(subset=["ensembl_gene_id"])
    sym = dict(zip(h["symbol"], h["ensembl_gene_id"]))
    prev: dict[str, set] = {}
    for p, e in zip(h["prev_symbol"], h["ensembl_gene_id"]):
        if isinstance(p, str):
            for q in p.split("|"):
                prev.setdefault(q, set()).add(e)
    for q, es in prev.items():
        if q not in sym and len(es) == 1:
            sym[q] = next(iter(es))

    E, ok = {}, True
    print("\nCONTROLS")
    for line, accs in RNA.items():
        reps = []
        for a in accs:
            t = pd.read_csv(checked(d / "rna" / f"{a}.tsv", a), sep="\t", usecols=["gene_id", "TPM"])
            t = t[t["gene_id"].str.startswith("ENSG")]
            reps.append(pd.Series(t["TPM"].to_numpy(float), index=t["gene_id"].str.split(".").str[0]).groupby(level=0).sum())
        tab = pd.concat(reps, axis=1, join="inner")
        r = spearmanr(tab.iloc[:, 0], tab.iloc[:, 1]).statistic
        c = r >= 0.9
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] {line} expression, two replicates: Spearman {r:.3f} over {len(tab)} genes (needs >= 0.9)")
        lv = np.log2(1 + tab.mean(axis=1))
        E[line] = np.array([lv.get(sym.get(g, ""), np.nan) if g else np.nan for g in gene])
    mapped = np.mean(~np.isnan(E["HCT116"][single]))
    c = mapped >= 0.70
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] mapping: {100 * mapped:.1f} % of the {single.sum()} single-gene gene-body probes get an expression value (needs >= 70)")

    pk = {line: load_peaks(d, PEAKS[line]["H3K36me3"]) for line in PEAKS}
    C = {line: dose(pk[line], chrom, pos) for line in PEAKS}
    c_sh = dose(load_peaks(d, PEAKS["HCT116"]["H3K36me3"], shift=1_000_000), chrom, pos)
    P = {line: single & ~np.isnan(E[line]) for line in PEAKS}
    for line in PEAKS:
        e, m = E[line][P[line]], C[line][P[line]] > 0
        lo3, hi3 = np.quantile(e, [1 / 3, 2 / 3])
        top, bot = m[e > hi3].mean(), m[e <= lo3].mean()
        c = top >= 2 * bot
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] {line}: the mark follows expression: MARK probes {100 * top:.1f} % in the top third of expression against {100 * bot:.1f} % in the bottom third (needs a ratio >= 2)")

    df = pd.read_csv(d / "GSE51810_average_beta.txt.gz", sep="\t", index_col=0).reindex(man.index)
    EL, R42 = {}, {}
    for name, ids in SERIES.items():
        cols = [f"SAMPLE {i}" for i in ids]
        B = df[cols].to_numpy(float)
        Pv = df[[df.columns[df.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)
        good = ~np.isnan(B).any(1) & (Pv <= 0.01).all(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            EL[name] = good & (B[:, 0] >= 0.8) & (B[:, 1] <= B[:, 0] - 0.3)
            R42[name] = (B[:, 2] - B[:, 1]) / (B[:, 0] - B[:, 1])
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

    def setup(k, line, dose_vec=None):
        """Arrays restricted to the probe set k, with expression classes computed on that set."""
        cv = (C[line] if dose_vec is None else dose_vec)[k]
        e = E[line][k]
        return dict(mark=cv > 0, far=cv == 0, est=classes(e), mst=np.digitize(cv, DOSE_EDGES, right=True) * (cv > 0),
                    high=e > np.median(e), e=e, ch=chrom[k])

    def t1(R, S, label):
        v, kept, out, na = strat_auc(R, S["mark"], S["far"], S["est"])
        if na < 200:
            print(f"  {label}: only {na} MARK probes in the strata kept")
            return None
        lo, hi = boot(lambda s: strat_auc(R[s], S["mark"][s], S["far"][s], S["est"][s])[0], S["ch"])
        print(f"  {label}: {len(R)} probes, MARK {int(S['mark'].sum())} ; AUC of MARK against FAR at fixed expression {v:.3f} [{lo:.3f}, {hi:.3f}] "
              f"({kept} strata kept, {out} left out) ; without strata {auc(R[S['mark']], R[S['far']]):.3f}")
        return v, lo, hi

    H = "HCT116"
    kw = EL["wild type"] & P[H]
    Ssh = setup(kw, H, c_sh)
    v_sh = strat_auc(R42["wild type"][kw], Ssh["mark"], Ssh["far"], Ssh["est"])[0]
    c = 0.45 <= v_sh <= 0.55
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] peaks moved by 1,000,000 bases: wild-type AUC of MARK against FAR at fixed expression {v_sh:.3f} (needs 0.45 to 0.55)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    S, R = setup(kw, H), R42["wild type"][kw]
    r = t1(R, S, "wild type, R42")
    p1 = None if r is None else (r[0] >= 0.60 and r[1] > 0.5)
    print(f"T1 (main; >= 0.60, lower bound > 0.5): {verdict(p1)}")

    ve, kept, out, _ = strat_auc(R, S["high"], ~S["high"], S["mst"])
    lo, hi = boot(lambda s: strat_auc(R[s], S["high"][s], ~S["high"][s], S["mst"][s])[0], S["ch"])
    print(f"  wild type, R42: AUC of HIGH against LOW expression at fixed mark {ve:.3f} [{lo:.3f}, {hi:.3f}] ({kept} strata kept, {out} left out) ; "
          f"without strata {auc(R[S['high']], R[~S['high']]):.3f}")
    if r is None:
        p2 = None
    else:
        lo, hi = boot(lambda s: strat_auc(R[s], S["mark"][s], S["far"][s], S["est"][s])[0]
                      - strat_auc(R[s], S["high"][s], ~S["high"][s], S["mst"][s])[0], S["ch"])
        print(f"  difference (mark at fixed expression) - (expression at fixed mark): {r[0] - ve:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        p2 = r[0] - ve > 0 and lo > 0
    print(f"T2 (difference > 0, lower bound > 0): {verdict(p2)}")

    kc = EL["wild type"] & EL["3BKO"] & P[H]
    Sc, Ra, Rb = setup(kc, H), R42["wild type"][kc], R42["3BKO"][kc]
    va, _, _, na = strat_auc(Ra, Sc["mark"], Sc["far"], Sc["est"])
    vb = strat_auc(Rb, Sc["mark"], Sc["far"], Sc["est"])[0]
    if na < 200:
        p3 = None
    else:
        lo, hi = boot(lambda s: strat_auc(Ra[s], Sc["mark"][s], Sc["far"][s], Sc["est"][s])[0]
                      - strat_auc(Rb[s], Sc["mark"][s], Sc["far"][s], Sc["est"][s])[0], Sc["ch"])
        print(f"  common set wild type & 3BKO: {kc.sum()} probes ; at fixed expression, AUC wild type {va:.3f}, 3BKO {vb:.3f} ; difference {va - vb:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        p3 = va - vb > 0 and lo > 0
    print(f"T3 (reader; difference > 0, lower bound > 0): {verdict(p3)}")

    for tag, line, lab in (("T4 (another laboratory", H, "GSE57342 HCT116, R21"), ("T5 (another line", "Caco-2", "GSE57342 Caco-2, own map and own expression, R21")):
        k = EL2[line] & P[line]
        r_ = t1(R21[line][k], setup(k, line), lab)
        p = None if r_ is None else (r_[0] >= 0.55 and r_[1] > 0.5)
        print(f"{tag}; >= 0.55, lower bound > 0.5): {verdict(p)}")

    print("\nDESCRIPTIVE (tier X, no prediction)")
    for name in SERIES:
        k = EL[name] & P[H]
        e, m, Rn = E[H][k], C[H][k] > 0, R42[name][k]
        q1, q2 = np.quantile(e, [1 / 3, 2 / 3])
        parts = []
        for lab, sel in (("bottom third", e <= q1), ("middle third", (e > q1) & (e <= q2)), ("top third", e > q2)):
            parts.append(f"{lab}: MARK n {int((sel & m).sum())} R42 {np.median(Rn[sel & m]) if (sel & m).sum() else float('nan'):.3f}, "
                         f"FAR n {int((sel & ~m).sum())} R42 {np.median(Rn[sel & ~m]):.3f}")
        print(f"  {name}, median R42 by expression third: " + " ; ".join(parts))
    far = S["far"]
    print(f"  wild type, FAR probes only: AUC of HIGH against LOW expression {auc(R[far & S['high']], R[far & ~S['high']]):.3f} "
          f"(HIGH {int((far & S['high']).sum())}, LOW {int((far & ~S['high']).sum())})")
    print(f"  wild type: Spearman of expression with R42 {spearmanr(S['e'], R).statistic:+.3f} ; with dose {spearmanr(S['e'], C[H][kw]).statistic:+.3f}")

    print("\n" + "=" * 78)
    if p1 is None:
        print("VERDICT: UNINFORMATIVE (main set too small)")
    elif p1 and p2:
        print("VERDICT: at equal expression of the gene the mark still goes with recovery, and more than expression does at equal mark")
    elif p1:
        print("VERDICT: both go with recovery; not separated")
    else:
        print("VERDICT: the mark's association is accounted for by the gene's expression; model H's reading of the mark loses its support")
    return 0


if __name__ == "__main__":
    sys.exit(main())
