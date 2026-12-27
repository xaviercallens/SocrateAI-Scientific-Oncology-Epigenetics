import pytest
import topological_organ_simulator


def test_compute_spectral_ipr_refuses_zero_iterations():
    """Test that n_iter=0 raises ValueError."""
    state = topological_organ_simulator.build_a2_organ_complex(3, 3, False, 1)
    with pytest.raises(ValueError, match="n_iter must be at least 1"):
        topological_organ_simulator.compute_spectral_ipr(state, n_iter=0)


def test_compute_spectral_ipr_refuses_negative_iterations():
    """Test that n_iter=-1 raises ValueError."""
    state = topological_organ_simulator.build_a2_organ_complex(3, 3, False, 1)
    with pytest.raises(ValueError, match="n_iter must be at least 1"):
        topological_organ_simulator.compute_spectral_ipr(state, n_iter=-1)


def test_compute_spectral_ipr_valid_call():
    """Test that a valid call returns the expected value for the patch."""
    state = topological_organ_simulator.build_a2_organ_complex(3, 3, False, 1)
    result = topological_organ_simulator.compute_spectral_ipr(state, n_iter=40)
    assert round(result, 4) == 0.2010
