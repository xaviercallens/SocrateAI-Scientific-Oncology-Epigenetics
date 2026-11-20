#!/usr/bin/env python3
"""G4l — remove the mark, keep the transcription (protocol/PREREG-G4l-setd2-knockout.md)

    python3 sim/setd2_knockout.py DIR > results/setd2_knockout_log.txt

DIR holds the GSE198673 series matrix, the GSE198670 day-0 peak and
bedgraph files, the EPIC hg38 manifest (Zhou lab) and GENCODE v29 basic.
`--selftest` checks the weighted coverage on made-up intervals.
"""
from __future__ import annotations

import gzip
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chromatin_lag import inside  # noqa: E402
from confirm_other_lines import auc  # noqa: E402
from mark_dose import dose  # noqa: E402
from transcription_or_mark import classes, strat_auc  # noqa: E402

RNG = np.random.default_rng(2026)
W = 2500
SHA = {"GSE198673_series_matrix.txt.gz": "", "EPIC.hg38.manifest.tsv.gz": "93fc4de1", "gencode.v29.basic.annotation.gtf.gz": "ca76f6b9",
       "GSM5954784_EV0K36_Rep1_peaks.broadPeak.gz": "83861002", "GSM5954790_EV0K36_Rep2_peaks.broadPeak.gz": "8a555e87",
       "GSM5954787_SK0K36_Rep1_peaks.broadPeak.gz": "8f526aef", "GSM5954793_SK0K36_Rep2_peaks.broadPeak.gz": "8f636825",
       "GSM5954820_OEVD0_totalRNAseq_CPM.sorted.bedgraph.gz": "a5b8caa3", "GSM5954824_O786WD0_totalRNAseq_CPM.sorted.bedgraph.gz": "fc6f8b09",
       "GSM5954828_SK0D0_totalRNAseq_CPM.sorted.bedgraph.gz": "5ce91595", "GSM5954832_O786MD0_totalRNAseq_CPM.sorted.bedgraph.gz": "3a4ff816"}
PEAKS = {"EV": ("GSM5954784_EV0K36_Rep1_peaks.broadPeak.gz", "GSM5954790_EV0K36_Rep2_peaks.broadPeak.gz"),
         "KO": ("GSM5954787_SK0K36_Rep1_peaks.broadPeak.gz", "GSM5954793_SK0K36_Rep2_peaks.broadPeak.gz")}
RNA = {"EV": ("GSM5954820_OEVD0_totalRNAseq_CPM.sorted.bedgraph.gz", "GSM5954824_O786WD0_totalRNAseq_CPM.sorted.bedgraph.gz"),
       "KO": ("GSM5954828_SK0D0_totalRNAseq_CPM.sorted.bedgraph.gz", "GSM5954832_O786MD0_totalRNAseq_CPM.sorted.bedgraph.gz")}
METH = {"EV": ("GSM5954852", "GSM5954853", "GSM5954854", "GSM5954855"), "KO": ("GSM5954856", "GSM5954857", "GSM5954858", "GSM5954859")}
CHROMS = [f"chr{i}" for i in range(1, 23)] + ["chrX"]


def read(d, name):
    raw = (d / name).read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    if SHA[name] and not h.startswith(SHA[name]):
        raise SystemExit(f"BLOCKED: checksum of {name}")
    return raw, h[:8]


def merge(lst, shift=0):
    lst = sorted((s + shift, e + shift) for s, e in lst)
    ms, me = [], []
    for s, e in lst:
        if ms and s <= me[-1]:
            me[-1] = max(me[-1], e)
        else:
            ms.append(s); me.append(e)
    return np.array(ms), np.array(me)


def load_peaks(d, names, shift=0):
    iv: dict[str, list] = {}
    for n in names:
        for line in gzip.decompress(read(d, n)[0]).decode().splitlines():
            c, s, e = line.split("\t")[:3]
            iv.setdefault(c, []).append((int(s), int(e)))
    return {c: merge(v, shift) for c, v in iv.items()}


def weighted_upto(s, e, w, x):
    """Integral of the step function (value w on [s, e), disjoint sorted) below x."""
    cum = np.concatenate([[0.0], np.cumsum((e - s) * w)])
    i = np.searchsorted(s, x, side="right")
    j = np.maximum(i - 1, 0)
    part = np.where(i > 0, np.clip(np.minimum(x, e[j]) - s[j], 0, None) * w[j], 0.0)
    return cum[j] * (i > 0) + part


def load_bedgraph(d, name):
    """{chrom: [(s, e, |v|) for the plus track, same for the minus track]}; zero intervals dropped."""
    t = pd.read_csv(d / name, sep="\t", header=None, names=["c", "s", "e", "v"], dtype={"c": str})
    read(d, name)
    t = t[t["c"].isin(CHROMS) & (t["v"] != 0)]
    out = {}
    for c, g in t.groupby("c"):
        tracks = []
        for sel in (g["v"] > 0, g["v"] < 0):
            h = g[sel].sort_values("s")
            tracks.append((h["s"].to_numpy(), h["e"].to_numpy(), np.abs(h["v"].to_numpy(float))))
        out[c] = tracks
    return out


def transcription(bg, chrom, pos, w=W):
    T = np.zeros(len(pos))
    for c in np.unique(chrom):
        if c not in bg:
            continue
        k = chrom == c
        for s, e, v in bg[c]:
            if len(s):
                T[k] += weighted_upto(s, e, v, pos[k] + w + 1) - weighted_upto(s, e, v, pos[k] - w)
    return T / (2 * w + 1)


def selftest() -> int:
    s, e, w = np.array([0, 10]), np.array([5, 20]), np.array([2.0, 1.0])
    got = weighted_upto(s, e, w, np.array([0, 3, 5, 7, 15, 30]))
    ok = np.allclose(got, [0, 6, 10, 10, 15, 20])
    bg = {"chr1": [(s, e, w), (np.array([2]), np.array([4]), np.array([3.0]))]}
    T = transcription(bg, np.array(["chr1"]), np.array([2]), w=2)       # window [0, 5): 2*5 + 3*2 = 16, over 5
    ok &= np.allclose(T, [16 / 5])
    print("selftest", "PASS" if ok else f"FAIL {got} {T}")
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
    print("G4l — REMOVE THE MARK, KEEP THE TRANSCRIPTION: 786-O empty vector (EV) and SETD2 knockout (KO), one 24 h pulse of decitabine, "
          "EPIC at day 0, 5, 15, 39 (GSE198673); H3K36me3 peaks and total RNA-seq at day 0 (GSE198670)")
    _, hm = read(d, "GSE198673_series_matrix.txt.gz")
    print(f"  series matrix sha256 prefix {hm}")

    man = pd.read_csv(d / "EPIC.hg38.manifest.tsv.gz", sep="\t", usecols=["CpG_chrm", "CpG_beg", "Probe_ID", "type"], dtype={"CpG_chrm": str})
    read(d, "EPIC.hg38.manifest.tsv.gz")
    man = man[man["CpG_chrm"].isin(CHROMS) & man["CpG_beg"].notna() & man["Probe_ID"].str.startswith("cg")].drop_duplicates("Probe_ID").set_index("Probe_ID")
    chrom = man["CpG_chrm"].to_numpy()
    pos = man["CpG_beg"].to_numpy(float).astype(int) + 1
    design = (man["type"].to_numpy() == "I").astype(int)

    # gene bodies
    gs, ge, gc, tss = {}, {}, {}, {}
    with gzip.open(d / "gencode.v29.basic.annotation.gtf.gz", "rt") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = line.split("\t", 9)
            if f[2] != "gene" or f[0] not in CHROMS:
                continue
            s, e = int(f[3]), int(f[4])
            tss.setdefault(f[0], []).append(s if f[6] == "+" else e)
            if 'gene_type "protein_coding"' in f[8]:
                gs.setdefault(f[0], []).append(s); ge.setdefault(f[0], []).append(e)
    read(d, "gencode.v29.basic.annotation.gtf.gz")
    body = np.zeros(len(pos), bool)
    for c in CHROMS:
        k = chrom == c
        if not k.any() or c not in gs:
            continue
        x = pos[k]
        n_in = np.searchsorted(np.sort(gs[c]), x, side="right") - np.searchsorted(np.sort(ge[c]), x, side="left")
        t = np.sort(tss[c])
        i = np.searchsorted(t, x)
        near = np.minimum(np.abs(x - t[np.clip(i - 1, 0, len(t) - 1)]), np.abs(t[np.clip(i, 0, len(t) - 1)] - x))
        body[k] = (n_in == 1) & (near >= 2000)
    print(f"  mapped EPIC CpG probes on autosomes and X: {len(pos)} ; gene-body probes: {body.sum()} (design I {int(design[body].sum())})")

    pk = {line: load_peaks(d, PEAKS[line]) for line in PEAKS}
    C = dose(pk["EV"], chrom, pos)
    IN = {line: inside(pk[line], chrom, pos) for line in PEAKS}
    c_sh = dose(load_peaks(d, PEAKS["EV"], shift=1_000_000), chrom, pos)
    Trep = {}
    for line, names in RNA.items():
        Trep[line] = [transcription(load_bedgraph(d, n), chrom, pos) for n in names]
    T = {line: np.log2(1 + (r[0] + r[1]) / 2) for line, r in Trep.items()}

    m = pd.read_csv(d / "GSE198673_series_matrix.txt.gz", sep="\t", comment="!", index_col=0).reindex(man.index)
    B = {line: m[list(ids)].to_numpy(float) for line, ids in METH.items()}

    def eligible(drop):
        return {line: ~np.isnan(b).any(1) & (b[:, 0] >= 0.8) & (b[:, 1] <= b[:, 0] - drop) for line, b in B.items()}

    drop = 0.3
    EL = eligible(drop)
    if min((EL[line] & body).sum() for line in B) < 2000:
        drop = 0.2
        EL = eligible(drop)
    with np.errstate(invalid="ignore", divide="ignore"):
        R39 = {line: (b[:, 3] - b[:, 1]) / (b[:, 0] - b[:, 1]) for line, b in B.items()}
        R15 = {line: (b[:, 2] - b[:, 1]) / (b[:, 0] - b[:, 1]) for line, b in B.items()}
    for line in B:
        e = EL[line] & body
        print(f"  {line}: eligible gene-body probes {e.sum()} (drop required {drop}) ; median beta day 0 / 5 / 15 / 39 on them: "
              + " / ".join(f"{np.median(B[line][e, j]):.3f}" for j in range(4)))

    print("\nCONTROLS")
    ok = True
    sev, sko = IN["EV"][body].mean(), IN["KO"][body].mean()
    c = sko <= 0.5 * sev
    if "--l1-from-paper" in sys.argv:          # G4l-b (protocol/PREREG-G4l-b-setd2-knockout-rerun.md)
        print(f"[SKIP] L1 replaced by the paper's Western blot (tier L, not checked here); peaks inside: EV {100 * sev:.1f} %, KO {100 * sko:.1f} %")
    else:
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] L1 the mark is gone: gene-body probes inside a peak, EV {100 * sev:.1f} %, KO {100 * sko:.1f} % (needs KO <= half of EV)")
    r = spearmanr(T["EV"][body], T["KO"][body]).statistic
    c = r >= 0.7
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] L2 transcription persists: Spearman of EV with KO transcription over gene-body probes {r:.3f} (needs >= 0.7)")
    for line in RNA:
        r = spearmanr(Trep[line][0][body], Trep[line][1][body]).statistic
        c = r >= 0.9
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] L3 RNA replicates, {line}: Spearman {r:.3f} (needs >= 0.9)")
    tb = T["EV"][body]
    q1, q2 = np.quantile(tb, [1 / 3, 2 / 3])
    mk = C[body] > 0
    top, bot = mk[tb > q2].mean(), mk[tb <= q1].mean()
    c = top >= 2 * bot
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] L4 the mark follows transcription in EV: MARK {100 * top:.1f} % in the top third, {100 * bot:.1f} % in the bottom third (needs a ratio >= 2)")
    kc = EL["EV"] & EL["KO"] & body
    nmark, nfar = int((kc & (C > 0)).sum()), int((kc & (C == 0)).sum())
    c = min((EL[line] & body).sum() for line in B) >= 2000 and nmark >= 200 and nfar >= 200
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] L5 sizes: eligible gene-body probes EV {(EL['EV'] & body).sum()}, KO {(EL['KO'] & body).sum()} ; common set {kc.sum()}, MARK {nmark}, FAR {nfar}")
    ke = EL["EV"] & body
    st_e = classes(T["EV"][ke]) * 2 + design[ke]
    v_sh = strat_auc(R39["EV"][ke], c_sh[ke] > 0, c_sh[ke] == 0, st_e)[0]
    c = 0.45 <= v_sh <= 0.55
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] L6 peaks moved by 1,000,000 bases: Q1 quantity {v_sh:.3f} (needs 0.45 to 0.55)")
    if not ok:
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPREDICTIONS")
    R, mark, far, ch = R39["EV"][ke], C[ke] > 0, C[ke] == 0, chrom[ke]
    v1, kept, out, _ = strat_auc(R, mark, far, st_e)
    lo, hi = boot(lambda s: strat_auc(R[s], mark[s], far[s], st_e[s])[0], ch)
    print(f"  EV, R39, {ke.sum()} probes: AUC of MARK against FAR at fixed transcription {v1:.3f} [{lo:.3f}, {hi:.3f}] ({kept} strata kept, {out} left out) ; "
          f"without strata {auc(R[mark], R[far]):.3f}")
    p1 = v1 >= 0.55 and lo > 0.5
    print(f"Q1 (positive control; >= 0.55, lower bound > 0.5): {verdict(p1)}")

    mark, far, ch = C[kc] > 0, C[kc] == 0, chrom[kc]
    st_t = classes(T["EV"][kc]) * 2 + design[kc]
    dcl = np.digitize(C[kc], [0, 0.1, 0.25, 0.5], right=True) * (C[kc] > 0)
    st_m = dcl * 2 + design[kc]
    Ra, Rb = R39["EV"][kc], R39["KO"][kc]
    hiE = T["EV"][kc] > np.median(T["EV"][kc])
    hiK = T["KO"][kc] > np.median(T["KO"][kc])

    def q2stat(s):
        return strat_auc(Ra[s], mark[s], far[s], st_t[s])[0] - strat_auc(Rb[s], mark[s], far[s], st_t[s])[0]

    def q3stat(s):
        return strat_auc(Ra[s], hiE[s], ~hiE[s], st_m[s])[0] - strat_auc(Rb[s], hiK[s], ~hiK[s], st_m[s])[0]

    a2, b2 = strat_auc(Ra, mark, far, st_t)[0], strat_auc(Rb, mark, far, st_t)[0]
    lo, hi = boot(q2stat, ch)
    print(f"  common set, {kc.sum()} probes: mark at fixed transcription, EV {a2:.3f}, KO {b2:.3f} ; difference {a2 - b2:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"    median R39: EV MARK {np.median(Ra[mark]):.3f}, FAR {np.median(Ra[far]):.3f} ; KO MARK {np.median(Rb[mark]):.3f}, FAR {np.median(Rb[far]):.3f}")
    p2 = a2 - b2 > 0 and lo > 0
    print(f"Q2 (difference > 0, lower bound > 0): {verdict(p2)}")
    a3, b3 = strat_auc(Ra, hiE, ~hiE, st_m)[0], strat_auc(Rb, hiK, ~hiK, st_m)[0]
    lo, hi = boot(q3stat, ch)
    lo4, hi4 = boot(lambda s: strat_auc(Rb[s], hiK[s], ~hiK[s], st_m[s])[0], ch)
    print(f"  common set: transcription (high against low) at fixed mark, EV {a3:.3f}, KO {b3:.3f} [{lo4:.3f}, {hi4:.3f}] ; difference {a3 - b3:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    print(f"    median R39: EV HIGH {np.median(Ra[hiE]):.3f}, LOW {np.median(Ra[~hiE]):.3f} ; KO HIGH {np.median(Rb[hiK]):.3f}, LOW {np.median(Rb[~hiK]):.3f}")
    p3 = a3 - b3 > 0 and lo > 0
    print(f"Q3 (decisive; difference > 0, lower bound > 0): {verdict(p3)}")
    print(f"Q4 (strong form; KO <= 0.55): {verdict(b3 <= 0.55)}")

    print("\nDESCRIPTIVE (tier X, no prediction)")
    for nm, RR in (("R15", R15), ("R39", R39)):
        print(f"  {nm} on the common set: " + " ; ".join(
            f"{line} median {np.median(RR[line][kc]):.3f}" for line in RR) + f" ; all eligible, not gene body: EV {np.median(RR['EV'][EL['EV'] & ~body]):.3f}, KO {np.median(RR['KO'][EL['KO'] & ~body]):.3f}")
    a15 = strat_auc(R15["EV"][kc], mark, far, st_t)[0], strat_auc(R15["KO"][kc], mark, far, st_t)[0]
    b15 = strat_auc(R15["EV"][kc], hiE, ~hiE, st_m)[0], strat_auc(R15["KO"][kc], hiK, ~hiK, st_m)[0]
    print(f"  R15: mark at fixed transcription EV {a15[0]:.3f}, KO {a15[1]:.3f} ; transcription at fixed mark EV {b15[0]:.3f}, KO {b15[1]:.3f}")
    q = np.quantile(T["EV"][kc], [1 / 3, 2 / 3])
    for lab, sel in (("bottom", T["EV"][kc] <= q[0]), ("middle", (T["EV"][kc] > q[0]) & (T["EV"][kc] <= q[1])), ("top", T["EV"][kc] > q[1])):
        print(f"  EV transcription {lab} third: median R39 EV {np.median(Ra[sel]):.3f}, KO {np.median(Rb[sel]):.3f} (n {int(sel.sum())})")

    print("\n" + "=" * 78)
    if p2 and p3:
        print("VERDICT: without SETD2 the advantage of marked and of transcribed gene bodies both fall: supports the mark reading (model H)")
    elif p2:
        print("VERDICT: the advantage of transcription survives the loss of the mark: supports a route other than H3K36me3")
    else:
        print("VERDICT: recovery in marked regions does not depend on SETD2: against model H")
    return 0


if __name__ == "__main__":
    sys.exit(main())
