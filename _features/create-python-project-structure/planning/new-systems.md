# New Systems

## Project Root

| Artifact | Purpose |
|----------|---------|
| `pyproject.toml` | Project metadata, dependencies, ruff config |
| `install.bat` | Windows: clean env, uv venv, editable install, pytest |
| `install.sh` | Linux/Mac: same behaviour as install.bat |

## Source Layout

| Path | Purpose |
|------|---------|
| `src/` | Package root (empty or minimal `__init__.py`) |
| `tests/` | Pytest tests; initial `test_smoke.py` that passes |

## Virtual Environment

- `.venv/` – Created by uv, excluded from git via `.gitignore`

## Cache Cleanup

Scripts remove before creating venv:

- `.venv/` – Existing virtual environment
- `__pycache__/` – Python bytecode cache
- `.ruff_cache/` – Ruff cache
- `.mypy_cache/` – MyPy cache (if used)
- `*.egg-info/` – Editable install metadata
