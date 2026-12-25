import json
from pathlib import Path


def test_behavior():
    before, after = [
        json.loads(Path("reports", f"{x}.json").read_text())
        for x in ("before", "after")
    ]
    assert before["digest"] == after["digest"]
