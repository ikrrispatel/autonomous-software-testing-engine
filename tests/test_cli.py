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


@pytest.mark.parametrize(
    "op,opts", [("benchmark", []), ("compare", []), ("replay", ["--args", "[42]"])]
)
def test_ci_status(monkeypatch, capsys, op, opts):
    from branchloom.__main__ import main

    monkeypatch.setattr(sys, "argv", ["branchloom", op, "gate", "--fail", *opts])
    assert main() == 1
    assert json.loads(capsys.readouterr().out)


def test_emit(monkeypatch, capsys):
    from branchloom.__main__ import main

    for opts in [["generate", "gate", "--python"], ["fuzz", "gate", "--junit"]]:
        monkeypatch.setattr(sys, "argv", ["branchloom", *opts])
        assert main() == 0
        assert capsys.readouterr().out


def test_bad_request():
    assert cli("replay", "field", "--args", '"a"').returncode == 2
    assert cli("generate", "gate", "--timed").returncode == 2
    assert cli("analyze", "-", data="x" * 16385).returncode == 2
    assert (
        cli("analyze", "-", data="def f(x:int): return " + "1+" * 6000 + "1").returncode
        == 2
    )


def test_budget():
    assert cli("benchmark", "gate", "--count", "8").returncode == 2
