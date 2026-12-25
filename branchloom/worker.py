"""One reviewed job in a fresh process. No customer-supplied scripts."""

import json
import os
import resource
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MAX = 8 * 1024 * 1024


class Stopped(RuntimeError):
    pass


def run(request, timeout=65, cancel=None):
    payload = json.dumps(request, allow_nan=False).encode()
    if len(payload) > 65536:
        raise ValueError("request too large")
    with (
        tempfile.TemporaryDirectory() as tmp,
        tempfile.TemporaryFile() as output,
        tempfile.TemporaryFile() as data,
    ):
        data.write(payload)
        data.seek(0)
        proc = subprocess.Popen(
            [sys.executable, "-I", "-S", "-B", str(Path(__file__).resolve())],
            cwd=tmp,
            env={"HOME": tmp, "TMPDIR": tmp, "LC_ALL": "C"},
            stdin=data,
            stdout=output,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        try:
            end = time.monotonic() + timeout
            while proc.poll() is None:
                if cancel and cancel.is_set():
                    raise Stopped("cancelled")
                if time.monotonic() >= end:
                    raise Stopped("timeout")
                time.sleep(0.005)
            if proc.returncode:
                raise Stopped(f"worker failed ({proc.returncode})")
            output.seek(0)
            return json.loads(output.read(MAX))
        finally:
            if proc.poll() is None:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            proc.wait()


def main():
    for k, n in [
        (resource.RLIMIT_CORE, 0),
        (resource.RLIMIT_CPU, 60),
        (resource.RLIMIT_FSIZE, MAX),
        (resource.RLIMIT_NOFILE, 64),
        (resource.RLIMIT_DATA, 512 * 1024**2),
    ]:
        _, hard = resource.getrlimit(k)
        if hard != resource.RLIM_INFINITY:
            n = min(n, hard)
        if k == resource.RLIMIT_DATA and sys.platform == "darwin":
            continue
        resource.setrlimit(k, (n, n))

    def monitor(*_):
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if rss * (1 if sys.platform == "darwin" else 1024) > 512 * 1024**2:
            os._exit(75)

    signal.signal(signal.SIGALRM, monitor)
    signal.setitimer(signal.ITIMER_REAL, 0.02, 0.02)
    req = json.load(sys.stdin)
    if req["op"] == "health":
        result = {
            "cwd": os.getcwd(),
            "inherited": "UNRELATED_SECRET" in os.environ,
            "files": resource.getrlimit(resource.RLIMIT_NOFILE)[0],
            "bytes": resource.getrlimit(resource.RLIMIT_FSIZE)[0],
            "cpu": resource.getrlimit(resource.RLIMIT_CPU)[0],
        }
    else:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from branchloom.jobs import dispatch

        result = dispatch(req)
    encoded = json.dumps(result, allow_nan=False)
    if len(encoded) > MAX:
        raise ValueError("output too large")
    sys.stdout.write(encoded)


if __name__ == "__main__":
    try:
        main()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
