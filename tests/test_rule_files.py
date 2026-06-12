"""Tests for file existence rules."""

from pathlib import Path

import pytest

from tgd_check.rules import CheckRule, RuleResult
from tgd_check.rules.files import RequiredFilesRule


class TestRequiredFilesRule:
    """Test the RequiredFilesRule."""

    def test_rule_attributes(self):
        """Rule has correct metadata."""
        rule = RequiredFilesRule()
        assert rule.name == "files.required"
        assert rule.category == "files"
        assert rule.severity == "error"

    def test_all_files_present(self, tmp_path: Path):
        """Passes when all required files exist."""
        for fname in RequiredFilesRule.REQUIRED_FILES:
            (tmp_path / fname).touch()

        result = RequiredFilesRule().check(tmp_path)
        assert result.passed is True

    def test_missing_files(self, tmp_path: Path):
        """Fails when files are missing and lists them."""
        result = RequiredFilesRule().check(tmp_path)
        assert result.passed is False
        assert "Missing" in result.message
        assert "AGENTS.md" in result.message
        assert result.suggestion is not None

    def test_partial_files_present(self, tmp_path: Path):
        """Fails when only some files exist."""
        (tmp_path / "AGENTS.md").touch()
        (tmp_path / "README.md").touch()

        result = RequiredFilesRule().check(tmp_path)
        assert result.passed is False
        assert result.details is not None
        assert "missing_count" in result.details
        assert result.details["missing_count"] > 0

    def test_empty_directory_has_zero_score_contribution(self, tmp_path: Path):
        """Empty dir contributes 0 to score."""
        rule = RequiredFilesRule()
        result = rule.check(tmp_path)
        assert result.passed is False
        assert result.details is not None
        assert result.details["missing_count"] == len(RequiredFilesRule.REQUIRED_FILES)
