# Branchloom
Advanced SWE tooling on main. Human publication review required. Sequential milestones below, next dependency in ledger order. Superpowers TDD and ECC Python testing, verification-loop and Python patterns selected. Serena session initialized for TypeScript only. Python changes use local tests and AST inspection.

## Milestone checkpoints
- M01 -> implemented; evidence=none; commit=pending
- M01 -> validated; evidence=uv lock --check --offline && test "$(grep -c github.com references/REFERENCE_ANALYSIS.md)" = 15 passed; commit=pending
- M01 -> committed; evidence=none; commit=704ce691c45efd89d58f6dc6a681937b2a9cfc98
- M01 -> verified; evidence=uv lock --check --offline && test "$(grep -c github.com references/REFERENCE_ANALYSIS.md)" = 15 passed and diff checked; commit=704ce691c45efd89d58f6dc6a681937b2a9cfc98
- M02 -> in_progress; evidence=none; commit=pending
- M02 -> implemented; evidence=none; commit=pending
- M02 -> validated; evidence=python -m pytest -q tests/test_model.py passed; commit=pending
- M02 -> committed; evidence=none; commit=f80bc1ec0118c7f07c191cd9167460c22ed62b3a
- M02 -> verified; evidence=python -m pytest -q tests/test_model.py passed and diff checked; commit=f80bc1ec0118c7f07c191cd9167460c22ed62b3a
- M03 -> in_progress; evidence=none; commit=pending
- M03 -> implemented; evidence=none; commit=pending
- M03 -> validated; evidence=python -m pytest -q tests/test_inputs.py passed; commit=pending
- M03 -> committed; evidence=none; commit=8efee92a9f27f24e76ff1f218937452ec2e8a19e
- M03 -> verified; evidence=python -m pytest -q tests/test_inputs.py passed and diff checked; commit=8efee92a9f27f24e76ff1f218937452ec2e8a19e
- M04 -> in_progress; evidence=none; commit=pending
- M04 -> implemented; evidence=none; commit=pending
- M04 -> validated; evidence=python -m pytest -q tests/test_constraints.py passed; commit=pending
- M04 -> committed; evidence=none; commit=aedd3f1b2bc509d5c28bad4601b1ffc30020b784
- M04 -> verified; evidence=python -m pytest -q tests/test_constraints.py passed and diff checked; commit=aedd3f1b2bc509d5c28bad4601b1ffc30020b784
- M05 -> in_progress; evidence=none; commit=pending
- M05 -> implemented; evidence=none; commit=pending
- M05 -> validated; evidence=python -m pytest -q tests/test_trace.py passed; commit=pending
- M05 -> committed; evidence=none; commit=67bc7cbb302039de5095f7a8cfe533e387e03c6d
- M05 -> verified; evidence=python -m pytest -q tests/test_trace.py passed and diff checked; commit=67bc7cbb302039de5095f7a8cfe533e387e03c6d
- M09 -> in_progress; evidence=none; commit=pending
- M09 -> implemented; evidence=none; commit=pending
- M09 -> validated; evidence=python -m pytest -q tests/test_search.py passed; commit=pending
- M09 -> committed; evidence=none; commit=9897dde21cbbf2d904f783a30fb5adb0abe7d77c
- M09 -> verified; evidence=python -m pytest -q tests/test_search.py passed and diff checked; commit=9897dde21cbbf2d904f783a30fb5adb0abe7d77c
- M10 -> in_progress; evidence=none; commit=pending
- M10 -> implemented; evidence=none; commit=pending
- M10 -> validated; evidence=python -m pytest -q tests/test_worker.py passed; commit=pending
- M10 -> committed; evidence=none; commit=22b40cd8e5e081802fc38af96671b7be97c64db3
- M10 -> verified; evidence=python -m pytest -q tests/test_worker.py passed and diff checked; commit=22b40cd8e5e081802fc38af96671b7be97c64db3
- M11 -> in_progress; evidence=none; commit=pending
- M11 -> implemented; evidence=none; commit=pending
- M11 -> validated; evidence=python -m pytest -q tests/test_cases.py passed; commit=pending
- M11 -> committed; evidence=none; commit=3f3974e5e22a7f7c4d4be3f19aedfaec7a05a871
- M11 -> verified; evidence=python -m pytest -q tests/test_cases.py passed and diff checked; commit=3f3974e5e22a7f7c4d4be3f19aedfaec7a05a871
- M13 -> in_progress; evidence=none; commit=pending
- M13 -> implemented; evidence=none; commit=pending
- M13 -> validated; evidence=python -m pytest -q tests/test_contract.py passed; commit=pending
- M13 -> committed; evidence=none; commit=66488fc054806b6195877dc15121302ef87bc9d7
- M13 -> verified; evidence=python -m pytest -q tests/test_contract.py passed and diff checked; commit=66488fc054806b6195877dc15121302ef87bc9d7
- M14 -> in_progress; evidence=none; commit=pending
- M14 -> implemented; evidence=none; commit=pending
- M14 -> validated; evidence=python -m pytest -q tests/test_shrink.py passed; commit=pending
- M14 -> committed; evidence=none; commit=7f11fcc51153a924a855744f26c648f307ad732f
- M14 -> verified; evidence=python -m pytest -q tests/test_shrink.py passed and diff checked; commit=7f11fcc51153a924a855744f26c648f307ad732f
- M23 -> in_progress; evidence=none; commit=pending
- M23 -> implemented; evidence=none; commit=pending
- M23 -> validated; evidence=python -m pytest -q tests/test_mutants.py passed; commit=pending
- M23 -> committed; evidence=none; commit=64372c46e00e52751a2fe304228ef796f8ad655c
- M23 -> verified; evidence=python -m pytest -q tests/test_mutants.py passed and diff checked; commit=64372c46e00e52751a2fe304228ef796f8ad655c
- M24 -> in_progress; evidence=none; commit=pending
- M24 -> implemented; evidence=none; commit=pending
- M24 -> validated; evidence=python -m pytest -q tests/test_score.py passed; commit=pending
- M24 -> committed; evidence=none; commit=9f19a8e8954ccf68ed38cc9535e7f6a269a5a617
- M24 -> verified; evidence=python -m pytest -q tests/test_score.py passed and diff checked; commit=9f19a8e8954ccf68ed38cc9535e7f6a269a5a617
- M25 -> in_progress; evidence=none; commit=pending
- M25 -> implemented; evidence=none; commit=pending
- M25 -> validated; evidence=python -m pytest -q tests/test_order.py passed; commit=pending
- M25 -> committed; evidence=none; commit=5da55569669f18432c4a779386a55866036672af
- M25 -> verified; evidence=python -m pytest -q tests/test_order.py passed and diff checked; commit=5da55569669f18432c4a779386a55866036672af
- M12 -> in_progress; evidence=none; commit=pending
- M12 -> implemented; evidence=none; commit=pending
- M12 -> validated; evidence=python -m pytest -q tests/test_cli.py passed; commit=pending
- M12 -> committed; evidence=none; commit=5e5e4ea42bfe5c8d644b35bacc672242d29b7f54
- M12 -> verified; evidence=python -m pytest -q tests/test_cli.py passed and diff checked; commit=5e5e4ea42bfe5c8d644b35bacc672242d29b7f54
- M15 -> in_progress; evidence=none; commit=pending
- M15 -> implemented; evidence=none; commit=pending
- M15 -> validated; evidence=python -m pytest -q tests/test_mutants.py tests/test_profile.py passed; commit=pending
- M15 -> committed; evidence=none; commit=98273faa87755f3ff1b67f2cdea7541de4dadb3f
- M15 -> verified; evidence=python -m pytest -q tests/test_mutants.py tests/test_profile.py passed and diff checked; commit=98273faa87755f3ff1b67f2cdea7541de4dadb3f
- M16 -> in_progress; evidence=none; commit=pending
- M16 -> implemented; evidence=none; commit=pending
- M16 -> validated; evidence=python -m pytest -q && python summarize.py | cmp - reports/results.md passed; commit=pending
- M16 -> committed; evidence=none; commit=3ff628c8499e3d1af8a2dc90460151ec3382fd15
- M16 -> verified; evidence=python -m pytest -q && python summarize.py | cmp - reports/results.md passed and diff checked; commit=3ff628c8499e3d1af8a2dc90460151ec3382fd15
- M20 -> in_progress; evidence=none; commit=pending
- M20 -> implemented; evidence=none; commit=pending
- M20 -> validated; evidence=uv sync --locked --no-build && ruff format --check . && ruff check . && mypy branchloom && coverage run --branch --source=branchloom -m pytest -q && coverage report && python summarize.py | diff - reports/results.md passed; commit=pending
- M20 -> committed; evidence=none; commit=5ccd69010fb614cdc4b1798f6bbcb6bfda8586f3
- M20 -> verified; evidence=uv sync --locked --no-build && ruff format --check . && ruff check . && mypy branchloom && coverage run --branch --source=branchloom -m pytest -q && coverage report && python summarize.py | diff - reports/results.md passed and diff checked; commit=5ccd69010fb614cdc4b1798f6bbcb6bfda8586f3
- M21 -> in_progress; evidence=none; commit=pending
- M21 -> implemented; evidence=none; commit=pending
- M21 -> validated; evidence=ruff check . && mypy branchloom && python -m pytest -q && python summarize.py | cmp - reports/results.md passed; commit=pending
- M21 -> committed; evidence=none; commit=e8938395956ffcffc91ab088ab6ff8dc840c77ec
- M21 -> verified; evidence=ruff check . && mypy branchloom && python -m pytest -q && python summarize.py | cmp - reports/results.md passed and diff checked; commit=e8938395956ffcffc91ab088ab6ff8dc840c77ec
- M19 -> in_progress; evidence=none; commit=pending
- M19 -> implemented; evidence=none; commit=pending
- M19 -> validated; evidence=python -m branchloom replay gate --args "[42]" | grep gate:spec && python summarize.py | cmp - reports/results.md && test -s docs/threat-model.md passed; commit=pending
- M19 -> committed; evidence=none; commit=e4abda6850be7a6019bfbf05bab9d226affa991a
- M19 -> verified; evidence=python -m branchloom replay gate --args "[42]" | grep gate:spec && python summarize.py | cmp - reports/results.md && test -s docs/threat-model.md passed and diff checked; commit=e4abda6850be7a6019bfbf05bab9d226affa991a
- M22 -> in_progress; evidence=none; commit=pending

## Candidate handoff
Next action after technical validation is mandatory human review. No remote publication yet. Use the reviewed HEAD and the external receipt for release. Run the portfolio gate and publication gate with the matching stage. Publication remains gated by approval and a subsequent publication manifest. No parallel code integration. Two serial read-only reviews covered 5da5556 and 3ff628c. Graphify AST update and structural lookup verified.
Local checks passed with uv sync --locked --no-build, ruff check ., ruff format --check ., mypy branchloom, coverage run --branch --source=branchloom -m pytest, coverage report, pip-audit on the complete uv export, trivy fs --scanners vuln,secret,misconfig, gitleaks git --log-opts=--all, semgrep scan --config semgrep.yml, and AgentShield. See reports/readiness.md.
- M22 -> implemented; evidence=none; commit=pending
- M22 -> validated; evidence=python ../../scripts/validate_quality_manifest.py . --stage portfolio && python -m pytest -q && python summarize.py | cmp - reports/results.md passed; commit=pending
- M22 -> committed; evidence=none; commit=89ac7ed73a1c11f963365a62103644d865c587a1
- M22 -> verified; evidence=python ../../scripts/validate_quality_manifest.py . --stage portfolio && python -m pytest -q && python summarize.py | cmp - reports/results.md passed and diff checked; commit=89ac7ed73a1c11f963365a62103644d865c587a1

## Local portfolio handoff
All 20 applicable milestones verified through 120 original events. The first ledger check found shell pipelines rendered as extra Markdown columns. Encoded the separators using the original evidence and commit hashes without changing events. The strict project_quality_gate.sh --stage portfolio then passed with 53 tests and all configured scans. The same command with --stage publication passed technical checks and stopped on the portfolio-stage manifest and missing human approval record. Phase is owner review. Preserve this candidate, collect the implementation and results decision, then rerun the exact publication checks before creating a public remote.

## Release v0.1.0
Owner review approved b3cad44ed6233f005f149098c19d14b34e174990 for MIT publication on 2026-12-25. The release documentation records the exact approval and preserves the implementation, raw study and milestone history. The regenerated summary matched the reviewed report byte for byte. Verify the publication gate and hosted main and tag runs against this release.
