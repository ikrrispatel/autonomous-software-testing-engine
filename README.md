# Branchloom

Branchloom tests changes to small Python functions. It builds an input suite against a control program, freezes it, checks a revision against an independent specification, and reduces each failing example for replay. Everything runs locally. No model, network service or runtime dependency is required.

## What did the tests find?
 With 64 inputs per program, boundary search and combined search each exposed all ten controlled defects. Uniform typed search found eight across five seeds. Giving every method 10 ms of resident search erased the difference. A suite reduced to preserve coverage still lost 18 of 100 detections. [See the measurements](reports/results.md) and [review caveats](reports/review.md).

The [v0.1.0 study](reports/release.md) covers 1,250 trials on ten original Python programs with controlled defects and no historical bugs. At 64 examples, boundary generation matched combined detection at lower cost. Both succeeded in 50/50 campaigns per pass, compared with 33/50 for random and 43/50 in a separate Hypothesis comparison.

Combined generation produced 230,316 traced examples/s. This measures search with control tracing and excludes revision scoring, process startup and reporting. Median search plus first detection was 0.248 ms. Prioritizing by coverage detected failures within five tests in 82/100 campaigns versus 52/100 in ordinary order. See the [methodology](docs/architecture.md) for denominators and limits.

## Reproduce a failure

Use CPython 3.13 on macOS or Linux from the repository root. Measurements used Apple Silicon macOS. [Check Branchloom on Linux](https://github.com/ikrrispatel/autonomous-software-testing-engine/actions/workflows/test.yml).

```sh
uv sync --locked --no-build
uv run --frozen python -m branchloom analyze gate
uv run --frozen python -m branchloom fuzz gate --mode combined --seed 0
uv run --frozen python -m branchloom replay gate --args '[42]'
uv run --frozen python -m branchloom minimize reset --args '[[1,-2,3]]'
```

The gate accepts 42 and above. Its seeded revision requires strictly more than 42. The report identifies `gate:spec`, shows the input, records both source digests and reports whether the reduced case failed again. All changes in the supplied registry are deliberate. A failed regression test is expected.

## Commands

Run each after `uv run --frozen python -m branchloom`. Use `--help` for registry keys and strategies. JSON is the default.

|Command|Result|
|---|---|
|`analyze - < example.py`|Static facts for one function, up to 16 KiB. No import or execution.|
|`generate wrap --count 32 --python`|A pytest regression test. Redirect to a local test file and run it from this checkout. Omit the flag for JSON inputs.|
|`fuzz unique --junit --fail`|One campaign as JUnit XML. Exit 1 when a defect is detected.|
|`mutate wallet`|Single-site variants of the control, verdicts and score.|
|`compare divide`|Observed changes for matching inputs. Each is suspect until intent is established.|
|`benchmark digits --mode feedback --timed`|One resident 10 ms search. Omit the flag for 64 examples.|
|`replay field --args '["a:b"]'`|Check one case against the reviewed contract.|

The execution registry is closed. Source supplied on stdin is for analysis only. A new program requires local code review, a bounded input model, a separately justified specification and an entry in [cases.py](branchloom/cases.py). Do not run untrusted source. Read the [threat model](docs/threat-model.md) before extending the registry.

## Validate and measure

```sh
uv run --frozen ruff check .
uv run --frozen mypy branchloom
uv run --frozen coverage run --branch --source=branchloom -m pytest
uv run --frozen coverage report
uv run --frozen python summarize.py
```

The last command checks the captured rows and emits Markdown. To repeat experiments in a disposable checkout, run `uv run --frozen python benchmark.py` and then `uv run --frozen python summarize.py > reports/results.md`. The first command replaces the local raw report. Timings and time-limited inputs vary. [Methods](docs/architecture.md) explain budgets and denominators. [Source notes](references/REFERENCE_ANALYSIS.md), [licenses](references/LICENSE_REVIEW.md), [interview notes](docs/interview.md) and [resume evidence](reports/resume-evidence.md) accompany the study.
