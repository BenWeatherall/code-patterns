# AI Context — Quick Reference

## Commands

```bash
# Generate pattern detection report
uv run code-patterns report <path>
uv run code-patterns report src/ --output report.md

# Tests
uv run pytest tests/ -v

# Linting
uv run ruff check .
uv run mypy src/
```

## Key Paths

| Path | Purpose |
|------|---------|
| `src/code_patterns/` | Main package |
| `src/code_patterns/detectors/` | Detector modules (`analyze_*`) |
| `src/code_patterns/templates/` | Jinja2 report templates |
| `src/code_patterns/models.py` | Result dataclasses |
| `src/code_patterns/reporter.py` | Reporter, `DEFAULT_DETECTORS`, `FORMATTERS` |
| `tests/` | Pytest tests |
| `docs/` | Documentation |
| `_features/` | Feature pipeline (planning, tasks) |

## Adding a New Detector

1. Create `src/code_patterns/detectors/<name>.py` with `analyze_<name>(directory: Path) -> <Name>Result`.
2. Add result model to `models.py`.
3. Register in `detectors/__init__.py`.
4. Add to `DEFAULT_DETECTORS` and `FORMATTERS` in `reporter.py`.
5. Create `templates/report_<name>.jinja2`.
6. Add tests in `tests/`.

## Project Goal

Detect patterns in target codebases so developers and agents can avoid "recreating the wheel" when extending. See [Project Goals](../project-goals.md).
