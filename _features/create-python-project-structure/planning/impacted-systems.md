# Impacted Systems

## Scope

Greenfield project setup. No existing Python code or structure to modify.

## Existing Artifacts

- `.cursor/` – Cursor rules and commands (unchanged)
- `.git/` – Version control (unchanged)
- `_features/` – Feature tracking (add feature file only)

## Dependencies

- Environment rule (`.cursor/rules/environment.mdc`) expects `install.sh`; we add `install.bat` for Windows parity.
- Development practices rule requires TDD; initial test is a placeholder pass.
