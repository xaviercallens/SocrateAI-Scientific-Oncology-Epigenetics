"""Synthetic tests only. No number here is an observation."""
import os
import sys

import numpy as np
import pytest

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import score_pearson_delta as s  # noqa: E402

RNG = np.random.default_rng(0)
G = 200


def test_pearson_matches_numpy_and_signs():
    a, b = RNG.normal(size=G), RNG.normal(size=G)
    assert s.pearson(a, b) == pytest.approx(np.corrcoef(a, b)[0, 1])
    assert s.pearson(a, a) == pytest.approx(1)
    assert s.pearson(-a, a) == pytest.approx(-1)
    assert s.pearson(3 * a + 7, a) == pytest.approx(1)


def test_constant_prediction_is_nan_not_zero():
    assert np.isnan(s.pearson(np.zeros(G), RNG.normal(size=G)))


def test_non_finite_and_shape_are_errors():
    with pytest.raises(ValueError):
        s.pearson(np.array([1, np.nan, 2]), np.arange(3))
    with pytest.raises(ValueError):
        s.pearson(np.arange(4), np.arange(3))


def test_top_k_uses_truth_only():
    truth = np.zeros(G)
    truth[[3, 7, 11]] = [5, -9, 1]
    assert list(s.top_k_idx(truth, 3)) == [7, 3, 11]


def test_zero_residual_equals_mean_shift_and_clip_applies():
    ctrl = RNG.uniform(0, 2, size=(4, G))
    md = RNG.normal(size=G)
    base = s.predicted_delta(ctrl, md)
    assert np.array_equal(base, s.predicted_delta(ctrl, md, np.zeros_like(ctrl)))
    assert np.array_equal(base, (np.maximum(0, ctrl + md) - ctrl).mean(0))
    low = s.predicted_delta(ctrl, np.full(G, -100.0))
    assert np.allclose(low, -ctrl.mean(0))


def test_residual_is_added_to_the_baseline_not_scored_alone():
    ctrl = np.full((1, G), 5.0)
    md, r = RNG.normal(size=G) * .1, RNG.normal(size=G) * .1
    d = s.predicted_delta(ctrl, md, r[None])
    assert np.allclose(d, md + r)
    assert s.pearson(d, md + r) == pytest.approx(1)
    assert s.pearson(r, md + r) < .95


def test_align_by_symbol():
    genes = [f"G{i}" for i in range(G)]
    v = RNG.normal(size=(2, G))
    perm = RNG.permutation(G)
    assert np.array_equal(s.align(v[:, perm], [genes[i] for i in perm], genes), v)
    with pytest.raises(ValueError):
        s.align(v[:, :-1], genes[:-1], genes)
    with pytest.raises(ValueError):
        s.align(v, ["G0"] * G, genes)


def test_duplicate_symbols_are_summed_and_pool_is_cell_weighted():
    X, g = s.collapse_genes(np.array([[1., 2., 3.]]), ["a", "B", "A"])
    assert g == ["A", "B"] and X.tolist() == [[4., 2.]]
    assert s.pool(np.array([[0.], [10.]]), np.array([9, 1])).tolist() == [1.0]


def toy():
    """Decoder genes in one order, file genes shuffled plus one gene it lacks."""
    genes = [f"G{i}" for i in range(G)]
    base = RNG.uniform(1, 50, size=G - 1)
    pert = base.copy()
    pert[:10] *= .2
    perm = RNG.permutation(G - 1)
    X = np.stack([base, pert, pert])[:, perm]
    bulk = {"X": X, "genes": [genes[i] for i in perm],
            "target": np.array(["NON-TARGETING", "KLF1", "KLF1"]),
            "nt": np.array([True, False, False]),
            "n_cells": np.array([100., 40., 60.]), "ad": np.array([0, 5, 8])}
    lin = np.append(base, 0.0)
    ctrl = np.log1p(lin * s.TARGET_SUM / lin.sum())[None]
    return genes, bulk, ctrl, base, pert


def test_observed_delta_alignment_and_value():
    genes, bulk, ctrl, base, pert = toy()
    obs = s.observed_deltas(bulk, genes, ctrl)
    assert obs["keep"].size == G - 1
    assert obs["control_library_fraction"] == pytest.approx(1)
    want = np.log1p(pert * s.TARGET_SUM / pert.sum()) - ctrl[0, :-1]
    assert np.allclose(obs["deltas"]["KLF1"], want)
    assert obs["meta"]["KLF1"] == {"n_cells": 100.0, "n_rows": 2, "anderson_darling_degs": 8}


def test_end_to_end_perfect_residual_scores_one(tmp_path):
    genes, bulk, ctrl, _, _ = toy()
    obs = s.observed_deltas(bulk, genes, ctrl)
    md = RNG.normal(size=G) * .01
    truth = np.zeros(G)
    truth[obs["keep"]] = obs["deltas"]["KLF1"]
    r = ctrl[0] + truth - np.maximum(0, ctrl[0] + md)
    r[-1] = 0
    perm = RNG.permutation(G)
    path = tmp_path / "r.npz"
    np.savez(path, genes=np.array(genes)[perm], perturbations=np.array(["klf1"]),
             residuals=r[None][:, perm], cell_idx=np.array([0]))
    out = s.evaluate(obs, ctrl, md, s.load_residuals(str(path), genes))
    row = out["per_perturbation"]["KLF1"]
    assert row["model"]["all"] == pytest.approx(1)
    assert row["model"]["top20"] == pytest.approx(1)
    assert row["mean_shift"]["all"] < .9


def test_absent_perturbation_is_reported():
    genes, bulk, ctrl, _, _ = toy()
    obs = s.observed_deltas(bulk, genes, ctrl)
    out = s.evaluate(obs, ctrl, np.zeros(G), perturbations=["TAL1", "KLF1"])
    assert out["absent_from_screen"] == ["TAL1"] and out["n_scored"] == 1


def test_filtered_and_missing_residual_are_reported_not_called_absent():
    genes, bulk, ctrl, _, _ = toy()
    obs = s.observed_deltas(bulk, genes, ctrl)
    res = {"KLF1": [(0, np.zeros(G))]}
    out = s.evaluate(obs, ctrl, np.zeros(G) + .01, res, ["KLF1", "TAL1"])
    assert out["requested_without_residual"] == ["TAL1"]
    obs["filtered_out"], obs["deltas"] = ["KLF1"], {}
    out = s.evaluate(obs, ctrl, np.zeros(G), perturbations=["KLF1"])
    assert out["filtered_out_by_min_cells_or_degs"] == ["KLF1"]
    assert out["absent_from_screen"] == [] and out["n_scored"] == 0


@pytest.mark.parametrize("bad", [-1, 1])
def test_cell_idx_out_of_range_is_an_error(bad):
    genes, bulk, ctrl, _, _ = toy()
    obs = s.observed_deltas(bulk, genes, ctrl)
    with pytest.raises(ValueError, match="cell_idx"):
        s.evaluate(obs, ctrl, np.zeros(G), {"KLF1": [(bad, np.zeros(G))]})
