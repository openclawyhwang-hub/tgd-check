"""Git repository health checks."""

import subprocess
from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class GitHealthRule(CheckRule):
    """Check git repository health."""

    name = "git.health"
    description = "Git repository is healthy with commits and .gitignore"
    category = "git"
    severity = "warning"

    def check(self, project_path: Path) -> RuleResult:
        git_dir = project_path / ".git"

        if not git_dir.exists():
            return RuleResult(
                rule_name=self.name,
                passed=False,
                message="Not a git repository (.git not found)",
                suggestion="Run 'git init' to initialize a repository, then make initial commit.",
            )

        # Check for commits
        has_commits = self._has_commits(project_path)
        has_gitignore = (project_path / ".gitignore").exists()

        issues = []
        if not has_commits:
            issues.append("no commits")
        if not has_gitignore:
            issues.append("no .gitignore")

        if not issues:
            return RuleResult(
                rule_name=self.name,
                passed=True,
                message="Git repository has commits and .gitignore",
                details={"has_commits": True, "has_gitignore": True},
            )

        if not has_commits and not has_gitignore:
            msg = "Git repo exists but has no commits and no .gitignore"
            suggestion = "Run 'git add . && git commit -m \"initial\"' and create a .gitignore file."
        elif not has_commits:
            msg = "Git repo exists but has no commits"
            suggestion = "Run 'git add . && git commit -m \"initial\"' to make the first commit."
        else:
            msg = "Git repo exists but has no .gitignore"
            suggestion = "Create a .gitignore file to exclude build artifacts and sensitive files."

        return RuleResult(
            rule_name=self.name,
            passed=False,
            message=msg,
            suggestion=suggestion,
            details={
                "has_commits": has_commits,
                "has_gitignore": has_gitignore,
            },
        )

    def _has_commits(self, repo_path: Path) -> bool:
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--verify", "HEAD"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=5,
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
