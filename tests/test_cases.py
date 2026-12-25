from random import Random

from branchloom.cases import CASES
from branchloom.inputs import draw
from branchloom.trace import Probe


def test_cases():
    r = Random(48)
    witnesses = [
        [42],
        [3, 3],
        [[1, -1, 1]],
        ["01"],
        [0, 0],
        [[3, 1, 3]],
        [-1],
        ["a:b"],
        [[1, 2, -4]],
        [-5, 3],
    ]
    assert len(witnesses) == len(CASES)
    for c, a in zip(CASES.values(), witnesses):
        p = Probe(c.source)
        assert p(a)[0] == c.oracle(*a)
        assert Probe(c.changed)(a)[0] != c.oracle(*a)
        for _ in range(500):
            x = draw(p.model, r)
            assert p(x)[0] == c.oracle(*x)
