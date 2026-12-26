"""Checks of read_manifest in repro/fetch.py on small manifests written for the test (no network)."""
import pytest

import fetch

HEADER = "path|bytes|sha256|url|source|used_by|redistribution"
SHA = "0123456789abcdef" * 4


def row(path="geo/a.txt", size="12", sha=SHA):
    return "|".join([path, size, sha, "origin not recorded", "geo", "sim/x.py", "not established"])


def write(tmp_path, *lines):
    manifest = tmp_path / "manifest.psv"
    manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return manifest


def test_a_valid_manifest_gives_one_dict_per_row(tmp_path):
    rows = fetch.read_manifest(write(tmp_path, "# a comment", "", HEADER, row(), row("geo/sub/b.bin", "0")))
    assert [r["path"] for r in rows] == ["geo/a.txt", "geo/sub/b.bin"]
    assert [r["bytes"] for r in rows] == [12, 0]
    assert rows[0]["sha256"] == SHA and set(rows[0]) == set(HEADER.split("|"))


@pytest.mark.parametrize("lines", [
    ["path|bytes|sha256|url|source|used_by", row()],          # wrong header
    [HEADER, row().rsplit("|", 1)[0]],                        # a field is missing
    [HEADER, row(path="/data/x.bin")],                        # absolute path
    [HEADER, row(path="../outside.txt")],                     # leaves the data root
    [HEADER, row(path="geo/../../outside.txt")],
    [HEADER, row(path="")],                                   # empty path
    [HEADER, row(sha=SHA[:40])],                              # sha256 too short
    [HEADER, row(size="12 bytes")],                           # size is not a number
    ["# only a comment", ""],                                 # no header line
])
def test_a_bad_manifest_is_refused(tmp_path, lines):
    with pytest.raises(SystemExit):
        fetch.read_manifest(write(tmp_path, *lines))


def test_the_message_names_the_file_and_the_line(tmp_path):
    manifest = write(tmp_path, HEADER, row(), row(sha="xyz"))
    with pytest.raises(SystemExit) as refused:
        fetch.read_manifest(manifest)
    assert str(refused.value).startswith(f"{manifest}:3:")
