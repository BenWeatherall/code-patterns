# Impacted Systems

## Scope

The code-patterns project is a minimal scaffold. Adding code archeology tools introduces the first real application logic.

## Existing Artifacts

| Path | Impact |
|------|--------|
| `src/code_patterns/__init__.py` | Extend to expose public API for detectors and reporter |
| `pyproject.toml` | Add `networkx` runtime dependency; no changes to ruff/pytest |
| `tests/` | Add unit tests per detector; integration test for reporter |
| `README.md` | Update usage section with CLI/reporting tool invocation |
| `CHANGELOG.md` | Add entry for new feature |

## Unchanged

- `.cursor/` – Rules and commands
- `install.sh` / `install.bat` – No changes; tests will run via existing pytest config
- `.gitignore` – No changes
- `_features/` – Feature tracking only

## Dependencies

- `development_practices.mdc`: TDD, models first, dependency injection, black-box testing
- `content_length.mdc`: All new modules ≤ 500 lines; split into submodules if needed
