import json
import subprocess
import sys

import pytest

from branchloom.worker import Stopped, run


def cli(*args, data=None):
    return subprocess.run(
        [sys.executable, "-m", "branchloom", *args],
        input=data,
        capture_output=True,
        text=True,
        check=False,
    )


def test_replay():
    r = cli("fuzz", "gate", "--fail")
    assert r.returncode == 1
    report = json.loads(r.stdout)
    args = report["failures"][0]["minimal"]
    assert (
        json.loads(cli("replay", "gate", "--args", json.dumps(args)).stdout)[
            "signature"
        ]
        == "gate:spec"
    )
    assert "failure" in cli("fuzz", "gate", "--junit").stdout


def test_generated():
    code = cli("generate", "gate", "--python").stdout
    assert "def test_" in code
    assert cli("minimize", "reset", "--args", "[[1,-2,3]]").returncode == 0
    assert json.loads(cli("mutate", "unique").stdout)["score"] > 0
    assert "suspected" in cli("compare", "divide").stdout


def test_refusal():
    assert cli("replay", "gate", "--args", "[true]").returncode == 2
    assert cli("fuzz", "../../invalid").returncode == 2
    assert cli("analyze", "- ", data="bad").returncode == 2
    assert "int" in cli("analyze", "-", data="def f(x:int): return x").stdout
    with pytest.raises(Stopped):
        run({"op": "fuzz", "name": "oops"})
