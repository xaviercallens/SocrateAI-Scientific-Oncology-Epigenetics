"""Checks of the argument tests of rrf_fuse in aureliadb/vectors.py (no database)."""
import pytest

from aureliadb.vectors import rrf_fuse

VECTOR = [("a", 0.9), ("b", 0.8), ("c", 0.7)]
FTS = [("b", 12.0), ("d", 3.0)]


@pytest.mark.parametrize("k_rrf", [-1, -0.5, -40.0])
def test_a_negative_k_rrf_is_refused(k_rrf):
    with pytest.raises(ValueError, match="k_rrf"):
        rrf_fuse(VECTOR, FTS, k_rrf=k_rrf)


def test_a_negative_top_k_is_refused():
    with pytest.raises(ValueError, match="top_k"):
        rrf_fuse(VECTOR, FTS, top_k=-1)


def test_zero_stays_valid_for_both_arguments():
    assert rrf_fuse(VECTOR, FTS, top_k=0) == []
    assert rrf_fuse(VECTOR, FTS, k_rrf=0)[0]["rrf_score"] == 1.5


def test_the_default_call_is_unchanged():
    assert [row["id"] for row in rrf_fuse(VECTOR, FTS)] == ["b", "a", "d", "c"]
