"""Tests for the reporter (output formatting)."""

import json

from tgd_check.reporter import Reporter
from tgd_check.rules import RuleResult


def _sample_results():
    return [
        RuleResult(
            rule_name="files.required",
            passed=True,
            message="All 7 required files present",
        ),
        RuleResult(
            rule_name="agents.structure",
            passed=False,
            message="Missing sections",
            suggestion="Add Lifecycle Commands section",
        ),
        RuleResult(
            rule_name="readme.quality",
            passed=True,
            message="README has all sections",
        ),
    ]


class TestReporter:
    """Test the Reporter class."""

    def test_table_output_contains_results(self):
        """Table output includes pass/fail for each rule."""
        reporter = Reporter()
        output = reporter.table(_sample_results(), score=66)
        assert "files.required" in output
        assert "agents.structure" in output
        assert "readme.quality" in output
        assert "✅" in output or "✓" in output or "PASS" in output or "PASSED" in output
        assert "Score:" in output or "66" in output

    def test_table_shows_score(self):
        """Table output includes the score."""
        reporter = Reporter()
        output = reporter.table(_sample_results(), score=66)
        assert "66" in output

    def test_json_output_is_valid(self):
        """JSON output parses correctly."""
        reporter = Reporter()
        output = reporter.json(_sample_results(), score=66)
        data = json.loads(output)
        assert "results" in data
        assert "score" in data
        assert "summary" in data
        assert data["score"] == 66
        assert data["summary"]["total"] == 3
        assert data["summary"]["passed"] == 2
        assert data["summary"]["failed"] == 1

    def test_json_includes_exit_code(self):
        """JSON output includes exit code."""
        reporter = Reporter()
        data = json.loads(reporter.json(_sample_results(), score=66))
        assert "exit_code" in data

    def test_markdown_output(self):
        """Markdown output is valid markdown."""
        reporter = Reporter()
        output = reporter.markdown(_sample_results(), score=66)
        assert "## tgd-check Results" in output or "#" in output
        assert "|" in output  # table format
        assert "**Score**" in output or "Score" in output

    def test_empty_results(self):
        """Reporter handles empty results."""
        reporter = Reporter()
        output = reporter.table([], score=100)
        assert "100" in output or "Score" in output

    def test_json_empty_results(self):
        """JSON handles empty results."""
        reporter = Reporter()
        data = json.loads(reporter.json([], score=100))
        assert data["summary"]["total"] == 0

    def test_results_contain_suggestions_in_table(self):
        """Table includes suggestions for failed rules."""
        reporter = Reporter()
        output = reporter.table(_sample_results(), score=66)
        assert "Add Lifecycle Commands section" in output
