"""Checks of sha256_file and state_of in repro/fetch.py on small files written for the test (no network)."""
import hashlib

import fetch

DATA = b"alpha\n" * 100


def registered(data):
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def written(tmp_path, data, name="a.bin"):
    path = tmp_path / name
    path.write_bytes(data)
    return path


def test_sha256_file_agrees_with_hashlib(tmp_path):
    assert fetch.sha256_file(written(tmp_path, DATA)) == hashlib.sha256(DATA).hexdigest()
    assert fetch.sha256_file(written(tmp_path, b"", "empty.bin")) == hashlib.sha256(b"").hexdigest()


def test_sha256_file_reads_a_file_larger_than_one_chunk(tmp_path):
    big = bytes(range(256)) * (fetch.CHUNK // 256 + 7)
    assert len(big) > fetch.CHUNK
    assert fetch.sha256_file(written(tmp_path, big)) == hashlib.sha256(big).hexdigest()


def test_a_missing_file_is_absent(tmp_path):
    assert fetch.state_of(tmp_path / "nothing.bin", registered(DATA)) == "absent"
    assert fetch.state_of(tmp_path, registered(DATA)) == "absent"          # a folder is not a file


def test_a_file_with_the_registered_size_and_hash_is_ok(tmp_path):
    assert fetch.state_of(written(tmp_path, DATA), registered(DATA)) == "ok"


def test_another_size_is_reported_as_a_size_mismatch(tmp_path):
    state = fetch.state_of(written(tmp_path, DATA + b"x"), registered(DATA))
    assert state.startswith("size") and str(len(DATA)) in state


def test_the_same_size_with_another_content_is_a_hash_mismatch(tmp_path):
    other = b"omega\n" * 100
    assert len(other) == len(DATA)
    state = fetch.state_of(written(tmp_path, other), registered(DATA))
    assert state != "ok" and state.startswith("sha256")
