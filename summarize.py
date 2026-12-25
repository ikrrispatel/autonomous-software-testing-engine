"""Regenerate the measured comparison from captured rows."""

import json
import statistics as st
from collections import Counter
from pathlib import Path

from branchloom.cases import CASES
from branchloom.search import MODES


def med(xs):
    return st.median(xs)


def summary(d):
    rows = d["trials"]
    assert len(rows) == 1250
    assert all(r["hit"] == r["replay"] and r["invalid"] == 0 for r in rows)
    assert all(r["tests"] == 64 for r in rows if not r["timed"])
    fixed = [r for r in rows if not r["timed"] and r["mode"] != "hypothesis"]
    assert len({(r["target"], r["mode"], r["seed"], r["digest"]) for r in fixed}) == 300
    print("# Measured results\n")
    print(
        "CPython",
        d["python"],
        d["machine"],
        ". Cold worker round trip including polling, median of 20",
        round(med(d["cold"]) * 1000, 2),
        "ms. Resident timings exclude startup. Branch mean excludes divide (no tracked decision). A hit requires successful replay of original and reduced inputs. Rates aggregate tests over search time including tracing. First is median revision scoring time to first hit conditional on success, after suite generation.\n",
    )
    print(
        "Maximum shared matrix worker RSS",
        round(max(r["rss_mib"] for r in rows if r["mode"] != "hypothesis"), 2),
        "MiB. Hypothesis scoring worker maximum",
        round(max(r["rss_mib"] for r in rows if r["mode"] == "hypothesis"), 2),
        "MiB. Excludes the parent process.\n",
    )
    for timed in (False, True):
        print("##", "10 ms search window" if timed else "64 examples")
        print(
            "\n|Mode|Pass 1 / 50|Pass 2 / 50|Held out hits / trials|Unique / 10|Tests|Line %|Decision %|Tests/s|First µs|CPU %|"
        )
        print("|---" * 11 + "|")
        for mode in (*MODES, "hypothesis"):
            group = [r for r in rows if r["mode"] == mode and r["timed"] == timed]
            if not group:
                continue
            hits = [r for r in group if r["hit"]]
            held = [r for r in group if r["target"] not in ("gate", "compare")]
            count = sum(r["tests"] for r in group)
            t = sum(r["seconds"] for r in group)
            cells = [
                mode,
                *[
                    sum(r["repeat"] == i for r in hits)
                    if i == 0 or mode != "hypothesis"
                    else "—"
                    for i in (0, 1)
                ],
                f"{sum(r['hit'] for r in held)}/{len(held)}",
                len({r["target"] for r in hits}),
                count,
                *[
                    round(100 * st.mean(r[k] for r in group if r[k] is not None), 2)
                    for k in ["lines", "branches"]
                ],
                round(count / t) if mode != "hypothesis" else "—",
                round(med([r["first"] for r in hits]) * 1e6, 2),
                round(100 * sum(r["cpu"] for r in group) / t, 1)
                if mode != "hypothesis"
                else "—",
            ]
            print("|", "|".join(map(str, cells)), "|")
        print()
    print("## Fixed suite detections and mutations\n")
    print(
        "Each cell counts hits across five seeds on pass one. Mutation uses the combined seed-zero suite.\n"
    )
    print("|Program|Category|" + "|".join((*MODES, "hypothesis")) + "|Mutation counts|")
    print("|---" * 10 + "|")
    counts = Counter()
    for name, c in CASES.items():
        result = d["mutations"][name]
        assert all(result[k] == v for k, v in c.manifest().items())
        counts.update(result["counts"])
        print(
            "|",
            "|".join(
                map(
                    str,
                    [
                        name,
                        c.category,
                        *[
                            sum(
                                r["hit"]
                                for r in rows
                                if r["target"] == name
                                and not r["timed"]
                                and r["mode"] == mode
                                and not r["repeat"]
                            )
                            for mode in (*MODES, "hypothesis")
                        ],
                        result["counts"],
                    ],
                )
            ),
            "|",
        )
    print(
        "\nPooled",
        dict(counts),
        "score",
        round(counts["killed"] / (counts["killed"] + counts["survived"]), 4),
    )
    print("\n## Fixed combined campaign\n")
    g = [r for r in fixed if r["mode"] == "combined"]
    s = [r["shrink"] for r in g if r["hit"]]
    print(
        "Alerts",
        sum(r["alerts"] for r in g),
        "of",
        sum(r["tests"] for r in g),
        "control checks. Replays",
        len(s),
        ". Total compact JSON bytes before, after, predicate calls",
        *[sum(x[k] for x in s) for k in ["before", "after", "calls"]],
    )
    print("\n|Order|Suite size total|By test 1|By 5|By 16|Ever|Median µs to hit|")
    print("|---|---|---|---|---|---|---|")
    for k in g[0]["orders"]:
        all_orders = [r["orders"][k] for r in g]
        success = [x for x in all_orders if x[1]]
        print(
            "|",
            "|".join(
                map(
                    str,
                    [
                        k,
                        sum(x[0] for x in all_orders),
                        *[sum(x[1] <= i for x in success) for i in [1, 5, 16, 64]],
                        round(med([x[2] for x in success]) * 1e6, 2),
                    ],
                )
            ),
            "|",
        )
    print(
        "\nRevision contract checks per second",
        round(sum(r["tests"] for r in g) / sum(r["scoring"] for r in g)),
        "including relation calls. Median search plus first scoring hit",
        round(med([r["seconds"] + r["first"] for r in g]) * 1000, 4),
        "ms.",
    )
    print(
        "\nThe six survivors are likely equivalent by inspection. Only the three unary suspects were excluded by the predefined rule. See [review](review.md)."
    )
    for k in ["seconds", "scoring"]:
        xs = sorted(r[k] * 1000 for r in g)
        print(
            "\n",
            k,
            "p50/95/99 ms per 64 examples (nearest rank)",
            *[round(xs[i], 4) for i in (49, 94, 98)],
        )
    t = [r for r in rows if r["timed"]]
    print(
        "\nTimed search maximum ms",
        round(max(x["seconds"] for x in t) * 1000, 3),
        "max tests",
        max(x["tests"] for x in t),
        "nonunique draws",
        sum(x["tests"] - x["distinct"] for x in t),
    )
    print(
        "\nAll rows including external comparator, false alerts / checks",
        sum(x["alerts"] for x in rows),
        "/",
        sum(x["tests"] for x in rows),
        "and invalid inputs",
        sum(x["invalid"] for x in rows),
    )


if __name__ == "__main__":
    summary(json.loads(Path("reports/raw.json").read_text()))
