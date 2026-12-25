from branchloom.search import MODES, search
from branchloom.trace import Probe


def test_search():
    p = Probe("def f(x:int):\n if x==59: return 1\n return 0")
    for mode in MODES:
        rows = search(p, mode, 3, 64)
        assert len(rows) == len({str(a) for a, _, _ in rows}) == 64
        assert [a for a, _, _ in rows] == [a for a, _, _ in search(p, mode, 3, 64)]
        if mode in ("combined", "constraint", "boundary"):
            assert [59] in [a for a, _, _ in rows]
    assert not search(p, "random", 1, 10, 0)


def test_novelty():
    from branchloom.search import Archive

    a = Archive()
    a.add([1], {"L2"})
    a.add([2], {"L2"})
    a.add([3], {"B1"})
    assert [a.pick(), a.pick()] == [[1], [3]]


def test_exhaustion():
    p = Probe("def f(x:int): return x")
    assert len({repr(a) for a, _, _ in search(p, "random", 0, 256)}) == 256
