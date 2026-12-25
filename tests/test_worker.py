import os
import threading

import pytest

from branchloom.worker import Stopped, run


def test_private(monkeypatch):
    monkeypatch.setenv("UNRELATED_SECRET", "test")
    info = run({"op": "health"})
    assert not info["inherited"] and not os.path.exists(info["cwd"])
    assert info["files"] <= 64 and info["bytes"] <= 8388608 and info["cpu"] <= 60


def test_timeout_cancel():
    with pytest.raises(Stopped, match="timeout"):
        run({"op": "health"}, timeout=0)
    event = threading.Event()
    event.set()
    with pytest.raises(Stopped, match="cancelled"):
        run({"op": "health"}, cancel=event)


def test_oversize():
    with pytest.raises(ValueError):
        run({"op": "x" * 70000})
