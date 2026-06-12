# TASKS: tgd-check

## Task 1: Project scaffolding
- **File**: `pyproject.toml`, `.gitignore`, `tgd_check/__init__.py`, `tgd_check/__main__.py`
- **What**: Create Python project structure, package metadata, git init
- **Verify**: `pip install -e .` works, `python -m tgd_check --help` prints help

## Task 2: Rule base class + RuleResult
- **File**: `tgd_check/rules/__init__.py`, `tgd_check/rules/base.py`
- **What**: Implement `CheckRule` ABC and `RuleResult` dataclass
- **Verify**: Tests pass for creating rules and results

## Task 3: File existence rules
- **File**: `tgd_check/rules/files.py`
- **What**: Check for required files (AGENTS.md, PRD.md, SPEC.md, TASKS.md, README.md, REVIEW.md, TEST-REPORT.md)
- **Verify**: Tests pass for existing/missing files

## Task 4: AGENTS.md validation rules
- **File**: `tgd_check/rules/agents.py`
- **What**: Validate AGENTS.md contains lifecycle commands, sign-off protocol, verification iron law
- **Verify**: Tests pass with valid/invalid AGENTS.md

## Task 5: README.md quality + Skills directory + Git rules
- **File**: `tgd_check/rules/readme.py`, `tgd_check/rules/skills.py`, `tgd_check/rules/git.py`
- **What**: Check README completeness, skills directory structure, git repo health
- **Verify**: Tests pass for each rule category

## Task 6: Validation engine with scoring
- **File**: `tgd_check/engine.py`
- **What**: Engine that runs all/specific rules, calculates compliance score (0-100), exit codes
- **Verify**: Tests pass for engine, scoring, filtering

## Task 7: Reporter (table + JSON + markdown)
- **File**: `tgd_check/reporter.py`
- **What**: Three output formats with consistent structure
- **Verify**: Tests pass for each format

## Task 8: CLI entry point
- **File**: `tgd_check/cli.py`, `tgd_check/__main__.py` (update)
- **What**: argparse CLI with all flags, exit codes, error handling
- **Verify**: Integration tests pass for CLI flags

## Task 9: End-to-end + config support
- **File**: `tgd_check/config.py`, update engine
- **What**: .tgd-check.yaml loading, E2E test with temp tGD project
- **Verify**: Full tgd-check run on a generated tGD project passes complete flow

## Task 10: Final polish + docs
- **File**: `README.md`, `pyproject.toml` (update)
- **What**: Complete README with badges, examples, API docs; update version to 1.0.0
- **Verify**: `tgd-check --version`, README renders correctly
