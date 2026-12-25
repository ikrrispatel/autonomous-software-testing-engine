"""Freeze a suite using control-only evidence, then measure revision behavior."""

import hashlib
import random
import resource
import sys
import time

from .cases import CASES
from .contract import check
from .inputs import valid
from .order import prioritize, reduce_suite
from .search import search
from .shrink import shrink
from .trace import Probe

clock = time.perf_counter


def trial(name, mode, seed, timed, external=None):
    case = CASES[name]
    p = Probe(case.source)
    cpu = time.process_time()
    start = clock()
    if external is None:
        rows = search(p, mode, seed, 8192 if timed else 64, 0.01 if timed else None)
    else:
        rows = [(a, p(a)[1], 0.0) for a in external]
    elapsed = clock() - start
    cpu = time.process_time() - cpu
    suite = [x for x, _, _ in rows]
    invalid = sum(not valid(p.model, x) for x in suite)
    if invalid:
        raise ValueError("invalid suite")
    features = [hits for _, hits, _ in rows]
    union: set[str] = set().union(*features)
    alerts = sum(check(name, p, x) is not None for x in suite)
    revision = Probe(case.changed)

    def fault(a):
        return check(name, revision, a)

    start = clock()
    keys = []
    first = None
    for a in suite:
        keys.append(fault(a))
        if keys[-1] and first is None:
            first = clock() - start
    scoring = clock() - start
    index = next((i for i, k in enumerate(keys) if k), None)
    replay = False
    reduced = None
    if index is not None:
        reduced = shrink(suite[index], fault)
        fresh = Probe(case.changed)
        replay = all(
            check(name, fresh, x) == keys[index]
            for x in (suite[index], reduced["minimal"])
        )
    if index is not None and not replay:
        raise AssertionError("unreproducible failure")
    orders = {}
    if not timed:
        ordinary = list(range(len(rows)))
        shuffled = ordinary.copy()
        random.Random(seed).shuffle(shuffled)
        for label, order in [
            ("ordinary", ordinary),
            ("shuffle", shuffled),
            ("priority", prioritize(features)),
            ("reduced", reduce_suite(features)),
        ]:
            t = clock()
            position = None
            for j, i in enumerate(order):
                if fault(suite[i]):
                    position = j + 1
                    break
            orders[label] = [len(order), position, clock() - t]
    usage = resource.getrusage(resource.RUSAGE_SELF)
    return {
        "target": name,
        "seed": seed,
        "mode": mode,
        "timed": timed,
        "tests": len(rows),
        "invalid": invalid,
        "alerts": alerts,
        "distinct": len(set(map(repr, suite))),
        "digest": hashlib.sha256(repr(suite).encode()).hexdigest(),
        "lines": sum(k.startswith("L") for k in union) / len(p.model.lines),
        "branches": sum(k.startswith("B") for k in union)
        / (2 * len(p.model.conditions))
        if p.model.conditions
        else None,
        "hit": index is not None,
        "replay": replay,
        "shrink": reduced,
        "orders": orders,
        "seconds": elapsed,
        "cpu": cpu,
        "scoring": scoring,
        "first": first,
        "rss_mib": usage.ru_maxrss / (2**20 if sys.platform == "darwin" else 1024),
    }
