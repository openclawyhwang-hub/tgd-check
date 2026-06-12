"""README.md quality checks."""

from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class ReadmeQualityRule(CheckRule):
    """Check README.md quality and completeness."""

    name = "readme.quality"
    description = "README.md has key sections"
    category = "readme"
    severity = "warning"

    REQUIRED_PATTERNS = [
        ("Installation", ["install", "pip install", "npm install", "brew install", "cargo install"]),
        ("Usage", ["usage", "example", "quick start", "getting started"]),
        ("License", ["license", "mit", "apache", "gpl"]),
    ]

    def check(self, project_path: Path) -> RuleResult:
        readme_path = project_path / "README.md"

        if not readme_path.exists():
            return RuleResult(
                rule_name=self.name,
                passed=False,
                message="README.md not found",
                suggestion="Create a README.md with at minimum: project name, installation, usage, and license.",
            )

        content = readme_path.read_text().lower()
        missing_sections = []
        found_sections = []

        for section_name, patterns in self.REQUIRED_PATTERNS:
            found = any(p in content for p in patterns)
            if found:
                found_sections.append(section_name)
            else:
                missing_sections.append(section_name)

        if not missing_sections:
            return RuleResult(
                rule_name=self.name,
                passed=True,
                message="README.md has installation, usage, and license sections",
                details={"sections_found": found_sections},
            )

        return RuleResult(
            rule_name=self.name,
            passed=False,
            message=f"README.md is missing sections: {', '.join(missing_sections)}",
            suggestion="Add sections for: " + ", ".join(missing_sections),
            details={
                "sections_found": found_sections,
                "sections_missing": missing_sections,
            },
        )
