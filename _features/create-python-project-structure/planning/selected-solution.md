# Selected Solution

## Tooling

- **uv** – Package manager and venv creation
- **ruff** – Linting and formatting
- **pytest** – Test runner

## pyproject.toml

- PEP 621 metadata
- `[project.optional-dependencies]` for dev (ruff, pytest)
- `[tool.ruff]` configuration
- `[tool.pytest.ini_options]` – `testpaths = ["tests"]`

## Install Scripts

### install.sh (Linux/Mac)

1. Remove `.venv`, `__pycache__`, `.ruff_cache`, `.mypy_cache`, `*.egg-info`
2. `uv venv`
3. `uv pip install -e ".[dev]"` (or equivalent)
4. `uv run pytest tests/ -v`

### install.bat (Windows)

Same steps using Windows commands (`rmdir /s /q`, `del /s /q` for caches).

## Initial Test

`tests/test_smoke.py` – single `def test_passes()` that asserts `True`.
