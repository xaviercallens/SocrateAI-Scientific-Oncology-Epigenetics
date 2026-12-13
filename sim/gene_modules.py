#!/usr/bin/env python3
"""Known gene modules as a membership matrix (OrgaCell x CellGemma loop 5).

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.

Source: MSigDB Hallmark gene sets, release 2023.2.Hs (50 sets, 4,384 genes), file
h.all.v2023.2.Hs.symbols.gmt, Creative Commons Attribution 4.0 (Liberzon et al. 2015, Cell Systems
1:417). The file is read as data; it is not redistributed.

    python3 -I -B sim/gene_modules.py --selftest
"""
from __future__ import annotations

import os
import sys

import numpy as np

HALLMARK = "/mnt/disks/disk-socrateai-local-1/msigdb_hallmark_2023_2/h.all.v2023.2.Hs.symbols.gmt"
HALLMARK_SHA = "8ff1f036f0988c99d42cf9e5ea24d355f10b8ece5e0d4f6edf26a0458f480780"
MIN_GENES = 5


def read_gmt(path):
    """{set name: gene symbols in upper case, duplicates removed, file order kept}."""
    sets = {}
    with open(path) as fh:
        for line in fh:
            p = line.rstrip("\n").split("\t")
            if len(p) < 3 or not p[0]:
                continue
            if p[0] in sets:
                raise ValueError(f"set {p[0]} appears twice")
            sets[p[0]] = list(dict.fromkeys(g.strip().upper() for g in p[2:] if g.strip()))
    return sets


def module_matrix(sets, universe=None, min_genes=MIN_GENES):
    """Membership matrix M (sets x genes, 0/1), its genes (sorted) and the names of the sets kept.

    universe: optional collection of symbols; genes outside it are dropped first. Sets left with
    fewer than min_genes genes are dropped. A row of M is used like a signature: its score in a
    section is the mean of the z-scored expression of its genes, up to a constant.
    """
    uni = None if universe is None else set(universe)
    kept = {n: [g for g in gs if uni is None or g in uni] for n, gs in sets.items()}
    kept = {n: gs for n, gs in kept.items() if len(gs) >= min_genes}
    genes = sorted({g for gs in kept.values() for g in gs})
    col = {g: i for i, g in enumerate(genes)}
    M = np.zeros((len(kept), len(genes)), np.float32)
    for i, gs in enumerate(kept.values()):
        M[i, [col[g] for g in gs]] = 1.0
    return M, genes, list(kept)


def selftest() -> int:
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "m.gmt")
        with open(p, "w") as fh:
            fh.write("A\turl\tg1\tG2\tg3\tg2\t\n")
            fh.write("B\turl\tG3\tG4\n")
            fh.write("C\turl\tG9\n")
            fh.write("\n")
        sets = read_gmt(p)
        ck("reader: upper case, duplicates and empty fields removed, order kept",
           sets == {"A": ["G1", "G2", "G3"], "B": ["G3", "G4"], "C": ["G9"]}, sets)
        M, genes, names = module_matrix(sets, min_genes=2)
        ck("matrix: one row per set kept, one column per gene, 1 for members",
           names == ["A", "B"] and genes == ["G1", "G2", "G3", "G4"]
           and M.tolist() == [[1, 1, 1, 0], [0, 0, 1, 1]], (names, genes, M.tolist()))
        M2, genes2, names2 = module_matrix(sets, universe=["G1", "G2", "G4", "G9"], min_genes=2)
        ck("universe: outside genes are dropped first, then sets that became too small",
           names2 == ["A"] and genes2 == ["G1", "G2"] and M2.tolist() == [[1, 1]], (names2, genes2))
        with open(p, "a") as fh:
            fh.write("A\turl\tG5\tG6\n")
        try:
            read_gmt(p)
            ck("a set name that appears twice is refused", False)
        except ValueError:
            ck("a set name that appears twice is refused", True)
    print(f"\nGENE MODULES SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    print(__doc__)
