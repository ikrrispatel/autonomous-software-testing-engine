import ast
import itertools
import operator
import time

from .model import Model

OPS = {
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def solve(
    m: Model, predicate: str, want=True, limit=4096, deadline=None
) -> tuple[str, list]:
    """Complete only if the finite product was exhausted."""
    n = ast.parse(predicate, mode="eval").body
    if (
        not isinstance(n, ast.Compare)
        or len(n.ops) != 1
        or type(n.ops[0]) not in OPS
        or set(m.kinds) != {"int"}
    ):
        return "unknown", []

    def term(v):
        if isinstance(v, ast.Name) and v.id in m.names:
            return lambda a: a[m.names.index(v.id)]
        c = ast.literal_eval(v)
        if type(c) is not int:
            raise ValueError
        return lambda a: c

    try:
        left, right = term(n.left), term(n.comparators[0])
    except (ValueError, TypeError):
        return "unknown", []
    cmp = OPS[type(n.ops[0])]
    grid = sorted(range(-128, 128), key=abs)
    for i, a in enumerate(itertools.product(grid, repeat=len(m.names))):
        if i >= limit:
            return "limit", []
        if deadline is not None and time.monotonic() >= deadline:
            return "timeout", []
        if cmp(left(a), right(a)) == want:
            return "sat", list(a)
    return "unsat", []
