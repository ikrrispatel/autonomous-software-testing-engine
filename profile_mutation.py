"""Run with the same interpreter on both revisions."""

import hashlib
import json
import statistics
import time

from branchloom.cases import CASES
from branchloom.mutants import mutants


def batch():
    return [list(mutants(c.source)) for c in list(CASES.values())[:2]]


def measure():
    expected = batch()
    times = []
    for _ in range(30):
        start = time.perf_counter()
        for i in range(10):
            assert batch() == expected
        times.append((time.perf_counter() - start) * 100)
    return {
        "ms_per_pair": times,
        "median": statistics.median(times),
        "digest": hashlib.sha256(repr(expected).encode()).hexdigest(),
    }


if __name__ == "__main__":
    print(json.dumps(measure()))
