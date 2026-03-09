# Code Patterns

## Executive Summary

**Code Patterns** detects structural and repetitive patterns in a target project's source code and highlights them in markdown reports. The goal is to surface *shared idioms* so developers and AI agents can answer: *"How do the existing X work? What pattern should I follow?"*—instead of reading the entire codebase to discover conventions, the report makes patterns obvious and helps avoid "recreating the wheel."

Example: this project itself exhibits patterns (reporter → detectors → typed results → Jinja2 templates → report) that we aim to detect automatically. See [Project Goals](docs/project-goals.md) for the full rationale.

Includes detectors for AST structure, signature clustering, inheritance graph, boilerplate (Jaccard), and snippet clones (Winnowing). Uses uv for package management, ruff for linting, and pytest for testing.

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

# Generate code archeology report (pattern detection for AI agents)
uv run code-patterns report <path>
uv run code-patterns report src/ --output report.md

The target directory is walked recursively; all `.py` files in subdirectories are included.

# Run tests
uv run pytest tests/ -v

# Run linting
uv run ruff check .
```

## Further Reading

- [Project Goals](docs/project-goals.md) — Why we detect patterns and what we aim to surface
- [AI Context](docs/AI_CONTEXT/) — Context for agents extending or contributing to this project
