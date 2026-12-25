from branchloom.cases import CASES
from branchloom.score import classify, score


def test_score():
    s = CASES["gate"].source
    assert classify("gate", s, [[1]]) == "suspected"
    assert classify("gate", "wrong", [[1]]) == "invalid"
    assert classify("gate", s, [[1]], 0) == "timeout"
    assert classify("gate", CASES["gate"].changed, [[42]]) == "killed"
    assert classify("gate", CASES["gate"].changed, [[1]]) == "survived"
    assert score(["killed", "survived", "suspected", "invalid", "timeout"]) == 0.5
    assert score(["timeout"]) is None


def test_iterator():
    import pytest

    from branchloom.score import evaluate

    assert evaluate("gate", iter([[42]])) == evaluate("gate", [[42]])
    with pytest.raises(ValueError):
        evaluate("gate", [[True]])
