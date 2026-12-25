import numpy as np
import pytest
from v4_confidence_gated_pipeline import (
    multiclass_brier,
    per_patient_brier,
    soft_simplex_brier,
)


def test_multiclass_brier_perfect_prediction():
    """Test that perfect predictions yield a brier score of exactly 0."""
    n = 4
    k = 3
    y_true = np.array([0, 1, 2, 0], dtype=int)
    # Construct one-hot vectors for each true class
    probs = np.zeros((n, k), dtype=float)
    for i in range(n):
        probs[i, y_true[i]] = 1.0

    score = multiclass_brier(y_true, probs)
    assert score == pytest.approx(0.0)


def test_per_patient_brier_perfect_prediction():
    """Test that per_patient_brier returns zeros for perfect predictions."""
    n = 4
    k = 3
    y_true = np.array([0, 1, 2, 0], dtype=int)
    probs = np.zeros((n, k), dtype=float)
    for i in range(n):
        probs[i, y_true[i]] = 1.0

    scores = per_patient_brier(y_true, probs)
    assert len(scores) == n
    assert all(s == pytest.approx(0.0) for s in scores)


def test_multiclass_brier_uniform_distribution():
    """Test that uniform predictions over k classes yield (k - 1) / k."""
    k = 3
    y_true = np.array([0, 1, 2], dtype=int)
    probs = np.ones((len(y_true), k), dtype=float) / k

    score = multiclass_brier(y_true, probs)
    expected = (k - 1) / k
    assert score == pytest.approx(expected)


def test_consistency_multiclass_and_per_patient():
    """Test that mean of per_patient_brier equals multiclass_brier."""
    n = 4
    k = 3
    y_true = np.array([0, 2, 1, 0], dtype=int)
    probs = np.array([
        [1.0, 0.0, 0.0],  # class 0 perfect
        [0.0, 0.5, 0.5],  # uniform between 1 and 2
        [0.0, 1.0, 0.0],  # class 1 perfect
        [0.8, 0.1, 0.1],  # closer to class 0
    ])

    multiclass_score = multiclass_brier(y_true, probs)
    per_patient_scores = per_patient_brier(y_true, probs)

    assert len(per_patient_scores) == n
    assert multiclass_score == pytest.approx(np.mean(per_patient_scores))


def test_soft_simplex_brier_equivalence_with_onehot():
    """Test that soft_simplex_brier with one-hot truth equals multiclass_brier."""
    n = 3
    k = 3
    y_true_indices = np.array([0, 1, 2], dtype=int)
    probs = np.array([
        [0.9, 0.05, 0.05],
        [0.1, 0.8, 0.1],
        [0.05, 0.05, 0.9],
    ])

    # Construct one-hot truth for soft_simplex_brier
    Y_true = np.zeros((n, k), dtype=float)
    Y_true[np.arange(n), y_true_indices] = 1.0

    score_multiclass = multiclass_brier(y_true_indices, probs)
    score_soft_simplex = soft_simplex_brier(Y_true, probs)

    assert score_multiclass == pytest.approx(score_soft_simplex)
