# Task 05: Create install.sh

## Background

Linux/Mac install script. Depends on pyproject.toml existing.

## This Task

Create `install.sh` that:

1. cd to script directory
2. Remove .venv, __pycache__, .ruff_cache, .mypy_cache, *.egg-info
3. uv venv
4. uv pip install -e ".[dev]"
5. uv run pytest tests/ -v

Use `set -e` for fail-fast. Handle cache cleanup with find or rm -rf.

## Testing Needed

- Run ./install.sh on Linux/Mac; exit 0, pytest passes
