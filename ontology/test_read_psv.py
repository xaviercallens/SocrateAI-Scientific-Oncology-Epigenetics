"""Checks of read_psv in ontology/oncograph.py on small tables written for the test."""
import oncograph

ROWS = [{"id": "c1", "population": "P1", "n": "120"}, {"id": "c2", "population": "P2", "n": "80"}]


def written(tmp_path, text):
    path = tmp_path / "table.psv"
    path.write_text(text, encoding="utf-8")
    return path


def test_a_missing_file_gives_an_empty_list(tmp_path):
    assert oncograph.read_psv(tmp_path / "nothing.psv") == []


def test_a_header_alone_gives_no_row(tmp_path):
    assert oncograph.read_psv(written(tmp_path, "id|population|n\n")) == []


def test_each_data_line_becomes_a_dict_keyed_by_the_header(tmp_path):
    rows = oncograph.read_psv(written(tmp_path, "id|population|n\nc1|P1|120\nc2|P2|80\n"))
    assert rows == ROWS
    assert list(rows[0]) == ["id", "population", "n"]


def test_a_blank_line_at_the_end_adds_no_row(tmp_path):
    assert oncograph.read_psv(written(tmp_path, "id|population|n\nc1|P1|120\nc2|P2|80\n\n")) == ROWS


def test_comment_lines_are_skipped_before_the_header_and_between_rows(tmp_path):
    text = "# cohorts of the test\nid|population|n\nc1|P1|120\n# a note between two rows\nc2|P2|80\n"
    assert oncograph.read_psv(written(tmp_path, text)) == ROWS
