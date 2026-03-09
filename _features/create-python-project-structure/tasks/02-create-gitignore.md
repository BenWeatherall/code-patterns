# Task 02: Create .gitignore

## Background

Exclude virtual environment and cache artifacts from version control.

## This Task

Create `.gitignore` with:

- .venv/
- __pycache__/
- .ruff_cache/
- .mypy_cache/
- *.egg-info/
- *.egg
- .pyc

## Testing Needed

- git status does not show .venv or __pycache__ after install
