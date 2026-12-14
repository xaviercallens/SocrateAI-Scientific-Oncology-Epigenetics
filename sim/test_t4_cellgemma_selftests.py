"""Runs each T4 CellGemma module's own self-test (stand-in model, no GPU, no
weights) under pytest, each in a fresh isolated interpreter.

Written 2026-12-05 by a language model (Claude). Not human-checked.

These modules need torch; where it is missing (for example a bare `uv run
pytest` environment) the tests are SKIPPED, not passed.
"""
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
MODULES = [
    ("t4_cellgemma_baselines.py", "BASELINE SELF-TEST"),
    ("t4_cellgemma_runner.py", "SELF-TEST (mock data"),
    ("t4_cellgemma_fidelity.py", "FIDELITY SELF-TEST"),
    ("t4_cellgemma_null.py", "NULL-RUNNER SELF-TEST"),
    ("t4_cellgemma_v3.py", "V3 SELF-TEST"),
    ("t4_cellgemma_obs.py", "OBS SELF-TEST"),
    ("t4_cellgemma_obs_cells.py", "OBS-CELLS SELF-TEST"),
    ("t4_obs_exploratory.py", "EXPLORATORY SELF-TEST"),
    ("orgagemma_indep_preflight.py", "ORGAGEMMA PREFLIGHT SELF-TEST"),
    ("orgagemma_indep_sites.py", "INDEPENDENT-SITES SELF-TEST"),
    ("cellgemma_next_preflight.py", "CELLGEMMA NEXT PREFLIGHT SELF-TEST"),
    ("t4_cellgemma_confirm.py", "CONFIRM SELF-TEST"),
    ("cellgemma_signature_bank.py", "SIGNATURE BANK SELF-TEST"),
    ("orgagemma_v2.py", "ORGAGEMMA V2 SELF-TEST"),
    ("orgacell_cellgemma_bridge.py", "BRIDGE SELF-TEST"),
    ("orgacell_cellgemma_bridge_loop2.py", "LOOP2 SELF-TEST"),
    ("t4_cellgemma_replicate.py", "REPLICATE SELF-TEST"),
    ("orgacell_tissue_match.py", "TISSUE MATCH SELF-TEST"),
    ("orgacell_tissue_match_preflight.py", "TISSUE MATCH PREFLIGHT SELF-TEST"),
    ("orgacell_tissue_match_run.py", "TISSUE MATCH RUN SELF-TEST"),
    ("perturb_signatures.py", "PERTURB SIGNATURES SELF-TEST"),
    ("hepg2_controls.py", "HEPG2 CONTROLS SELF-TEST"),
    ("t4_cellgemma_hepg2.py", "HEPG2 SELF-TEST"),
    ("gene_modules.py", "GENE MODULES SELF-TEST"),
    ("orgacell_modules_preflight.py", "MODULES PREFLIGHT SELF-TEST"),
    ("orgacell_modules_run.py", "MODULES RUN SELF-TEST"),
    ("orgacell_reserve_preflight.py", "RESERVE PREFLIGHT SELF-TEST"),
    ("orgacell_reserve_run.py", "RESERVE RUN SELF-TEST"),
    ("orgacell_liver_run.py", "LIVER RUN SELF-TEST"),
    ("orgacell_autoresearch.py", "AUTORESEARCH SELF-TEST"),
    ("orgacell_bridges.py", "BRIDGES SELF-TEST"),
    ("orgagemma_v3.py", "ORGAGEMMA V3 SELF-TEST"),
    ("orgagemma_v3_preflight.py", "ORGAGEMMA V3 PREFLIGHT SELF-TEST"),
    ("orgagemma_v3_sites.py", "ORGAGEMMA V3 SITES SELF-TEST"),
    ("orgagemma_v3_calibrated.py", "ORGAGEMMA V3 CALIBRATED SELF-TEST"),
    ("orgagemma_v31_sites.py", "ORGAGEMMA V31 SITES SELF-TEST"),
    ("orgagemma_v31_preflight.py", "ORGAGEMMA V31 PREFLIGHT SELF-TEST"),
    ("orgagemma_v4.py", "ORGAGEMMA V4 SELF-TEST"),
    ("orgagemma_v4_preflight.py", "ORGAGEMMA V4 PREFLIGHT SELF-TEST"),
    ("orgagemma_v4_within_preflight.py", "ORGAGEMMA V4 WITHIN PREFLIGHT SELF-TEST"),
    ("orgacell_bridges_run.py", "BRIDGES RUN SELF-TEST"),
    ("jurkat_controls.py", "JURKAT CONTROLS SELF-TEST"),
    ("t4_cellgemma_jurkat.py", "JURKAT SELF-TEST"),
    ("cellgemma_g4_preflight.py", "G4 PREFLIGHT SELF-TEST"),
    ("t4_cellgemma_jurkat_g4.py", "G4 SELF-TEST"),
    ("biolm_heldout_tasks.py", "BIOLM HELDOUT TASKS SELF-TEST"),
    ("biolm_heldout_preflight.py", "BIOLM HELDOUT PREFLIGHT SELF-TEST"),
]


@pytest.mark.parametrize("module,banner", MODULES, ids=[m for m, _ in MODULES])
def test_selftest(module, banner):
    pytest.importorskip("torch")
    pytest.importorskip("transformers")
    # One computation thread, as in the documented run commands: with the default the engine's worker
    # processes and the BLAS threads oversubscribe the cores (a 70 s self-test then exceeds 1,200 s).
    env = {**os.environ, "CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
           "MKL_NUM_THREADS": "1"}
    p = subprocess.run([sys.executable, "-B", os.path.join(HERE, module), "--selftest"],
                       capture_output=True, text=True, env=env, timeout=1200)
    tail = "\n".join(p.stdout.splitlines()[-15:]) + p.stderr[-2000:]
    assert p.returncode == 0, tail
    line = next((x for x in p.stdout.splitlines() if banner in x), "")
    assert line, tail
    done, total = line.rsplit(" ", 2)[-2].split("/")
    assert done == total, line
