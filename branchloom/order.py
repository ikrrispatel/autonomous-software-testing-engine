from .cases import CASES
from .trace import Probe


def prioritize(features, history=None, changed=None, costs=None):
    """Use only evidence available before the revision under test."""
    remaining = set(range(len(features)))
    order = []
    seen: set = set()

    def value(i):
        delta = features[i] - seen
        benefit = (
            len(delta) + 2 * len(delta & (changed or set())) + (history or {}).get(i, 0)
        )
        return benefit / max(1, (costs or {}).get(i, 1)), -i

    while remaining:
        i = max(remaining, key=value)
        remaining.remove(i)
        order.append(i)
        seen.update(features[i])
    return order


def reduce_suite(features):
    kept = []
    seen: set = set()
    for i in prioritize(features):
        if features[i] - seen:
            seen.update(features[i])
            kept.append(i)
    return kept


def compare(name, suite, intended):
    left, right = Probe(CASES[name].source), Probe(CASES[name].changed)
    flags = []
    for i, a in enumerate(suite):
        x, y = left(a)[0], right(a)[0]
        flags.append(
            "same"
            if type(x) == type(y) and x == y
            else "intended"
            if i in intended
            else "suspected"
        )
    return flags
