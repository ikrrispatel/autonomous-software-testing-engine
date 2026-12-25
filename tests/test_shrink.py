from branchloom.shrink import group, shrink


def test_shrink():
    for x, p, expected in [
        ("ab:c", lambda x: ":" in x, ":"),
        ([3, 5, -1], lambda x: any(y < 0 for y in x), [-1]),
        ([[2, 7], [4]], lambda x: any(7 in y for y in x), [[7]]),
        (12, lambda x: x >= 3, 3),
    ]:
        result = shrink([x], lambda a, p=p: "fault" if p(a[0]) else "different")
        assert result["minimal"] == [expected] and result["calls"] <= 128


def test_group():
    assert group([None, "a", "b", "a"]) == {"a": [1, 3], "b": [2]}


def test_budget():
    assert shrink([10], lambda a: "f", limit=1)["calls"] == 1
