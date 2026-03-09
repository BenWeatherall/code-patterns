# Task 06: Create install.bat

## Background

Windows install script. Same behaviour as install.sh.

## This Task

Create `install.bat` that:

1. cd to script directory
2. Remove .venv, __pycache__, .ruff_cache, .mypy_cache, *.egg-info
3. uv venv
4. uv pip install -e ".[dev]"
5. uv run pytest tests/ -v

Use rmdir /s /q and del for cleanup. Suppress errors with 2>nul.

## Testing Needed

- Run install.bat on Windows; exit 0, pytest passes
