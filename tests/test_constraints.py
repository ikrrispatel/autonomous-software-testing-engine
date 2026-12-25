from branchloom.constraints import solve
from branchloom.model import analyze


def test_solve():
    m = analyze("def f(x:int): return x")
    assert solve(m, "x == -7")[1] == [-7]
    assert solve(m, "x > 127")[0] == "unsat"
    assert solve(m, "x != x")[0] == "unsat"
    assert solve(m, "abs(x) > 2")[0] == "unknown"
    assert solve(m, "x == 3", limit=1)[0] == "limit"
    assert solve(m, "x == 2", deadline=0)[0] == "timeout"
