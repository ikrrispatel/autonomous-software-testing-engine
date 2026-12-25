from branchloom.cases import CASES
from branchloom.contract import check, relations
from branchloom.trace import Probe


def test_metamorphic():
    for name, args in [
        ("unique", [[1, 1, 2]]),
        ("field", ["a:b"]),
        ("compare", [1, 2]),
        ("wallet", [[1, -2]]),
        ("ceil", [-3]),
    ]:
        p = Probe(CASES[name].source)
        assert check(name, p, args) is None
        assert list(relations(name, p, args, p(args)[0]))
    assert check("gate", Probe(CASES["gate"].changed), [42]) == "gate:spec"


def test_bad_assumption():
    p = Probe(CASES["wallet"].source)
    assert p([[2, -3]]) != p([[-3, 2]])
