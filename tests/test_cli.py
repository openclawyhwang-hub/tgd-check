"""Tests for the CLI entry point."""

import subprocess
import sys
from pathlib import Path

import pytest


class TestCli:
    """Test the CLI interface."""

    def test_help_flag(self):
        """--help prints usage information."""
        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", "--help"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "usage" in result.stdout.lower() or "usage" in result.stderr.lower()
        assert "tgd-check" in result.stdout.lower() or "tgd-check" in result.stderr.lower()

    def test_version_flag(self):
        """--version prints version."""
        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", "--version"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "1.0.0" in result.stdout

    def test_check_nonexistent_path(self):
        """Check on nonexistent path returns error."""
        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", "/tmp/nonexistent-path-12345"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 2

    def test_check_valid_project(self, tmp_path: Path):
        """Check on a valid project returns exit code 0 or runs successfully."""
        # Create a minimal valid project
        (tmp_path / "AGENTS.md").write_text("# Test\n## Lifecycle Commands\n## Sign-off\n## Verification Iron Law\n")
        (tmp_path / "PRD.md").write_text("# PRD")
        (tmp_path / "SPEC.md").write_text("# SPEC")
        (tmp_path / "TASKS.md").write_text("# Tasks")
        (tmp_path / "README.md").write_text("# Test\n## Installation\n## Usage\n## License\n")
        (tmp_path / "REVIEW.md").write_text("# Review")
        (tmp_path / "TEST-REPORT.md").write_text("# Test Report")
        (tmp_path / ".gitignore").write_text("*.pyc")
        subprocess.run(["git", "init"], cwd=tmp_path, capture_output=True)
        subprocess.run(["git", "config", "user.email", "t@t.com"], cwd=tmp_path, capture_output=True)
        subprocess.run(["git", "config", "user.name", "T"], cwd=tmp_path, capture_output=True)
        (tmp_path / "init.txt").write_text("init")
        subprocess.run(["git", "add", "."], cwd=tmp_path, capture_output=True)
        subprocess.run(["git", "commit", "-m", "init"], cwd=tmp_path, capture_output=True)

        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", str(tmp_path)],
            capture_output=True,
            text=True,
        )
        # Should either pass (score >= 80) or print results
        assert result.returncode in (0, 1, 2)
        assert "tgd-check Results" in result.stdout or "Score" in result.stdout

    def test_json_format(self, tmp_path: Path):
        """--format json outputs valid JSON."""
        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", str(tmp_path), "--format", "json"],
            capture_output=True,
            text=True,
        )
        assert result.returncode in (0, 1, 2)
        import json
        data = json.loads(result.stdout)
        assert "score" in data
        assert "results" in data

    def test_markdown_format(self, tmp_path: Path):
        """--format markdown outputs markdown."""
        result = subprocess.run(
            [sys.executable, "-m", "tgd_check", str(tmp_path), "--format", "markdown"],
            capture_output=True,
            text=True,
        )
        assert result.returncode in (0, 1, 2)
        assert "tgd-check Results" in result.stdout or "|" in result.stdout

    def test_cli_entrypoint_via_console_script(self):
        """The tgd-check console script is installed."""
        result = subprocess.run(
            ["tgd-check", "--help"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
