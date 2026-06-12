"""Tests for README, Skills, and Git rules."""

from pathlib import Path

from tgd_check.rules.readme import ReadmeQualityRule
from tgd_check.rules.skills import SkillsDirectoryRule
from tgd_check.rules.git import GitHealthRule


class TestReadmeQualityRule:
    """Test the ReadmeQualityRule."""

    def test_rule_attributes(self):
        """Rule has correct metadata."""
        rule = ReadmeQualityRule()
        assert rule.name == "readme.quality"
        assert rule.category == "readme"
        assert rule.severity == "warning"

    def test_good_readme(self, tmp_path: Path):
        """Passes when README has installation, usage, and license."""
        readme = tmp_path / "README.md"
        readme.write_text("""# My Project

## Installation

```bash
pip install my-project
```

## Usage

```bash
my-project --help
```

## License

MIT
""")
        result = ReadmeQualityRule().check(tmp_path)
        assert result.passed is True

    def test_bad_readme(self, tmp_path: Path):
        """Fails when README is missing key sections."""
        readme = tmp_path / "README.md"
        readme.write_text("# My Project\n\nMinimal content.\n")
        result = ReadmeQualityRule().check(tmp_path)
        assert result.passed is False

    def test_missing_readme(self, tmp_path: Path):
        """Fails when README doesn't exist."""
        result = ReadmeQualityRule().check(tmp_path)
        assert result.passed is False
        assert "not found" in result.message.lower()


class TestSkillsDirectoryRule:
    """Test the SkillsDirectoryRule."""

    def test_rule_attributes(self):
        """Rule has correct metadata."""
        rule = SkillsDirectoryRule()
        assert rule.name == "skills.directory"
        assert rule.category == "skills"

    def test_skills_dir_with_skill(self, tmp_path: Path):
        """Passes when skills dir has at least one SKILL.md."""
        skills_dir = tmp_path / "skills" / "hello-world"
        skills_dir.mkdir(parents=True)
        (skills_dir / "SKILL.md").write_text("---\nname: hello-world\n---")
        result = SkillsDirectoryRule().check(tmp_path)
        assert result.passed is True

    def test_empty_skills_dir(self, tmp_path: Path):
        """Fails when skills dir is missing or empty."""
        result = SkillsDirectoryRule().check(tmp_path)
        assert result.passed is False

    def test_skills_dir_without_skill_md(self, tmp_path: Path):
        """Fails when skills dir has subdirs but no SKILL.md files."""
        skills_dir = tmp_path / "skills" / "something"
        skills_dir.mkdir(parents=True)
        (skills_dir / "notes.txt").write_text("hello")
        result = SkillsDirectoryRule().check(tmp_path)
        assert result.passed is False


class TestGitHealthRule:
    """Test the GitHealthRule."""

    def test_rule_attributes(self):
        """Rule has correct metadata."""
        rule = GitHealthRule()
        assert rule.name == "git.health"
        assert rule.category == "git"

    def test_good_git_repo(self, tmp_path: Path):
        """Passes when git repo exists with commits and .gitignore."""
        from subprocess import run, PIPE
        run(["git", "init"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "config", "user.email", "test@test.com"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "config", "user.name", "Test"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        (tmp_path / ".gitignore").write_text("*.pyc\n")
        (tmp_path / "test.txt").write_text("hello")
        run(["git", "add", "."], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "commit", "-m", "init"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        result = GitHealthRule().check(tmp_path)
        assert result.passed is True

    def test_no_git_repo(self, tmp_path: Path):
        """Fails when no .git directory exists."""
        result = GitHealthRule().check(tmp_path)
        assert result.passed is False

    def test_git_without_commits(self, tmp_path: Path):
        """Fails when git repo exists but has no commits."""
        from subprocess import run, PIPE
        run(["git", "init"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        result = GitHealthRule().check(tmp_path)
        assert result.passed is False

    def test_git_without_gitignore(self, tmp_path: Path):
        """Warns when git repo has no .gitignore."""
        from subprocess import run, PIPE
        run(["git", "init"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "config", "user.email", "test@test.com"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "config", "user.name", "Test"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        (tmp_path / "test.txt").write_text("hello")
        run(["git", "add", "."], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        run(["git", "commit", "-m", "init"], cwd=tmp_path, stdout=PIPE, stderr=PIPE)
        result = GitHealthRule().check(tmp_path)
        assert result.passed is False
