import random
import time

from .constraints import solve
from .inputs import ALPHABET, boundaries, draw

MODES = ("random", "boundary", "property", "feedback", "constraint", "combined")


class Archive:
    def __init__(self):
        self.features: set = set()
        self.seeds: list[list] = []
        self.cursor = 0

    def add(self, args, hits):
        if hits - self.features and len(self.seeds) < 64:
            self.features.update(hits)
            self.seeds.append(args)

    def pick(self):
        a = self.seeds[self.cursor % len(self.seeds)]
        self.cursor += 1
        return a


def mutate(seed, r):
    a = seed.copy()
    i = r.randrange(len(a))
    x = a[i]
    if type(x) is bool:
        a[i] = not x
    elif type(x) is int:
        a[i] = max(-128, min(127, x + r.choice([-8, -2, -1, 1, 2, 8])))
    else:
        j = r.randrange(len(x) + 1)
        v = r.choice(ALPHABET) if type(x) is str else [r.randint(-8, 8)]
        a[i] = (
            x[:j] + r.choice([v, x[:0], x[j : j + 1] * 2]) + x[j + r.randrange(2) :]
        )[:12]
    return a


def search(probe, mode, seed, count, seconds=None):
    if mode not in MODES or not 1 <= count <= 8192:
        raise ValueError("unsupported search")
    start = time.monotonic()
    end = start + seconds if seconds is not None else float("inf")
    m = probe.model
    r = random.Random(seed)
    archive = Archive()
    queue = []
    if mode in ("constraint", "combined"):
        for c in m.conditions:
            for want in (True, False):
                status, witness = solve(m, c["predicate"], want, deadline=end)
                if status == "sat":
                    queue.append(witness)
    if mode in ("boundary", "combined"):
        queue.extend(boundaries(m))
    todo = iter(queue)
    seen: set[str] = set()
    a: list | None
    fallback = iter([[i] for i in range(-128, 128)])
    rows: list[tuple[list, set[str], float]] = []
    while len(rows) < count and time.monotonic() < end:
        for attempt in range(32):
            if time.monotonic() >= end:
                return rows
            a = None
            if attempt < 12:
                if (
                    mode in ("combined", "feedback")
                    and archive.seeds
                    and len(rows) % 3 == 1
                ):
                    a = mutate(archive.pick(), r)
                else:
                    a = next(todo, None)
            if a is None:
                a = draw(m, r, mode == "property" and attempt < 12)
            key = repr(a)
            if key not in seen:
                break
        if key in seen:
            if m.kinds == ["int"] and len(seen) < 256:
                a = next(v for v in fallback if repr(v) not in seen)
                key = repr(a)
            elif m.kinds != ["int"] and set(m.kinds) != {"bool"}:
                continue
        if a is None:
            raise RuntimeError("missing candidate")
        seen.add(key)
        _, hits = probe(a)
        archive.add(a, hits)
        rows.append((a, hits, time.monotonic() - start))
    return rows
