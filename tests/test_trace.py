from branchloom.trace import Probe


def test_trace():
    p = Probe("def f(a:list[int]):\n for i in a:\n  if i: return i\n return 0")
    assert p([[]]) == (0, {"L2", "L4", "B0:0"})
    assert p([[0, 3]]) == (3, {"L2", "L3", "B0:1", "B1:1", "B1:0"})


def test_recursion():
    p = Probe("def f(x:int):\n if x>0: return f(x-1)\n return 0")
    assert p([2])[1] == {"L2", "L3", "B0:0", "B0:1"}


def test_exception():
    assert Probe("def f(x:int): return 1//x")([0])[0] == {
        "exception": "ZeroDivisionError"
    }
