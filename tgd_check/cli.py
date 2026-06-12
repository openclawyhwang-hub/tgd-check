"""CLI entry point for tgd-check."""

import argparse
import sys
from pathlib import Path

from tgd_check import __version__
from tgd_check.engine import CheckEngine
from tgd_check.reporter import Reporter
from tgd_check.rules.agents import AgentsMdRule
from tgd_check.rules.files import RequiredFilesRule
from tgd_check.rules.git import GitHealthRule
from tgd_check.rules.readme import ReadmeQualityRule
from tgd_check.rules.skills import SkillsDirectoryRule


def build_engine() -> CheckEngine:
    """Build the engine with all default rules."""
    return CheckEngine(rules=[
        RequiredFilesRule(),
        AgentsMdRule(),
        ReadmeQualityRule(),
        SkillsDirectoryRule(),
        GitHealthRule(),
    ])


def main(argv: list[str] | None = None) -> int:
    """Main entry point. Returns exit code."""
    parser = argparse.ArgumentParser(
        prog="tgd-check",
        description="Validate your project's tGD compliance in seconds",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Project path to check (default: current directory)",
    )
    parser.add_argument(
        "--format",
        choices=["table", "json", "markdown"],
        default="table",
        help="Output format (default: table)",
    )
    parser.add_argument(
        "--include",
        help="Comma-separated list of categories to include (e.g., files,agents)",
    )
    parser.add_argument(
        "--exclude",
        help="Comma-separated list of categories to exclude",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version information",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose output",
    )

    args = parser.parse_args(argv)

    if args.version:
        print(f"tgd-check v{__version__}")
        return 0

    project_path = Path(args.path).resolve()

    if not project_path.exists():
        print(f"Error: path does not exist: {project_path}", file=sys.stderr)
        return 2

    if not project_path.is_dir():
        print(f"Error: path is not a directory: {project_path}", file=sys.stderr)
        return 2

    engine = build_engine()
    reporter = Reporter()

    if args.include:
        categories = [c.strip() for c in args.include.split(",")]
        results = []
        for cat in categories:
            results.extend(engine.run_category(cat, project_path))
    elif args.exclude:
        exclude = set(c.strip() for c in args.exclude.split(","))
        all_results = engine.run_all(project_path)
        results = [r for r in all_results if r.rule_name.split(".")[0] not in exclude]
    else:
        results = engine.run_all(project_path)

    score = engine.score(results)
    exit_code = engine.exit_code(results)

    if args.format == "json":
        print(reporter.json(results, score))
    elif args.format == "markdown":
        print(reporter.markdown(results, score))
    else:
        print(reporter.table(results, score))

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
