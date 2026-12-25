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
