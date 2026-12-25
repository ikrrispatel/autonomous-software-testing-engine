import pytest
from hypothesis import given
from hypothesis import strategies as st

from branchloom.cases import CASES
from branchloom.inputs import valid
from branchloom.jobs import dispatch
from branchloom.search import search
from branchloom.trace import Probe


@pytest.mark.parametrize("name", CASES)
def test_campaign(name):
    base = {"name": name, "mode": "combined", "seed": 0, "count": 64}

    def job(op, **kw):
        return dispatch({**base, "op": op, **kw})

    assert job("analyze")["name"] == name
    suite = job("generate")["inputs"]
    assert job("external", suite=suite)["hit"]
    assert job("matrix", tasks=[("combined", 0, False)])[0]["replay"]
    assert job("benchmark", timed=False)["hit"]
    assert job("mutate")["score"] > 0
    assert "suspected" in job("compare")["changes"]
    result = job("fuzz")["failures"][0]
    assert job("minimize", args=result["original"])["minimal"] == result["minimal"]
    assert job("replay", args=result["minimal"])["signature"] == result["signature"]


@given(st.integers(0, 1000), st.sampled_from(list(CASES)))
def test_domain(seed, name):
    p = Probe(CASES[name].source)
    rows = search(p, "feedback", seed, 32)
    assert all(
        valid(p.model, x) and p(x)[0] == CASES[name].oracle(*x) for x, _, _ in rows
    )
