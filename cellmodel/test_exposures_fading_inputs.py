"""Checks of the input tests of exposures.fading. Run from this folder: python3 -m pytest -q"""
import numpy as np
import pytest

import exposures


@pytest.mark.parametrize("half_life", [0, 0.0, -1.0, np.array([5.0, 0.0])])
def test_a_half_life_that_is_not_positive_is_refused(half_life):
    with pytest.raises(ValueError):
        exposures.fading(18, 40, "g", 0.3, half_life=half_life)


@pytest.mark.parametrize("pieces", [0, -1])
def test_a_number_of_pieces_below_one_is_refused(pieces):
    with pytest.raises(ValueError):
        exposures.fading(18, 40, "g", 0.3, half_life=5.0, pieces=pieces)


def test_a_valid_call_still_gives_one_period_plus_the_pieces():
    assert len(exposures.fading(18, 40, "g", 0.3, half_life=5.0)) == 7
    assert len(exposures.fading(18, 40, "g", 0.3, half_life=np.array([5.0, 2.0]), pieces=1)) == 2
