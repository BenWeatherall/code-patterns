# Task 01: Create pyproject.toml

## Background

Project requires PEP 621 configuration for uv, ruff, and pytest. No prior tasks.

## This Task

Create `pyproject.toml` at project root with:

- [project] name, version, requires-python = ">=3.12"
- [project.optional-dependencies] dev: ruff, pytest
- [build-system] setuptools or hatch (minimal)
- [tool.ruff] line-length = 88, target-version = "py312"
- [tool.ruff.lint] select = ["E", "F", "I"]
- [tool.pytest.ini_options] testpaths = ["tests"]

## Testing Needed

- `uv pip install -e ".[dev]"` succeeds
- `uv run ruff check .` runs
- `uv run pytest tests/` runs (after test file exists)
