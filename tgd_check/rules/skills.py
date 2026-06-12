"""Skills directory checks."""

from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class SkillsDirectoryRule(CheckRule):
    """Check skills directory structure."""

    name = "skills.directory"
    description = "Skills directory has proper SKILL.md files"
    category = "skills"
    severity = "warning"

    def check(self, project_path: Path) -> RuleResult:
        skills_dir = project_path / "skills"

        if not skills_dir.exists() or not skills_dir.is_dir():
            return RuleResult(
                rule_name=self.name,
                passed=False,
                message="skills/ directory not found",
                suggestion="Create skills/ directory with at least one skill subdirectory containing SKILL.md",
            )

        # Find all SKILL.md files
        skill_files = list(skills_dir.rglob("SKILL.md"))

        if not skill_files:
            return RuleResult(
                rule_name=self.name,
                passed=False,
                message="skills/ directory exists but no SKILL.md files found",
                suggestion="Add skill subdirectories with SKILL.md files. E.g., skills/my-skill/SKILL.md",
                details={"subdirs": [str(p.relative_to(skills_dir)) for p in skills_dir.iterdir() if p.is_dir()]},
            )

        skill_names = [str(p.relative_to(skills_dir)) for p in skill_files]

        return RuleResult(
            rule_name=self.name,
            passed=True,
            message=f"Found {len(skill_files)} skill(s) in skills/ directory",
            details={"skill_count": len(skill_files), "skills": skill_names},
        )
