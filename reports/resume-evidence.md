# Evidence for a résumé

- Exposed 10 of 10 controlled Python defects versus 8 with random search by combining AST-derived partitions, bounded predicate search and coverage feedback across five seeds.
- Increased detections within five tests from 52 to 82 per 100 paired campaigns by prioritizing incremental control coverage.
- Cut median variant generation time from 3.446 to 0.549 ms per two-program batch by skipping ineligible AST nodes and replacing deep copies, with identical variant digests.
- Replayed 100 of 100 combined fixed-budget failures after structured shrinking by preserving the failing contract signature.

[Study](results.md) · [Profiling](../docs/architecture.md) · [Scope](review.md)

Keywords include Python, AST analysis, property-based testing, mutation testing, regression testing, coverage instrumentation, delta debugging, pytest, Hypothesis, CI and performance profiling.
