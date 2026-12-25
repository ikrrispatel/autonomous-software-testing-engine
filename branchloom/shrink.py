import json


def group(keys):
    groups: dict[str, list[int]] = {}
    for i, k in enumerate(keys):
        if k:
            groups.setdefault(k, []).append(i)
    return groups


def reductions(v):
    if type(v) is int and v:
        sign = 1 if v > 0 else -1
        yield from dict.fromkeys([0, sign * (abs(v) // 2), v - sign])
    if isinstance(v, (list, str)):
        n = len(v)
        while n:
            for i in range(0, len(v), n):
                if isinstance(v, str):
                    yield v[:i] + v[i + n :]
                else:
                    yield v[:i] + v[i + n :]
            n //= 2
        if isinstance(v, list):
            for i, item in enumerate(v):
                for alt in reductions(item):
                    yield v[:i] + [alt] + v[i + 1 :]


def shrink(args, predicate, limit=128):
    key = predicate(args)
    if not key or limit < 1:
        raise ValueError("no failure or invalid budget")
    calls = 1
    current = args

    def size(x):
        return len(json.dumps(x, separators=(",", ":")).encode())

    while calls < limit:
        for i, v in enumerate(current):
            for alt in reductions(v):
                candidate = current[:i] + [alt] + current[i + 1 :]
                calls += 1
                if predicate(candidate) == key:
                    current = candidate
                    break
                if calls == limit:
                    break
            else:
                continue
            break
        else:
            break
    return {
        "original": args,
        "minimal": current,
        "signature": key,
        "calls": calls,
        "before": size(args),
        "after": size(current),
    }
