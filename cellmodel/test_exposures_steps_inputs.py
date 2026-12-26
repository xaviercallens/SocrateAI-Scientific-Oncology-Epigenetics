"""Checks of the order test on the ages of exposures.steps. Run from this folder: python3 -m pytest -q"""
import numpy as np
import pytest

import exposures


def test_ages_that_go_backwards_are_refused():
    with pytest.raises(ValueError):
        exposures.steps([30, 20], [1.0, 2.0], "g", 0.1)


def test_one_person_going_backwards_is_enough():
    with pytest.raises(ValueError):
        exposures.steps([18, np.array([30.0, 17.0])], [1.0, 0.0], "g", 0.1)


def test_a_valid_history_is_still_accepted():
    built = exposures.steps([18, 30, 30], [1.0, 2.0, 0.0], "g", 0.1)
    assert [(p.start, p.stop) for p in built] == [(18, 30), (30, 30), (30, np.inf)]
