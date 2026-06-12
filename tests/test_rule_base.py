"""Tests for rule base classes."""

from dataclasses import asdict
from pathlib import Path

import pytest

from tgd_check.rules.base import CheckRule, RuleResult


class TestRuleResult:
    """Test the RuleResult dataclass."""

    def test_create_minimal_result(self):
        """A RuleResult can be created with just required fields."""
        result = RuleResult(
            rule_name="files.agents_md",
            passed=False,
            message="AGENTS.md not found",
        )
        assert result.rule_name == "files.agents_md"
        assert result.passed is False
        assert result.message == "AGENTS.md not found"
        assert result.suggestion is None
        assert result.details is None

    def test_create_full_result(self):
        """A RuleResult can include optional suggestion and details."""
        result = RuleResult(
            rule_name="files.agents_md",
            passed=True,
            message="AGENTS.md exists",
            suggestion="No action needed",
            details={"path": "AGENTS.md", "size_bytes": 1024},
        )
        assert result.suggestion == "No action needed"
        assert result.details == {"path": "AGENTS.md", "size_bytes": 1024}

    def test_result_is_dataclass(self):
        """RuleResult should be a dataclass with asdict support."""
        result = RuleResult(
            rule_name="test.rule",
            passed=True,
            message="OK",
        )
        d = asdict(result)
        assert d["rule_name"] == "test.rule"
        assert d["passed"] is True
        assert d["message"] == "OK"


class TestCheckRule:
    """Test the CheckRule abstract base class."""

    def test_concrete_rule_must_implement_check(self):
        """A concrete rule must implement the check method."""
        with pytest.raises(TypeError):
            # Attempt to instantiate without implementing check
            class IncompleteRule(CheckRule):
                name = "test.incomplete"
                description = "Missing check method"
                category = "test"
                severity = "error"

            IncompleteRule()  # type: ignore

    def test_concrete_rule_works(self):
        """A concrete rule with check method works correctly."""

        class PassingRule(CheckRule):
            name = "test.passing"
            description = "Always passes"
            category = "test"
            severity = "info"

            def check(self, project_path: Path) -> RuleResult:
                return RuleResult(
                    rule_name=self.name,
                    passed=True,
                    message="All good",
                )

        rule = PassingRule()
        result = rule.check(Path("/tmp/test"))
        assert result.passed is True
        assert result.rule_name == "test.passing"

    def test_rule_attributes(self):
        """Rule attributes are properly set."""

        class CustomRule(CheckRule):
            name = "files.readme"
            description = "README.md exists and has content"
            category = "files"
            severity = "error"

            def check(self, project_path: Path) -> RuleResult:
                return RuleResult(
                    rule_name=self.name,
                    passed=False,
                    message="Not found",
                )

        rule = CustomRule()
        assert rule.name == "files.readme"
        assert rule.description == "README.md exists and has content"
        assert rule.category == "files"
        assert rule.severity == "error"

    def test_multiple_rules_can_be_collected(self):
        """Multiple rules can be collected in a list."""

        class RuleA(CheckRule):
            name = "test.a"
            description = "Rule A"
            category = "test"
            severity = "error"

            def check(self, project_path: Path) -> RuleResult:
                return RuleResult(rule_name=self.name, passed=True, message="A OK")

        class RuleB(CheckRule):
            name = "test.b"
            description = "Rule B"
            category = "test"
            severity = "warning"

            def check(self, project_path: Path) -> RuleResult:
                return RuleResult(rule_name=self.name, passed=False, message="B failed")

        rules = [RuleA(), RuleB()]
        assert len(rules) == 2
        results = [r.check(Path("/")) for r in rules]
        assert results[0].passed is True
        assert results[1].passed is False
