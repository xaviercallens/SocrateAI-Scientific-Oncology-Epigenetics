"""lia - Level In-the-large Adjustment: self-adjustment of the level, shrunk towards "leave the model alone".

factor = (O / E) ** (O / (O + strength)). Few events: almost no correction. Many: almost the full ratio.
Properties proved in lean/DualModel.lean (the correction goes the right way and never overshoots).
"""
import numpy as np
import dual as _dual

__all__ = ["factor", "weight", "observed_expected", "follow"]


def weight(observed, strength=50.0):
    """Trust given to the observation, between 0 and 1."""
    return float(observed / (observed + strength)) if observed > 0 else 0.0


def factor(observed, expected, strength=50.0):
    """The multiplier to apply to the model's level."""
    return _dual.shrunk_factor(observed, expected, strength)


def observed_expected(observed, expected):
    """O/E with a Poisson interval on O -> (ratio, low, high)."""
    return _dual.observed_expected(observed, expected)


def follow(observed_by_wave, expected_by_wave, strength=50.0):
    """Wave after wave: the level learnt from the waves already seen is applied to the next one.
    -> (O/E without adjustment, O/E with adjustment, level in force at each wave)."""
    if len(observed_by_wave) != len(expected_by_wave):
        raise ValueError(f"Series lengths differ: {len(observed_by_wave)} vs {len(expected_by_wave)}.")
    for i, e in enumerate(expected_by_wave):
        if e <= 0.0:
            raise ValueError(f"Expected count at wave {i} is not positive ({e}).")
    level, without, with_, levels = 1.0, [], [], []
    for o, e in zip(observed_by_wave, expected_by_wave):
        levels.append(level)
        without.append(o / e)
        with_.append(o / (e * level))
        level *= factor(o, e * level, strength)
    return np.array(without), np.array(with_), np.array(levels)
