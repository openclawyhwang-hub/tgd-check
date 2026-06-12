"""Output formatting for tgd-check results."""

import json

from tgd_check.rules import RuleResult


class Reporter:
    """Formats check results for different output targets."""

    def table(self, results: list[RuleResult], score: int) -> str:
        """Human-readable table output."""
        lines = []
        lines.append("tgd-check Results")
        lines.append("=" * 60)
        lines.append("")

        if not results:
            lines.append("No rules configured.")
            lines.append(f"\nScore: {score}/100")
            return "\n".join(lines)

        # Header
        lines.append(f"{'Rule':<30} {'Status':<10} {'Message'}")
        lines.append("-" * 60)

        passed = 0
        for r in results:
            status = "✅ PASS" if r.passed else "❌ FAIL"
            if r.passed:
                passed += 1
            lines.append(f"{r.rule_name:<30} {status:<10} {r.message}")

        lines.append("-" * 60)
        lines.append(f"\nScore: {score}/100  ({passed}/{len(results)} passed)")

        # Suggestions for failures
        failed = [r for r in results if not r.passed and r.suggestion]
        if failed:
            lines.append("\nSuggestions:")
            for r in failed:
                lines.append(f"  • {r.rule_name}: {r.suggestion}")

        # Exit code info
        if score >= 80:
            lines.append("\nStatus: ✅ PASSED")
        elif score >= 50:
            lines.append("\nStatus: ⚠️  WARNINGS (exit code 1)")
        else:
            lines.append("\nStatus: ❌ FAILED (exit code 2)")

        return "\n".join(lines)

    def json(self, results: list[RuleResult], score: int) -> str:
        """JSON output for CI integration."""
        passed_count = sum(1 for r in results if r.passed)
        failed_count = sum(1 for r in results if not r.passed)

        data = {
            "score": score,
            "exit_code": 0 if score >= 80 else (1 if score >= 50 else 2),
            "summary": {
                "total": len(results),
                "passed": passed_count,
                "failed": failed_count,
            },
            "results": [
                {
                    "rule": r.rule_name,
                    "passed": r.passed,
                    "message": r.message,
                    "suggestion": r.suggestion,
                    "details": r.details,
                }
                for r in results
            ],
        }
        return json.dumps(data, indent=2)

    def markdown(self, results: list[RuleResult], score: int) -> str:
        """Markdown output for docs."""
        lines = []
        lines.append("## tgd-check Results")
        lines.append("")
        lines.append(f"**Score:** {score}/100")
        lines.append("")

        if not results:
            lines.append("_No rules configured._")
            return "\n".join(lines)

        lines.append("| Rule | Status | Message |")
        lines.append("|------|--------|---------|")

        for r in results:
            status = "✅" if r.passed else "❌"
            lines.append(f"| {r.rule_name} | {status} | {r.message} |")

        failed = [r for r in results if not r.passed and r.suggestion]
        if failed:
            lines.append("\n### Suggestions")
            for r in failed:
                lines.append(f"- **{r.rule_name}**: {r.suggestion}")

        return "\n".join(lines)
