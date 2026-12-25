from branchloom.order import prioritize, reduce_suite, compare
from branchloom.cases import CASES


def test_order():
    sets = [{"a"}, {"b", "a"}, {"b"}, {"c"}]
    assert prioritize(sets) == [1, 3, 0, 2]
    assert reduce_suite(sets) == [1, 3]
    assert prioritize(sets, history={0: 4})[0] == 0
    assert prioritize(sets, changed={"c"})[0] == 3


def test_compare():
    assert compare("gate", [[1], [42]], set()) == ["same", "suspected"]
    assert compare("gate", [[42]], {0}) == ["intended"]
    assert CASES["gate"].oracle(42)
