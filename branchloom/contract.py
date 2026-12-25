from .cases import CASES


def relations(name, probe, args, v):
    """Only registered specifications. No automatic promotion of conjectures."""
    x = args[0]
    if name == "unique":
        yield "permutation", probe([x[::-1]])[0] == v
        yield "ordered-set", v == sorted(set(v)) and set(v) == set(x)
        yield "idempotent", probe([v])[0] == v
    if name == "field":
        yield "idempotent", probe([v])[0] == v
    if name == "compare":
        yield "antisymmetric", probe(args[::-1])[0] == -v
    if name == "wallet":
        yield "nonnegative", v >= 0
    if name == "ceil" and x < 127:
        other = probe([x + 1])[0]
        yield "monotone", type(other) is int and other >= v


def check(name, probe, args):
    v = probe(args)[0]
    expected = CASES[name].oracle(*args)
    if isinstance(v, dict):
        return f"{name}:raised:{v['exception']}"
    if type(v) != type(expected) or v != expected:
        return name + ":spec"
    for relation, ok in relations(name, probe, args, v):
        if not ok:
            return name + ":" + relation
    return None
