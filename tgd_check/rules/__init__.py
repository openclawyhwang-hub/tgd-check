"""Rule base classes for tgd-check."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


@dataclass
class RuleResult:
    """Result of a single compliance check."""

    rule_name: str
    passed: bool
    message: str
    suggestion: str | None = None
    details: dict | None = None


class CheckRule(ABC):
    """Abstract base class for all check rules."""

    name: str = ""
    description: str = ""
    category: str = ""
    severity: str = "error"  # error, warning, info

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if cls.check is CheckRule.check:
            raise TypeError(
                f"Class {cls.__name__} must implement the 'check' abstract method"
            )

    @abstractmethod
    def check(self, project_path: Path) -> RuleResult:
        """Run the check and return result."""
        ...


__all__ = ["CheckRule", "RuleResult"]
