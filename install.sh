#!/usr/bin/env bash
# Clean environment, create venv with uv, install in editable mode, run pytest.
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Removing existing virtual environment and caches..."
rm -rf .venv
rm -rf .ruff_cache .mypy_cache
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true

echo "Creating virtual environment with uv..."
uv venv

echo "Installing project in editable mode..."
uv pip install -e ".[dev]"

echo "Running pytest..."
uv run pytest tests/ -v
