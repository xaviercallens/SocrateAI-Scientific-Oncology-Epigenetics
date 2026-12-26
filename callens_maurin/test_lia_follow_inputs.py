"""Tests for input validation in `lia.follow`."""
import pytest

from callens_maurin import lia


def test_follow_different_lengths():
    """Test that different lengths raise ValueError."""
    with pytest.raises(ValueError, match="Series lengths differ"):
        lia.follow([3, 4, 5], [2.0, 2.0])


def test_follow_negative_expected():
    """Test that negative expected count raises ValueError."""
    with pytest.raises(ValueError, match="Expected count at wave 0 is not positive"):
        lia.follow([3], [-1.0])


def test_follow_zero_expected():
    """Test that zero expected count raises ValueError."""
    with pytest.raises(ValueError, match="Expected count at wave 0 is not positive"):
        lia.follow([3], [0.0])


def test_follow_valid_input():
    """Test that valid input works as before."""
    without, with_, levels = lia.follow([440, 460, 480], [400, 400, 400])
    assert len(without) == 3
    assert len(with_) == 3
    assert len(levels) == 3
