# SPEC: tgd-check

## Tech Stack
- **Language**: Python 3.10+
- **CLI Framework**: `argparse` (stdlib, zero dependencies)
- **YAML Config**: Optional `pyyaml` for custom rules (extras install)
- **Testing**: `pytest` + `pytest-cov`
- **Linting**: `ruff`
- **Packaging**: `setuptools` + `pyproject.toml`

## Architecture

```
tgd_check/
  __init__.py        # Version
  __main__.py        # python -m entrypoint
  cli.py             # CLI argument parsing & main
  engine.py          # Core validation engine
  rules/             # Individual check rules
    __init__.py
    base.py          # Base rule class
    files.py         # File existence checks
    agents.py        # AGENTS.md validation
    readme.py        # README.md quality
    skills.py        # Skills directory checks
    git.py           # Git health checks
  reporter.py        # Output formatting (table, JSON, markdown)
  config.py          # YAML config loader (.tgd-check.yaml)
```

## CLI Commands

```bash
# Basic usage
tgd-check /path/to/project

# Output formats
tgd-check /path/to/project --format json
tgd-check /path/to/project --format markdown

# Filter by category
tgd-check /path/to/project --include files,git
tgd-check /path/to/project --exclude readme

# Custom rules config
tgd-check /path/to/project --config /path/to/.tgd-check.yaml

# Verbose
tgd-check /path/to/project -v
```

## Key Components

### Rule Base Class
```python
class CheckRule(ABC):
    name: str          # "files.agents_md"
    description: str   # "AGENTS.md exists"
    category: str      # "files", "agents", "readme", etc.
    severity: str      # "error", "warning", "info"

    @abstractmethod
    def check(self, project_path: Path) -> RuleResult:
        """Run the check and return result."""
```

### RuleResult
```python
@dataclass
class RuleResult:
    rule_name: str
    passed: bool
    message: str
    suggestion: str | None = None
    details: dict | None = None
```

### Validation Engine
```python
class CheckEngine:
    rules: list[CheckRule]

    def run_all(self, project_path: Path) -> list[RuleResult]:
        """Run all applicable rules."""
    def run_category(self, category: str) -> list[RuleResult]:
        """Run rules in a specific category."""
    def score(self, results: list[RuleResult]) -> int:
        """Calculate compliance score 0-100."""
```

### Reporter
```python
class Reporter:
    def table(self, results: list[RuleResult], score: int) -> str:
        """Human-readable table output."""
    def json(self, results: list[RuleResult], score: int) -> str:
        """JSON output for CI integration."""
    def markdown(self, results: list[RuleResult], score: int) -> str:
        """Markdown output for docs."""
```

## Testing Strategy

| Layer | Tool | What |
|-------|------|------|
| Unit tests (rules) | pytest | Each rule tested in isolation with mock project structures |
| Unit tests (engine) | pytest | Engine scoring, filtering, error handling |
| Unit tests (reporter) | pytest | Output format correctness |
| Integration tests | pytest + tempdirs | Full `tgd-check` run on generated project structures |
| CLI tests | pytest (subprocess) | CLI flags, exit codes, help text |

## Exit Codes
- `0`: All checks passed (score ≥ 80)
- `1`: Passed with warnings (score 50-79)
- `2`: Failed (score < 50)

## Performance Goals
- Run on a typical project in < 500ms
- No external API calls (purely filesystem)
- Memory usage < 50MB
