# Task 03: Create src/__init__.py

## Background

Provide minimal package structure for editable install. pyproject.toml will reference src layout.

## This Task

- Create `src/` directory
- Create `src/__init__.py` (can be empty or with package docstring)

Ensure pyproject.toml has package dirs if needed (e.g. packages = ["src"] or similar for flat layout).

## Testing Needed

- `uv pip install -e .` installs without error
