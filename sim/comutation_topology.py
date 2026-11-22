#!/usr/bin/env python3
"""E23 Part B — the complex of mutations found together in tumours: Betti numbers against
random tables that keep each tumour's and each gene's number of mutations within cancer type.

Pre-registration: protocol/PREREG-E23-size-energy-topology.md

Data (not redistributed): MSK-IMPACT 2017 (Zehir et al., Nat Med 2017), cBioPortal datahub,
Open Database License. Files expected in DATA: data_mutations.txt, data_clinical_sample.txt,
panel341.txt.

Usage:  python3 -P sim/comutation_topology.py --selftest
        python3 -P sim/comutation_topology.py            (one run)
"""
import hashlib
import os
import sys
from itertools import combinations

import numpy as np

DATA = os.environ.get("ELENCHUS_COMUT", "/mnt/data/xdev-cache/elenchus-geo/comut/msk_impact_2017")
SHA = "2623a33b3357c017a426cb188a26c11037c4f79c502025b7ab20db5711dbbb3e"
CLASSES = {"Missense_Mutation", "Nonsense_Mutation", "Frame_Shift_Del", "Frame_Shift_Ins", "Splice_Site", "In_Frame_Del",
           "In_Frame_Ins", "Translation_Start_Site", "Nonstop_Mutation", "5'Flank"}
N_GENES, KS, K_MAIN, N_NULL, SEED = 30, (3, 5, 10, 20), 5, 200, 23
STATS = ("pairs", "triples", "quadruples", "b0", "b1", "b2", "avoided triples", "avoided quadruples")
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- homology over the field with two elements
def rank2(cols):
    """rank over GF(2) of a matrix given as a list of columns, each an int bitset of rows."""
    piv = {}
    r = 0
    for c in cols:
        while c:
            low = c & -c
            if low in piv:
                c ^= piv[low]
            else:
                piv[low] = c
                r += 1
                break
    return r


def betti(nv, edges, tris, tets):
    """beta_0, beta_1, beta_2 of the complex with these faces (tuples of sorted vertex indices)."""
    ei = {e: i for i, e in enumerate(edges)}
    ti = {t: i for i, t in enumerate(tris)}
    r1 = rank2([(1 << a) | (1 << b) for a, b in edges])
    r2 = rank2([sum(1 << ei[f] for f in combinations(t, 2)) for t in tris])
    r3 = rank2([sum(1 << ti[f] for f in combinations(q, 3)) for q in tets])
    return nv - r1, len(edges) - r1 - r2, len(tris) - r2 - r3


# ---------------------------------------------------------------- the complex of a table
def bitsets(M):
    """M: tumours x genes boolean -> one int per gene, bit i set when tumour i carries the gene."""
    return [int.from_bytes(np.packbits(M[:, j], bitorder="little").tobytes(), "little") for j in range(M.shape[1])]


def supports(bits):
    """number of tumours carrying all genes of each pair, triple and quadruple with support >= 1 (pruned)."""
    n = len(bits)
    pair, tri, quad = {}, {}, {}
    for a, b in combinations(range(n), 2):
        x = bits[a] & bits[b]
        if x:
            pair[(a, b)] = x
    for (a, b), x in pair.items():
        for c in range(b + 1, n):
            if (a, c) in pair and (b, c) in pair:
                y = x & bits[c]
                if y:
                    tri[(a, b, c)] = y
    for (a, b, c), y in tri.items():
        for d in range(c + 1, n):
            if (a, b, d) in tri and (a, c, d) in tri and (b, c, d) in tri:
                z = y & bits[d]
                if z:
                    quad[(a, b, c, d)] = z
    cnt = lambda dct: {k: v.bit_count() for k, v in dct.items()}
    return cnt(pair), cnt(tri), cnt(quad)


def measures(bits, ks=KS):
    """-> {k: {stat: value}} and, for each k, the avoided quadruples with the support of their weakest triple."""
    n = len(bits)
    pair, tri, quad = supports(bits)
    out, avoided = {}, {}
    for k in ks:
        E = sorted(e for e, c in pair.items() if c >= k)
        T = sorted(t for t, c in tri.items() if c >= k)
        Q = sorted(q for q, c in quad.items() if c >= k)
        Es, Ts, Qs = set(E), set(T), set(Q)
        b0, b1, b2 = betti(n, E, T, Q)
        at = sum(1 for t in combinations(range(n), 3) if t not in Ts and all(f in Es for f in combinations(t, 2)))
        aq = []
        for q in combinations(range(n), 4):
            if q not in Qs:
                faces = list(combinations(q, 3))
                if all(f in Ts for f in faces):
                    aq.append((min(tri[f] for f in faces), quad.get(q, 0), q))
        out[k] = dict(zip(STATS, (len(E), len(T), len(Q), b0, b1, b2, at, len(aq))))
        avoided[k] = sorted(aq, reverse=True)
    return out, avoided


# ---------------------------------------------------------------- random tables
def curveball(rows, strata, rng, trades_per_row=5):
    """rows: list of sets of genes per tumour. Trades between two tumours of the same stratum keep each tumour's
    number of genes and each gene's number of tumours within the stratum."""
    rows = [set(r) for r in rows]
    for s in np.unique(strata):
        idx = [i for i in np.flatnonzero(strata == s) if rows[i]]
        if len(idx) < 2:
            continue
        for _ in range(trades_per_row * len(idx)):
            i, j = rng.choice(len(idx), 2, replace=False)
            a, b = rows[idx[i]], rows[idx[j]]
            only_a, only_b = a - b, b - a
            if not only_a or not only_b:
                continue
            pool = list(only_a | only_b)
            rng.shuffle(pool)
            common = a & b
            rows[idx[i]] = common | set(pool[:len(only_a)])
            rows[idx[j]] = common | set(pool[len(only_a):])
    return rows


def to_matrix(rows, n):
    M = np.zeros((len(rows), n), bool)
    for i, r in enumerate(rows):
        M[i, list(r)] = True
    return M


def null_stats(M, strata, n_null, seed):
    rng = np.random.default_rng(seed)
    rows = [set(np.flatnonzero(M[i])) for i in range(M.shape[0])]
    acc = {k: {s: [] for s in STATS} for k in KS}
    for _ in range(n_null):
        R = to_matrix(curveball(rows, strata, rng), M.shape[1])
        assert (R.sum(1) == M.sum(1)).all() and (R.sum(0) == M.sum(0)).all()
        m, _ = measures(bitsets(R))
        for k in KS:
            for s in STATS:
                acc[k][s].append(m[k][s])
    return acc


def zscore(obs, vals):
    mu, sd = float(np.mean(vals)), float(np.std(vals))
    if sd == 0:
        return 0.0 if obs == mu else float("inf") * np.sign(obs - mu), mu, sd
    return (obs - mu) / sd, mu, sd


# ---------------------------------------------------------------- printed lines
def table(obs, acc, title):
    say(f"  {title}")
    Z = {}
    for k in KS:
        parts = []
        for s in STATS:
            z, mu, sd = zscore(obs[k][s], acc[k][s])
            Z[(k, s)] = z
            parts.append(f"{s} {obs[k][s]} (random {mu:.1f} +/- {sd:.1f}; z {z:+.1f})")
        say(f"    at least {k:>2} tumours: " + " ; ".join(parts))
    return Z


def analyse(M, strata, genes, n_null=N_NULL, seed=SEED):
    obs, avoided = measures(bitsets(M))
    say(f"  {M.shape[0]} tumours, {M.shape[1]} genes, {len(np.unique(strata))} strata ; tumours with at least one of these genes: {int((M.sum(1) > 0).sum())}"
        f" ; with two or more: {int((M.sum(1) > 1).sum())}")
    Zs = table(obs, null_stats(M, strata, n_null, seed), f"against {n_null} random tables that keep the counts within cancer type")
    Zu = table(obs, null_stats(M, np.zeros(len(strata), int), n_null, seed + 1), f"against {n_null} random tables that ignore the cancer type")
    zb2 = Zs[(K_MAIN, "b2")]
    zc = max(abs(Zs[(K_MAIN, s)]) for s in ("pairs", "triples", "quadruples"))
    say(f"T1 (beta_2 at {K_MAIN} tumours differs from the stratified reference, |z| above 3 ; z = {zb2:+.1f}): {'CONFIRMED' if abs(zb2) > 3 else 'REFUTED'}")
    say(f"T2 (|z| of beta_2, {abs(zb2):.1f}, larger than the largest |z| of the counts without topology, {zc:.1f}): {'CONFIRMED' if abs(zb2) > zc else 'REFUTED'}")
    zs_, zu_ = abs(Zs[(K_MAIN, 'pairs')]), abs(Zu[(K_MAIN, 'pairs')])
    say(f"T3 (number of pairs at {K_MAIN} tumours: |z| ignoring the cancer type, {zu_:.1f}, larger than stratified, {zs_:.1f}): {'CONFIRMED' if zu_ > zs_ else 'REFUTED'}")
    top = avoided[K_MAIN][:5]
    say(f"  avoided quadruples at {K_MAIN} tumours (every three found together in at least {K_MAIN} tumours, the four in fewer), by support of the weakest triple:")
    for weakest, four, q in top:
        say(f"      {' + '.join(genes[i] for i in q)} : weakest triple in {weakest} tumours, the four together in {four}")
    if not top:
        say("      none")
    return obs, Zs, Zu, avoided


# ---------------------------------------------------------------- data
def load():
    import pandas as pd
    cl = pd.read_csv(os.path.join(DATA, "data_clinical_sample.txt"), sep="\t", comment="#")
    cl = cl.drop_duplicates("PATIENT_ID", keep="first")
    panel = set(open(os.path.join(DATA, "panel341.txt")).read().split("gene_list:")[1].split())
    m = pd.read_csv(os.path.join(DATA, "data_mutations.txt"), sep="\t", comment="#", usecols=["Hugo_Symbol", "Tumor_Sample_Barcode", "Variant_Classification"])
    m = m[m["Variant_Classification"].isin(CLASSES) & m["Hugo_Symbol"].isin(panel) & m["Tumor_Sample_Barcode"].isin(set(cl["SAMPLE_ID"]))]
    m = m.drop_duplicates(["Hugo_Symbol", "Tumor_Sample_Barcode"])
    top = m["Hugo_Symbol"].value_counts().sort_index().sort_values(ascending=False, kind="stable").head(N_GENES)
    genes = list(top.index)
    row = {s: i for i, s in enumerate(cl["SAMPLE_ID"])}
    M = np.zeros((len(cl), N_GENES), bool)
    gi = {g: j for j, g in enumerate(genes)}
    for g, s in zip(m["Hugo_Symbol"], m["Tumor_Sample_Barcode"]):
        if g in gi:
            M[row[s], gi[g]] = True
    ct = cl["CANCER_TYPE"].fillna("unknown")
    big = ct.map(ct.value_counts()) >= 20
    strata = pd.factorize(ct.where(big, "other"))[0]
    return M, strata, genes, list(top.values)


# ---------------------------------------------------------------- self-test
def selftest():
    ok = []
    tet_edges = list(combinations(range(4), 2))
    tet_tris = list(combinations(range(4), 3))
    ok.append(betti(4, tet_edges, tet_tris, []) == (1, 0, 1))                       # hollow tetrahedron: one void
    ok.append(betti(4, tet_edges, tet_tris, [(0, 1, 2, 3)]) == (1, 0, 0))           # filled
    ok.append(betti(3, [(0, 1), (0, 2), (1, 2)], [], []) == (1, 1, 0))              # circle
    ok.append(betti(2, [], [], []) == (2, 0, 0))                                    # two points
    oct_e = [e for e in combinations(range(6), 2) if e not in ((0, 1), (2, 3), (4, 5))]
    oct_t = [t for t in combinations(range(6), 3) if all(e in oct_e for e in combinations(t, 2))]
    ok.append(betti(6, oct_e, oct_t, []) == (1, 0, 1))                              # octahedron: one void
    ok.append(rank2([0b011, 0b110, 0b101]) == 2)
    # a table with independent mutations inside three cancer types of different frequencies
    rng = np.random.default_rng(5)
    n, g = 3000, 12
    strata = rng.integers(0, 3, n)
    freq = np.array([[0.30, 0.05, 0.10], [0.05, 0.30, 0.10], [0.15, 0.15, 0.15]] * 4)          # gene x type
    M = rng.random((n, g)) < freq[:, strata].T
    genes = [f"G{j}" for j in range(g)]
    say("SELFTEST 1 (independent mutations inside three cancer types)")
    obs, Zs, Zu, _ = analyse(M, strata, genes, n_null=40, seed=1)
    ok.append(abs(Zs[(K_MAIN, "b2")]) < 3 and abs(Zs[(K_MAIN, "pairs")]) < 3)        # the stratified reference is calibrated
    ok.append(max(abs(Zu[(k, s)]) for k in KS for s in ("pairs", "triples")) > 3)   # ignoring the type sees a false structure
    # a planted avoided quadruple: genes 0-3 frequent together three by three, never the four
    M2 = M.copy()
    M2[:600, :4] = True
    drop = rng.integers(0, 4, 600)
    M2[np.arange(600), drop] = False
    say("SELFTEST 2 (planted: four genes found three by three, never the four)")
    obs2, Zs2, _, av2 = analyse(M2, strata, genes, n_null=40, seed=2)
    ok.append(any(q == (0, 1, 2, 3) and four == 0 for _, four, q in av2[K_MAIN]))
    ok.append(av2[K_MAIN][0][2] == (0, 1, 2, 3))
    R = to_matrix(curveball([set(np.flatnonzero(M[i])) for i in range(n)], strata, np.random.default_rng(3)), g)
    ok.append(all((R[strata == s].sum(0) == M[strata == s].sum(0)).all() for s in range(3)) and (R.sum(1) == M.sum(1)).all() and (R != M).any())
    ok.append(zscore(5, [5, 5, 5])[0] == 0.0)
    print("SELFTEST", "PASS" if all(ok) else "FAIL", ok)
    return all(ok)


def main():
    say("E23 PART B — THE COMPLEX OF MUTATIONS FOUND TOGETHER IN TUMOURS (MSK-IMPACT 2017; one sample per patient)")
    k1 = hashlib.sha256(open(os.path.join(DATA, "data_mutations.txt"), "rb").read()).hexdigest() == SHA
    say(f"[{'PASS' if k1 else 'FAIL'}] K1 the mutation table has the registered checksum")
    if not k1:
        say("STOP: a safeguard failed; no result is read.")
    else:
        M, strata, genes, counts = load()
        say("  the 30 genes mutated in the most patients: " + ", ".join(f"{g} {c}" for g, c in zip(genes, counts)))
        say("  a set of genes is a face when at least k tumours carry all of them ; beta_1 counts loops, beta_2 voids")
        analyse(M, strata, genes)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "results", "comutation_topology_log.txt"), "w") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    main()
