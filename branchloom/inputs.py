import itertools
from random import Random

from .model import Model

ALPHABET = "0123456789+-: ab"


def valid(m: Model, args: list) -> bool:
    def ok(k, v):
        if k == "int":
            return type(v) is int and -128 <= v <= 127
        if k == "bool":
            return type(v) is bool
        if k == "str":
            return type(v) is str and len(v) <= 12 and all(c in ALPHABET for c in v)
        return (
            type(v) is list
            and len(v) <= 12
            and all(type(x) is int and -8 <= x <= 8 for x in v)
        )

    return (
        type(args) is list
        and len(args) == len(m.kinds)
        and all(ok(k, v) for k, v in zip(m.kinds, args))
    )


def draw(m: Model, r: Random, small=False) -> list:
    def one(k):
        if k == "int":
            return (
                r.randint(-5, 5) if small and r.random() < 0.8 else r.randint(-128, 127)
            )
        if k == "bool":
            return bool(r.randrange(2))
        n = r.randint(0, 4 if small else 12)
        if k == "str":
            return "".join(r.choices(ALPHABET, k=n))
        return [r.randint(-2, 2) if small else r.randint(-8, 8) for _ in range(n)]

    return [one(k) for k in m.kinds]


def boundaries(m: Model) -> list[list]:
    ints = [0, 1, -1, -128, 127] + [
        v + d
        for v in m.constants
        if type(v) is int
        for d in (0, -1, 1)
        if -128 <= v + d <= 127
    ]
    strings = ["", "0", "-1", "+", " ", "00", "a", "9" * 12] + [
        s
        for s in m.constants
        if type(s) is str and len(s) <= 12 and set(s) <= set(ALPHABET)
    ]
    pools: dict[str, list] = {
        "bool": [False, True],
        "int": list(dict.fromkeys(ints))[:32],
        "str": list(dict.fromkeys(strings))[:32],
        "list[int]": [
            [],
            [0],
            [1],
            [-1],
            [8],
            [-8],
            [0, 0],
            [1, -1],
            [-1, 1],
            [8] * 12,
            [-8] * 12,
        ],
    }
    axes = [pools[k] for k in m.kinds]
    result = []
    for i, axis in enumerate(axes):
        for v in axis:
            result.append([v if i == j else p[0] for j, p in enumerate(axes)])
    result.extend(map(list, itertools.islice(itertools.product(*axes), 192)))
    return result
