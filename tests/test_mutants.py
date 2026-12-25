from branchloom.mutants import mutants


def test_variants():
    source = "def f(x:int):\n if x>=1: return x+2\n return 0"
    variants = dict(mutants(source))
    assert {k.split("@")[0] for k in variants} == {
        "decision",
        "GtE",
        "constant",
        "return",
        "Add",
    }
    assert len(variants) == 8 and len(set(variants.values())) == 8
    assert "x >= 1" in next(v for k, v in variants.items() if k.startswith("Add"))
    assert dict(mutants(source)) == variants
