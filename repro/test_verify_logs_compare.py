"""Checks of strip and compare in repro/verify_logs.py on short logs written in the tests."""
import verify_logs

LOG = "K1 ok\nvalue 0.937\nCPU time of this run: 113 s\n"


def test_strip_leaves_out_the_lines_that_report_a_duration():
    assert verify_logs.strip(LOG) == ["K1 ok", "value 0.937"]
    assert verify_logs.strip("real 0m1.2s\nfitted in 12.5 min\nn = 40\n") == ["n = 40"]


def test_two_logs_that_differ_by_a_duration_agree():
    assert verify_logs.compare(LOG, LOG.replace("113 s", "250 s")) == []


def test_strip_removes_trailing_white_space():
    assert verify_logs.strip("K1 ok   \nvalue 0.937\t\n") == ["K1 ok", "value 0.937"]


def test_identical_logs_agree():
    assert verify_logs.compare(LOG, LOG) == []


def test_two_logs_that_differ_by_trailing_white_space_agree():
    assert verify_logs.compare(LOG, LOG.replace("K1 ok", "K1 ok  ")) == []


def test_a_changed_number_is_reported_once_with_minus_and_once_with_plus():
    assert verify_logs.compare(LOG, LOG.replace("0.937", "0.938")) == ["-value 0.937", "+value 0.938"]


def test_a_missing_line_is_reported_with_minus():
    assert verify_logs.compare(LOG, "K1 ok\n") == ["-value 0.937"]


def test_an_added_line_is_reported_with_plus():
    assert verify_logs.compare("K1 ok\n", "K1 ok\nK2 ok\n") == ["+K2 ok"]
