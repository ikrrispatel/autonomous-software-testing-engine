# Branchloom v0.1.0

Branchloom generates tests for reviewed Python functions, compares revisions against independent specifications and shrinks failures into replayable cases. It includes JSON, JUnit and pytest output. The [MIT release](https://github.com/ikrrispatel/autonomous-software-testing-engine/blob/v0.1.0/LICENSE) preserves the [reviewed implementation](https://github.com/ikrrispatel/autonomous-software-testing-engine/commit/b3cad44ed6233f005f149098c19d14b34e174990).

## Measured on CPython 3.13.18, macOS arm64

- Across 1,250 trials on ten original programs, combined and boundary generation each detected all ten controlled defects. No historical defects were included.
- With 64 examples per campaign, both strategies succeeded in 50/50 campaigns in each pass. Random succeeded in 33/50 and the separate Hypothesis generation comparison in 43/50. Boundary generation matched combined detection at lower cost. All six internal strategies detected every defect with a 10 ms resident search budget.
- Combined replay succeeded in 100/100 fixed campaigns. Observed false alerts were 0/1,594,202 control checks. These results apply only to this corpus.
- Combined generated 230,316 traced examples/s. This excludes revision scoring, startup and reporting. Median search plus first detection was 0.248 ms. Peak shared worker RSS was 29.92 MiB.
- The mutation score was 66/72 (91.67%) after excluding three suspected equivalents. Six survivors also appear equivalent under the supported contracts.
- Prioritization detected 82/100 within five tests versus 52/100 in ordinary order. Preserving coverage alone lost 18 detections. Shrinking saved only 10 bytes across the combined fixed campaigns.

Docker was unavailable. Execution is limited to reviewed local fixtures. Process limits do not isolate host files or network access. See the [study](https://github.com/ikrrispatel/autonomous-software-testing-engine/blob/v0.1.0/reports/results.md), [review](https://github.com/ikrrispatel/autonomous-software-testing-engine/blob/v0.1.0/reports/review.md) and [reproduction instructions](https://github.com/ikrrispatel/autonomous-software-testing-engine/tree/v0.1.0).
