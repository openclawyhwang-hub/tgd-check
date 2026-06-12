"""AGENTS.md validation rules."""

from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class AgentsMdRule(CheckRule):
    """Validate AGENTS.md structure."""

    name = "agents.structure"
    description = "AGENTS.md contains required sections"
    category = "agents"
    severity = "error"

    REQUIRED_SECTIONS = [
        "Lifecycle Commands",
        "Sign-off",
        "Verification Iron Law",
    ]

    def check(self, project_path: Path) -> RuleResult:
        agents_path = project_path / "AGENTS.md"

        if not agents_path.exists():
            return RuleResult(
                rule_name=self.name,
                passed=False,
                message="AGENTS.md not found",
                suggestion="Create AGENTS.md with tGD lifecycle commands, sign-off protocol, and verification iron law.",
            )

        content = agents_path.read_text()
        missing_sections = []
        found_sections = []

        for section in self.REQUIRED_SECTIONS:
            if section.lower() in content.lower():
                found_sections.append(section)
            else:
                missing_sections.append(section)

        if not missing_sections:
            return RuleResult(
                rule_name=self.name,
                passed=True,
                message="AGENTS.md contains all required sections",
                details={"sections_found": found_sections},
            )

        missing_str = ", ".join(missing_sections)
        suggestion = (
            f"Add these sections to AGENTS.md: {missing_str}. "
            "Each section is critical for AI agent guidance."
        )

        return RuleResult(
            rule_name=self.name,
            passed=False,
            message=f"AGENTS.md is missing sections: {missing_str}",
            suggestion=suggestion,
            details={
                "sections_found": found_sections,
                "sections_missing": missing_sections,
            },
        )
