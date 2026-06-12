"""Tests for the validation engine."""

from pathlib import Path

import pytest

from tgd_check.engine import CheckEngine
from tgd_check.rules import CheckRule, RuleResult


class AlwaysPassRule(CheckRule):
    name = "test.always_pass"
    description = "Always passes"
    category = "test"
    severity = "info"

    def check(self, project_path: Path) -> RuleResult:
        return RuleResult(rule_name=self.name, passed=True, message="OK")


class AlwaysFailRule(CheckRule):
    name = "test.always_fail"
    description = "Always fails"
    category = "test"
    severity = "error"

    def check(self, project_path: Path) -> RuleResult:
        return RuleResult(
            rule_name=self.name,
            passed=False,
            message="FAILED",
            suggestion="Fix it",
        )


class TestCheckEngine:
    """Test the CheckEngine."""

    def test_run_all_rules(self, tmp_path: Path):
        """Engine runs all registered rules."""
        engine = CheckEngine(rules=[AlwaysPassRule(), AlwaysFailRule()])
        results = engine.run_all(tmp_path)
        assert len(results) == 2

    def test_run_category_filter(self, tmp_path: Path):
        """Engine can filter by category."""
        engine = CheckEngine(rules=[
            AlwaysPassRule(),
            AlwaysFailRule(),
        ])
        results = engine.run_category("test", tmp_path)
        assert len(results) == 2

        results = engine.run_category("nonexistent", tmp_path)
        assert len(results) == 0

    def test_no_results_returns_empty_list(self, tmp_path: Path):
        """Engine with no rules returns empty."""
        engine = CheckEngine(rules=[])
        results = engine.run_all(tmp_path)
        assert results == []

    def test_score_all_pass(self, tmp_path: Path):
        """Score is 100 when all rules pass."""
        engine = CheckEngine(rules=[AlwaysPassRule()])
        results = engine.run_all(tmp_path)
        score = engine.score(results)
        assert score == 100

    def test_score_all_fail(self, tmp_path: Path):
        """Score is 0 when all rules fail."""
        engine = CheckEngine(rules=[AlwaysFailRule()])
        results = engine.run_all(tmp_path)
        score = engine.score(results)
        assert score == 0

    def test_score_mixed(self, tmp_path: Path):
        """Score reflects pass/fail ratio."""
        engine = CheckEngine(rules=[AlwaysPassRule(), AlwaysFailRule(), AlwaysPassRule()])
        results = engine.run_all(tmp_path)
        # 2 pass / 3 total ≈ 67 (integer division = 66)
        score = engine.score(results)
        assert 60 <= score <= 70

    def test_score_handles_empty(self):
        """Score returns 100 for empty results (no violations)."""
        engine = CheckEngine(rules=[])
        assert engine.score([]) == 100

    def test_exit_code_pass(self, tmp_path: Path):
        """Exit code is 0 when score >= 80."""
        engine = CheckEngine(rules=[AlwaysPassRule()])
        results = engine.run_all(tmp_path)
        code = engine.exit_code(results)
        assert code == 0

    def test_exit_code_warning(self, tmp_path: Path):
        """Exit code is 1 when score 50-79."""
        engine = CheckEngine(rules=[AlwaysPassRule(), AlwaysFailRule()])
        results = engine.run_all(tmp_path)
        code = engine.exit_code(results)
        assert code == 1

    def test_exit_code_fail(self, tmp_path: Path):
        """Exit code is 2 when score < 50."""
        engine = CheckEngine(rules=[AlwaysFailRule(), AlwaysFailRule(), AlwaysPassRule()])
        results = engine.run_all(tmp_path)
        code = engine.exit_code(results)
        assert code == 2
