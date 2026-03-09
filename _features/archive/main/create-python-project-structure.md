# Create Python Project Structure

## Background

The code-patterns repository needs a Python project scaffold for development. The project must use modern Python tooling (uv, ruff) and provide cross-platform install scripts that set up a clean environment and run tests.

## This Task

Create the structure for a Python project with:

- `pyproject.toml` with project metadata and dependencies
- Ruff for linting (configured in pyproject.toml)
- uv for installation and virtual environment management
- Install script for Windows (`.bat`) that:
  - Removes existing virtual environment and cache files
  - Creates new virtual environment with uv
  - Installs project in editable mode
  - Runs available pytest tests
- Install script for Linux/Mac (`.sh`) with same behaviour
- Basic passing pytest in `tests/` directory to verify setup

## Testing Needed

- Run install script (bat on Windows, sh on Linux/Mac)
- Verify virtual environment is created
- Verify project installs in editable mode
- Verify pytest runs and basic test passes
