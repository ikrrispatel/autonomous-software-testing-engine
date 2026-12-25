"""Run two counterbalanced passes and an external generator comparison."""

import json
import platform
import random
import time
from pathlib import Path

from hypothesis import Phase, given, settings
from hypothesis import seed as fixed
from hypothesis import strategies as st

from branchloom.cases import CASES
from branchloom.inputs import ALPHABET
from branchloom.model import analyze
from branchloom.search import MODES
from branchloom.worker import run


def external(source, seed):
    pools = {
        "int": st.integers(-128, 127),
        "str": st.text(alphabet=ALPHABET, max_size=12),
        "list[int]": st.lists(st.integers(-8, 8), max_size=12),
    }
    suite = []

    @fixed(seed)
    @settings(database=None, deadline=None, max_examples=64, phases=[Phase.generate])
    @given(st.tuples(*(pools[k] for k in analyze(source).kinds)))
    def collect(values):
        suite.append(list(values))

    collect()
    return suite


def main():
    dest = Path("reports")
    out = []
    cold = []
    mutations = {}
    for _ in range(20):
        t = time.perf_counter()
        run({"op": "health"})
        cold.append(time.perf_counter() - t)
    for repeat in range(2):
        for name, c in CASES.items():
            print(repeat, name, flush=True)
            tasks = [
                (mode, i, timed)
                for i in range(5)
                for mode in MODES
                for timed in (False, True)
            ]
            random.Random(101 + repeat).shuffle(tasks)
            batch = run({"op": "matrix", "name": name, "tasks": tasks})
            for row in batch:
                out.append(dict(row, repeat=repeat))
            if not repeat:
                mutations[name] = run(
                    {
                        "op": "mutate",
                        "name": name,
                        "seed": 0,
                        "mode": "combined",
                        "count": 64,
                    }
                )
                for i in range(5):
                    suite = external(c.source, i)
                    out.append(
                        dict(
                            run(
                                {
                                    "op": "external",
                                    "name": name,
                                    "seed": i,
                                    "suite": suite,
                                }
                            ),
                            repeat=0,
                        )
                    )
    data = {
        "machine": platform.machine(),
        "python": platform.python_version(),
        "cold": cold,
        "mutations": mutations,
        "trials": out,
    }
    (dest / "raw.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
