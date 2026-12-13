#!/usr/bin/env python3
"""Export a Replogle 2022 `*_raw_bulk_01.h5ad` to npz with exactly what
score_pearson_delta.load_bulk returns, so that the GPU environment (no h5py)
can read it. The h5ad's sha256 is stored inside.

Written 2026-12-05 by a language model (Claude). Not human-checked.

    uv run --no-project --with numpy --with h5py python -I replogle_bulk_npz.py IN.h5ad OUT.npz
"""
import hashlib
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(src: str, dst: str) -> None:
    import score_pearson_delta as sp
    b = sp.load_bulk(src)
    np.savez(dst, X=b["X"], genes=np.array(b["genes"]), target=b["target"], nt=b["nt"],
             n_cells=b["n_cells"], ad=b["ad"], h5ad_sha256=np.array(sha256(src)))
    print(dst, b["X"].shape, "targets", len(set(b["target"][~b["nt"]])), "sha", sha256(dst))


if __name__ == "__main__":
    main(*sys.argv[1:3])
