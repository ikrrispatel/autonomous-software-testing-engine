# Engineering milestone plan

Complete this plan after scope classification and before implementation. The
runtime lifecycle is `planned` -> `in_progress` -> `implemented` -> `validated`
-> `committed` -> `verified`. Select only milestones justified by this
project's actual scope; do not create work to fill a contribution target.

| ID | Milestone | Applicable | Dependencies | Applicability rationale | Validation command/evidence | Commit | Status | Commit rationale |
|---|---|---|---|---|---|---|---|---|
| M01 | Architecture, references and dependency preflight | yes |  | 15 pinned sources, audited locked graph and frozen experiment design | uv lock --check --offline && test "$(grep -c github.com references/REFERENCE_ANALYSIS.md)" = 15 passed and diff checked | `704ce691c45efd89d58f6dc6a681937b2a9cfc98` | verified |  |
| M02 | Static model and input domains | yes | M01 | pytest tests/test_model.py covers signatures, nested control flow, rejection | python -m pytest -q tests/test_model.py passed and diff checked | `f80bc1ec0118c7f07c191cd9167460c22ed62b3a` | verified |  |
| M03 | Typed random and partition baselines | yes | M02 | pytest tests/test_inputs.py checks bounds, combinations and seeds | python -m pytest -q tests/test_inputs.py passed and diff checked | `8efee92a9f27f24e76ff1f218937452ec2e8a19e` | verified |  |
| M04 | Bounded predicate search | yes | M03 | pytest tests/test_constraints.py exercises sat, unsat, unknown and limits | python -m pytest -q tests/test_constraints.py passed and diff checked | `aedd3f1b2bc509d5c28bad4601b1ffc30020b784` | verified |  |
| M05 | Statement and branch instrumentation | yes | M04 | pytest tests/test_trace.py checks exact outcomes including loops | python -m pytest -q tests/test_trace.py passed and diff checked | `67bc7cbb302039de5095f7a8cfe533e387e03c6d` | verified |  |
| M06 | Persistence and migrations | no | | No database or schema migration | | | not_applicable | |
| M07 | API contracts and schemas | no | | No network API, CLI schema exercised in integration | | | not_applicable | |
| M08 | External integrations | no | | No external runtime service | | | not_applicable | |
| M09 | Coverage feedback and scheduling | yes | M05 | pytest tests/test_search.py checks novelty, fair caps and duplicate avoidance | python -m pytest -q tests/test_search.py passed and diff checked | `9897dde21cbbf2d904f783a30fb5adb0abe7d77c` | verified |  |
| M10 | Worker isolation and resource controls | yes | M09 | pytest tests/test_worker.py checks cancellation, timeout and limits | python -m pytest -q tests/test_worker.py passed and diff checked | `22b40cd8e5e081802fc38af96671b7be97c64db3` | verified |  |
| M11 | Controlled corpus and oracle tests | yes | M10 | pytest tests/test_cases.py checks independent specifications and negative controls | python -m pytest -q tests/test_cases.py passed and diff checked | `3f3974e5e22a7f7c4d4be3f19aedfaec7a05a871` | verified |  |
| M13 | Property and metamorphic contracts | yes | M11 | pytest tests/test_contract.py checks invariants and false positives | python -m pytest -q tests/test_contract.py passed and diff checked | `66488fc054806b6195877dc15121302ef87bc9d7` | verified |  |
| M14 | Failure grouping, replay and shrinking | yes | M13 | pytest tests/test_shrink.py proves predicate preservation and budget | python -m pytest -q tests/test_shrink.py passed and diff checked | `7f11fcc51153a924a855744f26c648f307ad732f` | verified |  |
| M23 | Single-site mutation operators | yes | M14 | pytest tests/test_mutants.py proves independent transformations | python -m pytest -q tests/test_mutants.py passed and diff checked | `64372c46e00e52751a2fe304228ef796f8ad655c` | verified |  |
| M24 | Mutation evaluation | yes | M23 | pytest tests/test_score.py checks exclusive statuses and denominators | python -m pytest -q tests/test_score.py passed and diff checked | `9f19a8e8954ccf68ed38cc9535e7f6a269a5a617` | verified |  |
| M25 | Regression, prioritization and reduction | yes | M24 | pytest tests/test_order.py checks changed behavior, order and set preservation | python -m pytest -q tests/test_order.py passed and diff checked | `5da55569669f18432c4a779386a55866036672af` | verified |  |
| M12 | CLI and integration | yes | M25 | pytest tests/test_cli.py exercises JSON, replay and CI failure output | python -m pytest -q tests/test_cli.py passed and diff checked | `5e5e4ea42bfe5c8d644b35bacc672242d29b7f54` | verified |  |
| M15 | Profile and optimize hot path | yes | M12 | Paired before and after on identical cases with behavior equality | python -m pytest -q tests/test_mutants.py tests/test_profile.py passed and diff checked | `98273faa87755f3ff1b67f2cdea7541de4dadb3f` | verified |  |
| M16 | Predefined comparative experiments | yes | M15 | Paired count and timed trials, mutation, prioritization and replay evidence | python -m pytest -q && python summarize.py &#124; cmp - reports/results.md passed and diff checked | `3ff628c8499e3d1af8a2dc90460151ec3382fd15` | verified |  |
| M17 | Frontend functionality | no | | CLI and machine reports sufficient | | | not_applicable | |
| M18 | Accessibility and browser validation | no | | No browser surface | | | not_applicable | |
| M20 | CI and integration checks | yes | M16 | Frozen local test, lint, type and coverage commands | uv sync --locked --no-build && ruff format --check . && ruff check . && mypy branchloom && coverage run --branch --source=branchloom -m pytest -q && coverage report && python summarize.py &#124; diff - reports/results.md passed and diff checked | `5ccd69010fb614cdc4b1798f6bbcb6bfda8586f3` | verified |  |
| M21 | Read-only review and remediation | yes | M20 | Record findings and repeat affected checks | ruff check . && mypy branchloom && python -m pytest -q && python summarize.py &#124; cmp - reports/results.md passed and diff checked | `e8938395956ffcffc91ab088ab6ff8dc840c77ec` | verified |  |
| M19 | Technical documentation | yes | M21 | Reproduce commands and cross-check claims against raw results | python -m branchloom replay gate --args "[42]" &#124; grep gate:spec && python summarize.py &#124; cmp - reports/results.md && test -s docs/threat-model.md passed and diff checked | `e4abda6850be7a6019bfbf05bab9d226affa991a` | verified |  |
| M22 | Release candidate evidence | yes | M19 | Local readiness manifest and security evidence, mandatory human review pending | python ../../scripts/validate_quality_manifest.py . --stage portfolio && python -m pytest -q && python summarize.py &#124; cmp - reports/results.md passed and diff checked | `89ac7ed73a1c11f963365a62103644d865c587a1` | verified |  |

## Commit contract

Use `scripts/milestone_checkpoint.py` for each lifecycle transition. It writes
`.projectforge/MILESTONE_EVENTS.jsonl`, updates this ledger, and records a
status handoff. The command never creates a Git commit: commit the validated
implementation, then record `committed` with the actual hash immediately.

Each verified row must name one coherent non-empty commit and link to focused
validation evidence. A commit may cover multiple rows only when the changes are
technically inseparable and independently explainable; record `shared: ...` or
`inseparable: ...` in the final column and provide implementation paths during
the `implemented` checkpoint. Never split trivial edits, create empty commits,
backdate work, or commit a milestone whose required validation is absent.

## Session handoff

Update `.projectforge/STATUS.md` after each committed milestone with the phase,
validation result, commit, remaining blockers, and next milestone. Update
`.projectforge/DECISIONS.md` when the milestone changes architecture, scope,
dependencies, or risk.
