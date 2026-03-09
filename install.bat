@echo off
REM Clean environment, create venv with uv, install in editable mode, run pytest.
setlocal

cd /d "%~dp0"

echo Removing existing virtual environment and caches...
if exist .venv rmdir /s /q .venv
if exist .ruff_cache rmdir /s /q .ruff_cache
if exist .mypy_cache rmdir /s /q .mypy_cache

for /d /r . %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d" 2>nul
for /d /r . %%d in (*.egg-info) do @if exist "%%d" rmdir /s /q "%%d" 2>nul

echo Creating virtual environment with uv...
uv venv

echo Installing project in editable mode...
uv pip install -e ".[dev]"

echo Running pytest...
uv run pytest tests/ -v
