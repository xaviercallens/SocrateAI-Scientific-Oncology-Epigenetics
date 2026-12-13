#!/usr/bin/env python3
"""EXPLORATORY (not registered). Captures the arrays that a registered analysis feeds to obs.compare, on a COPY of a run folder.
Usage: CELLGEMMA_DIR=... python3 -I -B capture_arrays.py FROZEN_SIM_DIR MODULE OUT_COPY NPZ [FIRST_RUN_NPZ]
Written 2026-12-12 by a language model (Claude). Saves truth (P,G) and every arm (P,G) so that blends can be explored on CPU."""
import importlib, os, sys
import numpy as np
sim, module, out, npz = sys.argv[1:5]
extra = sys.argv[5:6]
sys.path.insert(0, sim)
sys.dont_write_bytecode = True
mod = importlib.import_module(module)
orig = mod.obs.compare
store = {}
def wrapped(truth, arms):
    store["truth"] = np.asarray(truth)
    for k, v in arms.items():
        store["arm_" + k] = np.asarray(v)
    return orig(truth, arms)
mod.obs.compare = wrapped
md = os.environ["CELLGEMMA_DIR"]
mod.runner.MODEL_DIR = md
mod.analyse(md, out, *extra)
np.savez_compressed(npz, **store)
print("saved", npz, {k: v.shape for k, v in store.items()})
