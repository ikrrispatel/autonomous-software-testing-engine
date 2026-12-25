import time
from collections import Counter

from .cases import CASES
from .contract import check
from .inputs import valid
from .mutants import mutants
from .trace import Probe


def classify(name, variant, suite, budget=0.25):
    end = time.monotonic() + budget
    try:
        p = Probe(variant)
    except (SyntaxError, ValueError, NameError, TypeError):
        return "invalid"

    def outcome(rows):
        for args in rows:
            if time.monotonic() >= end:
                return "timeout"
            fault = check(name, p, args)
            if time.monotonic() >= end:
                return "timeout"
            if fault:
                return "killed"
        return "survived"

    status = outcome(suite)
    if status == "survived" and p.model.kinds == ["int"]:
        extra = outcome([[x] for x in range(-128, 128)])
        if extra == "survived":
            return "suspected"
        if extra == "timeout":
            return extra
    return status


def score(statuses):
    c = Counter(statuses)
    n = c["killed"] + c["survived"]
    return c["killed"] / n if n else None


def evaluate(name, suite):
    suite = list(suite)
    p = Probe(CASES[name].source)
    if not suite or any(not valid(p.model, x) or check(name, p, x) for x in suite):
        raise ValueError("baseline failed")
    results = {key: classify(name, v, suite) for key, v in mutants(CASES[name].source)}
    return {
        "results": results,
        "counts": dict(Counter(results.values())),
        "score": score(results.values()),
    }
