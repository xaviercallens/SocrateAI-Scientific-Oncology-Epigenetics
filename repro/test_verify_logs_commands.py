"""Checks of commands in repro/verify_logs.py on small command tables written in the tests."""
import pytest

import verify_logs

GOOD = "E28|1|python3 -P sim/clone_competition.py|results/clone_competition_log.txt"


@pytest.mark.parametrize("bad", ["E1|5|python3 x.py", "E2|7|python3 y.py|results/y_log.txt|extra", "no separator"])
def test_a_malformed_line_is_named_in_the_error(bad):
    with pytest.raises(ValueError) as refused:
        verify_logs.commands(GOOD + "\n" + bad + "\n")
    assert bad in str(refused.value) and "4" in str(refused.value)


def test_a_well_formed_table_is_read_as_before():
    table = verify_logs.commands("# test|minutes|command|log\n\n" + GOOD + "\n")
    assert table == {"E28": ("1", "python3 -P sim/clone_competition.py", "results/clone_competition_log.txt")}
    assert verify_logs.commands("") == {}
