# Task 02: AST Structure Detector

## Background

Detect structural symmetry: classes with identical method-name shapes. Depends on task 01 (package structure).

## This Task

1. **TDD:** Create `tests/test_ast_structure.py` first:
   - Test: two classes with same methods `(run, undo)` in different files → detector returns them grouped
   - Test: class with no methods → excluded or empty
   - Use temp dir or fixtures with minimal `.py` content

2. Implement `src/code_patterns/detectors/ast_structure.py`:
   - `analyze_ast_structure(directory: Path) -> dict[tuple[str, ...], list[tuple[str, str]]]`
   - Walk `.py` files; parse with `ast.parse`; for each `ClassDef`, collect method names; group by `tuple(sorted(method_names))`
   - Return only patterns with `len(instances) > 1`

## Testing Needed

- Unit tests pass (black-box: validate returned structure)
- Ruff clean on new files
