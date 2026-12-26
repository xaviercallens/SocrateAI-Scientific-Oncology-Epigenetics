"""Checks of scrub in aureliadb/ingest_results.py (no database).

The sample paths are put together from pieces: the complete path of a machine never stands in this file.
"""
from aureliadb.ingest_results import scrub

HOME = "/" + "home"     # root of the home directories
MOUNT = "/" + "mnt"     # root of the mounted disks


def test_a_home_directory_loses_the_account_name():
    assert scrub(f"log in {HOME}/alice/project/run.log, read it") == "log in ~/project/run.log, read it"
    assert scrub(f"{HOME}/alice/a.txt and {HOME}/bob/b.txt") == "~/a.txt and ~/b.txt"


def test_a_text_without_path_is_unchanged():
    text = "AUROC 0.71 on the held-out half (n = 240); see results/x_facts.md"
    assert scrub(text) == text


def test_a_mounted_path_becomes_a_placeholder_and_the_rest_is_kept():
    assert scrub(f"cache at {MOUNT}/disks/d1/geo/file.h5 was used") == "cache at <path> was used"


def test_the_placeholder_stops_at_a_parenthesis_or_a_backtick():
    assert scrub(f"(copied from {MOUNT}/disks/d1/x) then") == "(copied from <path>) then"
    assert scrub(f"run `{MOUNT}/disks/d1/run.sh` twice") == "run `<path>` twice"


def test_scrubbing_twice_changes_nothing_more():
    once = scrub(f"{HOME}/alice/out and {MOUNT}/disks/d1/in")
    assert once == "~/out and <path>"
    assert scrub(once) == once
