# Architecture

## Layout

```
code-patterns/
├── pyproject.toml
├── install.sh
├── install.bat
├── .gitignore
├── src/
│   └── __init__.py
└── tests/
    └── test_smoke.py
```

## Components

| Component | Responsibility |
|-----------|----------------|
| pyproject.toml | Metadata, deps, ruff, pytest config |
| install.sh | Unix install workflow |
| install.bat | Windows install workflow |
| tests/test_smoke.py | Minimal pass test |

## Data Flow

1. User runs install script
2. Script removes .venv, caches, egg-info
3. uv creates .venv
4. uv installs project in editable mode
5. pytest runs tests
