# Local release candidate • 2026-12-25

The scope is a Python testing engine for reviewed local functions. Running user code, historical software, browser automation, cloud execution and hostile-code isolation are outside this release. Ten original controlled defects and 75 additional mutants are separate populations. Review the full results, study limitations, MIT license and threat model before approving publication.

The locked environment passed Ruff formatting and lint, mypy on 16 modules, 53 pytest tests, summary reconstruction and generated regression replay. Coverage.py measured 617/679 statements and 238/286 branches in the engine. Fresh isolated child activity does not report to the parent coverage session. The generated gate test failed as expected at 42. This intentional failure is separate from the passing engine tests.

pip-audit and Trivy found zero known dependency vulnerabilities. Gitleaks history scan found no leaks. Semgrep scanned 19 files under three local rules with zero findings. AgentShield 1.6.0 reported zero findings in its single configuration file. Scans have limited scope. Independent review fixes and open limitations appear in review.md.

The CI workflow uses read-only permissions and pinned actions. Local equivalents were exercised on macOS. The [owner review](../.projectforge/review.json) approved the implementation and results for MIT publication. See the [release notes](release.md) and [hosted workflow](https://github.com/ikrrispatel/autonomous-software-testing-engine/actions/workflows/test.yml). External replication remains open.
