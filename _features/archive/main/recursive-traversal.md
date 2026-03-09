# Recursive Directory Traversal

## Background

The code-patterns report tool analyzes Python files in a target directory. Detectors currently use `Path.rglob("*.py")`, which recursively traverses subdirectories. The behavior is not documented, and no tests verify traversal of nested folders.

## This Task

Ensure recursive directory traversal is explicit, documented, and tested:

1. **Verify implementation** – Confirm all detectors traverse subdirectories (rglob or equivalent)
2. **Add tests** – Unit tests with nested directory layouts to prove recursive behavior
3. **Document** – README and docstrings state that the target directory is walked recursively

## Testing Needed

- Unit tests per detector using nested layouts (e.g. `subdir/nested/module.py`)
- Integration test for reporter with nested structure
- Assert that files in subdirectories are included in report output
