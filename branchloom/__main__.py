import argparse
import json
import sys
from xml.etree import ElementTree as ET

from .cases import CASES
from .search import MODES
from .worker import Stopped, run


def main():
    p = argparse.ArgumentParser(description="Branchloom • reviewed Python examples")
    p.add_argument(
        "op",
        choices=[
            "analyze",
            "generate",
            "fuzz",
            "replay",
            "minimize",
            "compare",
            "mutate",
            "benchmark",
        ],
    )
    p.add_argument("name", choices=[*CASES, "-"])
    p.add_argument("--mode", choices=MODES, default="combined")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument(
        "--count", type=int, choices=range(1, 257), metavar="1..256", default=None
    )
    p.add_argument("--args", type=json.loads)
    p.add_argument("--fail", action="store_true", help="exit 1 on detected failures")
    p.add_argument(
        "--python", action="store_true", help="emit regression tests with generate"
    )
    p.add_argument(
        "--junit",
        action="store_true",
        help="emit one JUnit case per campaign with fuzz",
    )
    p.add_argument("--timed", action="store_true", help="resident benchmark window")
    a = p.parse_args()
    if a.count is not None and a.op not in ("fuzz", "generate", "mutate", "compare"):
        p.error("this operation has no configurable count")
    if a.count is None:
        a.count = 64
    if a.python and a.op != "generate" or a.junit and a.op != "fuzz":
        p.error("invalid format")
    if a.timed and a.op != "benchmark":
        p.error("--timed requires benchmark")
    if a.fail and a.op not in ("benchmark", "fuzz", "compare", "minimize", "replay"):
        p.error("--fail needs a diagnostic operation")
    if a.op in ("minimize", "replay") and type(a.args) is not list:
        p.error("--args requires a JSON array")
    try:
        if a.name == "-":
            if a.op != "analyze":
                p.error("stdin is static analysis only")
            source = sys.stdin.buffer.read(16385)
            if len(source) > 16384:
                raise ValueError("source too long")
            result = run({"op": "static", "source": source.decode()})
        else:
            result = run(vars(a))
    except (Stopped, ValueError, SyntaxError, RecursionError) as e:
        p.error(str(e))
    failed = bool(
        result.get("failures")
        or result.get("signature")
        or result.get("hit")
        or "suspected" in result.get("changes", [])
    )
    if a.python:
        print("from branchloom.worker import run")
        print("def test_revision():")
        for x in result["inputs"]:
            req = {
                "op": "replay",
                "name": a.name,
                "args": x,
                "seed": a.seed,
                "mode": a.mode,
            }
            print(f"    assert run({req!r})['signature'] is None")
    elif a.junit:
        root = ET.Element(
            "testsuite", name="branchloom", tests="1", failures=str(int(failed))
        )
        node = ET.SubElement(root, "testcase", name=a.name)
        if failed:
            ET.SubElement(node, "failure").text = json.dumps(result["failures"])
        print(ET.tostring(root, encoding="unicode"))
    else:
        print(json.dumps(result, indent=2))
    return int(a.fail and failed)


if __name__ == "__main__":
    sys.exit(main())
