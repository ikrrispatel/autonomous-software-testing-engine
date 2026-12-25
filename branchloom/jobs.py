"""The public execution surface takes a registry key and data only."""

from dataclasses import asdict
import platform
from .cases import CASES
from .trace import Probe
from .contract import check
from .inputs import valid
from .search import search
from .score import evaluate
from .order import compare
from .shrink import group, shrink


def dispatch(q):
    op = q["op"]
    if op == "benchmark":
        from .experiment import trial

        return trial(q["name"], q["mode"], q["seed"], q["timed"])
    name = q["name"]
    c = CASES[name]
    control = Probe(c.source)
    if op == "analyze":
        return asdict(control.model)
    if op in ("replay", "minimize"):
        suite = [q["args"]]
    else:
        rows = search(control, q["mode"], q["seed"], q["count"])
        suite = [x for x, _, _ in rows]
    if not all(type(x) is list and valid(control.model, x) for x in suite):
        raise ValueError("invalid inputs")
    info = dict(
        target=name,
        seed=q["seed"],
        strategy=q["mode"],
        python=platform.python_version(),
        platform=platform.system(),
        machine=platform.machine(),
        **c.manifest(),
    )
    if op == "generate":
        return dict(info, inputs=suite)
    if op == "mutate":
        return dict(info, **evaluate(name, suite))
    if op == "compare":
        return dict(info, inputs=suite, changes=compare(name, suite, set()))
    p = Probe(c.changed)

    def fault(a):
        return check(name, p, a)

    if op == "replay":
        return dict(info, signature=fault(suite[0]), args=suite[0])
    if op == "minimize":
        return dict(info, **shrink(suite[0], fault))
    if op != "fuzz":
        raise ValueError("unsupported operation")
    keys = [fault(x) for x in suite]
    groups = group(keys)
    failures = []
    for signature, indices in groups.items():
        item = shrink(suite[indices[0]], fault)
        item.update(indices=indices, replayed=fault(item["minimal"]) == signature)
        failures.append(item)
    seen: set = set()
    progress = []
    for i, (_, hits, t) in enumerate(rows):
        if hits - seen:
            seen.update(hits)
            progress.append(dict(index=i, elapsed=t, features=sorted(seen)))
    return dict(info, tests=len(keys), failures=failures, control_progress=progress)
