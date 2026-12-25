from branchloom.experiment import trial


def test_fixed():
    a, b = [trial("gate", "combined", 2, False) for _ in range(2)]
    assert a["digest"] == b["digest"] and a["hit"] and a["replay"]
    assert a["tests"] == 64 and a["alerts"] == a["invalid"] == 0
    assert a["branches"] == a["lines"] == 1
