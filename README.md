# Code Patterns

## Executive Summary

Code patterns and project templates for Python development. Uses uv for package management, ruff for linting, and pytest for testing.

## Installation

### Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (`pip install uv` or see uv docs)

### Setup

**Windows:**

```bat
install.bat
```

**Linux / macOS:**

```bash
./install.sh
```

The script removes any existing virtual environment and cache files, creates a new `.venv` with uv, installs the project in editable mode with dev dependencies, and runs pytest.

## Usage

After installation:

```bash
# Activate virtual environment (optional when using uv run)
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate

# Run tests
uv run pytest tests/ -v

# Run linting
uv run ruff check .
```
