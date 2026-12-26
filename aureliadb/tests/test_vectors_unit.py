"""Checks of tokenize and rrf_fuse in aureliadb/vectors.py on values written in the tests (no database)."""
from aureliadb.vectors import rrf_fuse, tokenize

VECTOR = [("a", 0.9), ("b", 0.8), ("c", 0.7)]
FTS = [("b", 12.0), ("d", 3.0)]


def test_tokenize_lower_cases_and_keeps_identifiers_whole():
    assert tokenize("TP53 in LL-39 and hcc_clca_2024") == ["tp53", "in", "ll-39", "hcc_clca_2024"]


def test_tokenize_drops_stop_words_and_single_letters():
    assert tokenize("The model and a b of KRAS results") == ["of", "kras"]


def test_tokenize_of_nothing_is_empty():
    assert tokenize(None) == [] and tokenize("") == []


def test_a_document_in_both_lists_comes_first():
    fused = rrf_fuse(VECTOR, FTS)
    assert [row["id"] for row in fused] == ["b", "a", "d", "c"]


def test_ranks_start_at_one_and_the_score_adds_the_two_lists():
    first = rrf_fuse(VECTOR, FTS)[0]
    assert (first["vector_rank"], first["fts_rank"]) == (2, 1)
    assert first["rrf_score"] == round(1 / (40.0 + 2) + 1 / (40.0 + 1), 6)
    assert rrf_fuse(VECTOR, FTS, k_rrf=10.0)[0]["rrf_score"] == round(1 / 12 + 1 / 11, 6)


def test_a_document_in_one_list_only_has_no_rank_in_the_other():
    by_id = {row["id"]: row for row in rrf_fuse(VECTOR, FTS)}
    assert by_id["a"]["fts_rank"] is None and by_id["a"]["bm25_score"] is None
    assert by_id["d"]["vector_rank"] is None and by_id["d"]["vector_cosine"] is None
    assert by_id["b"]["vector_cosine"] == 0.8 and by_id["b"]["bm25_score"] == 12.0


def test_top_k_limits_the_number_of_results():
    assert [row["id"] for row in rrf_fuse(VECTOR, FTS, top_k=2)] == ["b", "a"]
    assert len(rrf_fuse(VECTOR, FTS)) == 4


def test_two_empty_lists_give_nothing():
    assert rrf_fuse([], []) == []
