# PRD: tgd-check

## Executive Summary
**tgd-check** is a CLI tool that validates whether a project directory follows tGD (trunk-based Generative Development) conventions and provides actionable fix suggestions.

## Problem Statement
When working with tGD, teams need a way to verify that projects are properly set up with the required files, skills, and conventions. Manual inspection is error-prone and time-consuming, especially for teams adopting tGD for the first time or auditing many projects.

## Target Audience
- Developers adopting the tGD development framework
- Teams wanting to enforce tGD conventions across projects
- CI/CD pipelines that validate tGD compliance before builds
- New contributors onboarding to tGD projects

## Key Features
1. **File Compliance Check** — Validates existence and content of required files (AGENTS.md, PRD.md, SPEC.md, TASKS.md, README.md, REVIEW.md, TEST-REPORT.md)
2. **Skills Directory Check** — Verifies that skills directory exists with proper structure
3. **AGENTS.md Validation** — Checks that AGENTS.md contains required sections (lifecycle commands, sign-off protocol, etc.)
4. **README.md Quality Check** — Evaluates README completeness (badges, installation, usage, license)
5. **Git Health Check** — Verifies git repo exists, has a .gitignore, and has commits
6. **Compliance Score** — Calculates a numeric score (0-100) summarizing overall compliance
7. **Actionable Suggestions** — For each failure, provides specific fix steps
8. **Multiple Output Formats** — human-readable (table), JSON (for CI), markdown (for documentation)
9. **Custom Rules** — Support for .tgd-check.yaml configuration for project-specific rules
10. **Exit Codes** — 0 = pass, 1 = warnings, 2 = failures (CI-friendly)

## Success Criteria
- CLI executable via `tgd-check <path>` with clear output
- All 10 features implemented and tested
- Test coverage > 85%
- Passes linting (pyflakes or ruff)
- Published on PyPI and GitHub
- Works on macOS, Linux, Windows

## Out of Scope
- Auto-fixing issues (only detection and suggestions)
- Web dashboard or GUI
- IDE integration (plugin/extension)
- Network-based validation (only local filesystem checks)
- Performance scanning or code quality beyond tGD structure
