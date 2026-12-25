"""The public execution surface takes a registry key and data only."""

import platform
from dataclasses import asdict

from .cases import CASES
from .contract import check
from .inputs import valid
from .order import compare
from .score import evaluate
from .search import search
from .shrink import group, shrink
from .trace import Probe


def dispatch(q):
    op = q["op"]
    if op == "static":
        from .model import analyze

        return asdict(analyze(q["source"]))
    if op in ("benchmark", "matrix", "external"):
        from .experiment import trial

        if op == "matrix":
            return [trial(q["name"], m, s, t) for m, s, t in q["tasks"]]
        if op == "external":
            from .inputs import valid as accepts

            model = Probe(CASES[q["name"]].source).model
            if not all(accepts(model, x) for x in q["suite"]):
                raise ValueError("invalid suite")
            return trial(q["name"], "hypothesis", q["seed"], False, q["suite"])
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
            progress.append({"index": i, "elapsed": t, "features": sorted(seen)})
    return dict(info, tests=len(keys), failures=failures, control_progress=progress)
