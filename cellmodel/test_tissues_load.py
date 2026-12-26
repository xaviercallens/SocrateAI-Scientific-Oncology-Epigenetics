"""Checks of tissues.load on small files written for the test. Run from this folder: python3 -m pytest -q"""
import json

import pytest

import tissues

NEW = {"label": "Invented set for the tests", "evidence": "assumed", "source": "written by test_tissues_load.py",
       "r": 0.1, "g": 0.05, "rho": 1e-6}


@pytest.fixture
def registry(monkeypatch):
    """The tests work on a copy of the registry; pytest puts the real one back afterwards."""
    monkeypatch.setattr(tissues, "_REGISTRY", dict(tissues._REGISTRY))


def _write(tmp_path, data):
    path = tmp_path / "sets.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_load_registers_the_sets_of_a_file_and_skips_comment_keys(tmp_path, registry):
    before = tissues.names()
    returned = tissues.load(_write(tmp_path, {"_about": "a comment, not a parameter set", "invented_tissue": NEW}))
    assert returned == sorted(before + ["invented_tissue"]) == tissues.names()
    assert "_about" not in tissues.names()
    loaded = tissues.get("invented_tissue")
    assert (loaded.label, loaded.evidence, loaded.source) == (NEW["label"], "assumed", NEW["source"])
    assert loaded.parameters() == (0.1, 0.05, 1e-6)


def test_load_replaces_an_existing_set_by_default(tmp_path, registry):
    name = tissues.names()[0]
    tissues.load(_write(tmp_path, {name: NEW}))
    assert tissues.get(name).label == NEW["label"]


def test_load_refuses_to_replace_when_asked_not_to(tmp_path, registry):
    name = tissues.names()[0]
    kept = tissues.get(name)
    with pytest.raises(ValueError):
        tissues.load(_write(tmp_path, {name: NEW}), replace=False)
    assert tissues.get(name) == kept


def test_a_set_without_a_source_is_refused(tmp_path, registry):
    with pytest.raises(ValueError):
        tissues.load(_write(tmp_path, {"no_source": dict(NEW, source=" ")}))
    assert "no_source" not in tissues.names()
