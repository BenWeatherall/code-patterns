# Possible Solutions

## Package Manager

| Option | Pros | Cons |
|--------|------|------|
| **uv** | Fast, PEP 621, lockfile, venv support | Newer, requires install |
| pip | Universal, no extra install | Slower, no lockfile by default |
| poetry | Mature, lockfile | Heavier, different config model |

**Recommendation:** uv – aligns with environment rule and modern tooling.

## Linter

| Option | Pros | Cons |
|--------|------|------|
| **ruff** | Fast, all-in-one, PEP 8 | Newer |
| flake8 | Widely used | Multiple tools for formatting |
| pylint | Comprehensive | Slower, verbose |

**Recommendation:** ruff – matches environment rule and project standards.

## Test Runner

| Option | Pros | Cons |
|--------|------|------|
| **pytest** | De facto standard, plugins | Extra dependency |
| unittest | Stdlib | Less ergonomic |

**Recommendation:** pytest – user requirement and common choice.
