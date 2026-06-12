"""Validation engine that orchestrates all check rules."""

from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class CheckEngine:
    """Runs rules and calculates compliance score."""

    def __init__(self, rules: list[CheckRule] | None = None):
        self.rules = rules or []

    def run_all(self, project_path: Path) -> list[RuleResult]:
        """Run all registered rules."""
        return [rule.check(project_path) for rule in self.rules]

    def run_category(self, category: str, project_path: Path) -> list[RuleResult]:
        """Run rules in a specific category."""
        return [
            rule.check(project_path)
            for rule in self.rules
            if rule.category == category
        ]

    def score(self, results: list[RuleResult]) -> int:
        """Calculate compliance score 0-100."""
        if not results:
            return 100
        passed = sum(1 for r in results if r.passed)
        return int((passed / len(results)) * 100)

    def exit_code(self, results: list[RuleResult]) -> int:
        """Return exit code based on score: 0=pass, 1=warning, 2=fail."""
        s = self.score(results)
        if s >= 80:
            return 0
        elif s >= 50:
            return 1
        return 2
