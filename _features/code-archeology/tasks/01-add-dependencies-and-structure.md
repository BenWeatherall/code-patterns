# Task 01: Add Dependencies and Package Structure

## Background

Code archeology requires `networkx` for inheritance graphing. Detectors live in a `detectors/` subpackage. No prior tasks.

## This Task

1. Add `networkx` to `[project.dependencies]` in `pyproject.toml`
2. Create `src/code_patterns/detectors/` directory with `__init__.py`
3. Add `[project.scripts]` entry point: `code-patterns = code_patterns.cli:main` (or defer CLI to task 07; this task only adds networkx and structure)

**Simplified:** Add networkx to pyproject.toml; create `src/code_patterns/detectors/__init__.py` (can be empty initially).

## Testing Needed

- `uv pip install -e ".[dev]"` succeeds
- `import networkx` works in Python
- `from code_patterns.detectors import ...` (or package import) works after detectors exist
