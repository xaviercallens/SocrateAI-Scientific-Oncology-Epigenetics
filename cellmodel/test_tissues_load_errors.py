"""Checks of the errors of tissues.load on small files written for the test. Run from this folder: python3 -m pytest -q"""
import json

import pytest

import tissues

GOOD = {"label": "Invented set for the tests", "evidence": "assumed", "source": "written by the test"}


@pytest.fixture(autouse=True)
def registry(monkeypatch):
    """The tests work on a copy of the registry; pytest puts the real one back afterwards."""
    monkeypatch.setattr(tissues, "_REGISTRY", dict(tissues._REGISTRY))


def _write(tmp_path, data):
    path = tmp_path / "sets.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


@pytest.mark.parametrize("wrong", [
    {"label": "x", "evidence": "assumed", "sorce": "somewhere"},      # misspelt field
    {"evidence": "assumed", "source": "somewhere"},                   # no label
    "a sentence, not a parameter set",
    dict(GOOD, evidence="hoped"),
])
def test_the_set_that_cannot_be_built_is_named(tmp_path, wrong):
    with pytest.raises(ValueError, match="invented_wrong_set"):
        tissues.load(_write(tmp_path, {"invented_good_set": GOOD, "invented_wrong_set": wrong}))


def test_a_valid_file_is_loaded_as_before(tmp_path):
    names = tissues.load(_write(tmp_path, {"_about": "a comment", "invented_good_set": GOOD}))
    assert "invented_good_set" in names and "_about" not in names
    assert tissues.get("invented_good_set").source == GOOD["source"]
