from random import Random

from branchloom.inputs import boundaries, draw, valid
from branchloom.model import analyze


def test_inputs():
    m = analyze("def f(x:int,y:str,z:list[int]): return x==41")
    for small in [True, False]:
        r = Random(3)
        assert draw(m, r, small) == draw(m, Random(3), small)
        assert all(valid(m, draw(m, r, small)) for _ in range(100))
    b = boundaries(m)
    assert [41, "", []] in b and all(valid(m, x) for x in b)
    assert not valid(m, [True, "", []]) and not valid(m, [2, "", [300]])
    assert any(x[0] and x[1] for x in b)


def test_frame():
    m = analyze("def f(x:str): return x")
    for x in ("a", {"a": 1}, None):
        assert not valid(m, x)
