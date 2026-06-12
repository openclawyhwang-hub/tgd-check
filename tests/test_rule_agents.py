"""Tests for AGENTS.md validation rules."""

from pathlib import Path

from tgd_check.rules.agents import AgentsMdRule


def _make_agents_md(path: Path, content: str) -> Path:
    """Create an AGENTS.md with given content."""
    agents_path = path / "AGENTS.md"
    agents_path.write_text(content)
    return agents_path


class TestAgentsMdRule:
    """Test the AgentsMdRule."""

    def test_rule_attributes(self):
        """Rule has correct metadata."""
        rule = AgentsMdRule()
        assert rule.name == "agents.structure"
        assert rule.category == "agents"
        assert rule.severity == "error"

    def test_valid_agents_md(self, tmp_path: Path):
        """Passes when AGENTS.md has all required sections."""
        content = """# Project Name

## Overview

## Lifecycle Commands

## Human Roles & Sign-off Protocol

## Verification Iron Law

"""
        _make_agents_md(tmp_path, content)
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is True

    def test_missing_lifecycle_commands(self, tmp_path: Path):
        """Fails when Lifecycle Commands section is missing."""
        content = """# Project Name

## Overview

## Human Roles

"""
        _make_agents_md(tmp_path, content)
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is False
        assert "Lifecycle Commands" in result.message or "lifecycle" in result.message.lower()

    def test_missing_sign_off(self, tmp_path: Path):
        """Fails when Sign-off section is missing."""
        content = """# Project Name

## Lifecycle Commands

## Verification Iron Law

"""
        _make_agents_md(tmp_path, content)
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is False
        assert "Sign-off" in result.message or "sign" in result.message.lower()

    def test_missing_verification_iron_law(self, tmp_path: Path):
        """Fails when Verification Iron Law is missing."""
        content = """# Project Name

## Lifecycle Commands

## Human Roles & Sign-off Protocol

"""
        _make_agents_md(tmp_path, content)
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is False

    def test_no_agents_md(self, tmp_path: Path):
        """Fails with clear message when AGENTS.md doesn't exist."""
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is False
        assert "not found" in result.message.lower()

    def test_suggestions_are_actionable(self, tmp_path: Path):
        """Suggestions tell the user exactly what to add."""
        _make_agents_md(tmp_path, "# Project\n\n## Overview\n")
        result = AgentsMdRule().check(tmp_path)
        assert result.passed is False
        assert result.suggestion is not None
        assert len(result.suggestion) > 10
