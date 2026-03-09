# Interfaces

## Script Contracts

### install.sh / install.bat

**Input:** None (run from project root)

**Output:** Exit 0 on success; non-zero on failure

**Side effects:**
- Removes .venv, __pycache__/, .ruff_cache/, .mypy_cache/, *.egg-info/
- Creates .venv
- Installs project with dev extras
- Runs pytest

## Test Contract

### test_smoke.py

- `test_passes()` – asserts True (placeholder to verify pytest runs)
