import pytest

from branchloom.model import analyze


def test_model():
    m = analyze(
        "def f(x:int):\n while x > -5:\n  if x==2: raise ValueError()\n  return f(x-1)"
    )
    assert m.names == ["x"] and -5 in m.constants and m.conditions[1]["parents"] == [2]
    assert "f" in m.calls and m.raises == [3]


@pytest.mark.parametrize(
    "src",
    [
        "async def f(x:int): pass",
        "def f(x): pass",
        "def f(x:float): pass",
        "def f(x:int=1): pass",
        "import os",
        "def f(*x): pass",
        "def f(x:int): yield x",
    ],
)
def test_unsupported(src):
    with pytest.raises(ValueError):
        analyze(src)
