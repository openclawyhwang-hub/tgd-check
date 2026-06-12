"""File existence checks."""

from pathlib import Path

from tgd_check.rules import CheckRule, RuleResult


class RequiredFilesRule(CheckRule):
    """Check that all required tGD files exist."""

    name = "files.required"
    description = "Required tGD files exist"
    category = "files"
    severity = "error"

    REQUIRED_FILES = [
        "AGENTS.md",
        "PRD.md",
        "SPEC.md",
        "TASKS.md",
        "README.md",
        "REVIEW.md",
        "TEST-REPORT.md",
    ]

    def check(self, project_path: Path) -> RuleResult:
        missing = []
        present = []
        for fname in self.REQUIRED_FILES:
            if (project_path / fname).exists():
                present.append(fname)
            else:
                missing.append(fname)

        if not missing:
            return RuleResult(
                rule_name=self.name,
                passed=True,
                message=f"All {len(present)} required files present",
                details={"present": present, "present_count": len(present)},
            )

        return RuleResult(
            rule_name=self.name,
            passed=False,
            message=f"Missing {len(missing)}/{len(self.REQUIRED_FILES)} required files: {', '.join(missing)}",
            suggestion=f"Create these files: {', '.join(missing)}. See tGD docs for templates.",
            details={
                "present": present,
                "missing": missing,
                "present_count": len(present),
                "missing_count": len(missing),
            },
        )
