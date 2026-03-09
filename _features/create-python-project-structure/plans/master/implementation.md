# Implementation

## Order

1. pyproject.toml
2. .gitignore
3. src/__init__.py
4. tests/test_smoke.py
5. install.sh
6. install.bat

## Files to Create

### pyproject.toml

- [project] name, version, requires-python, dependencies
- [project.optional-dependencies] dev: ruff, pytest
- [tool.ruff] line-length, target-version
- [tool.ruff.lint] select rules
- [tool.pytest.ini_options] testpaths = ["tests"]

### .gitignore

- .venv/, __pycache__/, .ruff_cache/, .mypy_cache/, *.egg-info/
- .pyc, *.egg

### install.sh

1. cd to script dir
2. rm -rf .venv __pycache__ .ruff_cache .mypy_cache *.egg-info
3. find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null
4. uv venv
5. uv pip install -e ".[dev]"
6. uv run pytest tests/ -v

### install.bat

1. cd to script dir
2. rmdir /s /q .venv 2>nul
3. for /r %%d in (__pycache__) do rmdir /s /q "%%d" 2>nul
4. rmdir /s /q .ruff_cache 2>nul
5. rmdir /s /q .mypy_cache 2>nul
6. del /s /q *.egg-info 2>nul
7. uv venv
8. uv pip install -e ".[dev]"
9. uv run pytest tests/ -v
