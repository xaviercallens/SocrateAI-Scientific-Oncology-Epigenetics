"""Checks of strings and table_rows in layers/core/extra_lint.py on values and files written for the test."""
from layers.core import extra_lint

TABLE = """# A card

| Item | Harm | Source |
|---|---|---|
| screening  |  overdiagnosis | [L] PMID 1 |
| aspirin | bleeding | [C] |
"""


def written(tmp_path, text):
    path = tmp_path / "card.md"
    path.write_text(text, encoding="utf-8")
    return path


def test_strings_walks_nested_dicts_and_lists():
    value = {"title": "a", "slots": [{"id": "b", "evidence": ["c", "d"]}, "e"], "n": 3}
    assert list(extra_lint.strings(value)) == ["a", "b", "c", "d", "e"]


def test_strings_yields_nothing_for_other_types_and_never_the_keys():
    assert list(extra_lint.strings({"key": 1, "other": None, "flag": True, "ratio": 0.5})) == []
    assert list(extra_lint.strings(7)) == [] and list(extra_lint.strings(None)) == []
    assert list(extra_lint.strings("plain")) == ["plain"]


def test_table_rows_yields_the_rows_with_line_numbers_header_and_stripped_cells(tmp_path):
    rows = list(extra_lint.table_rows(written(tmp_path, TABLE)))
    header = ["Item", "Harm", "Source"]
    assert rows == [(5, header, ["screening", "overdiagnosis", "[L] PMID 1"]), (6, header, ["aspirin", "bleeding", "[C]"])]


def test_table_rows_of_a_file_without_table_is_empty(tmp_path):
    assert list(extra_lint.table_rows(written(tmp_path, "# Title\n\nNo table here.\n"))) == []


def test_a_second_table_gets_its_own_header(tmp_path):
    text = TABLE + "\nSome text between the tables.\n\n| Marker | Value |\n|---|---|\n| CA-125 | 35 |\n"
    rows = list(extra_lint.table_rows(written(tmp_path, text)))
    assert len(rows) == 3
    assert rows[2] == (12, ["Marker", "Value"], ["CA-125", "35"])
