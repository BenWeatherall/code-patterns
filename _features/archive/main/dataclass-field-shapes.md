# Dataclass Field Shapes Detector

## Background

The AST structure detector finds classes with identical method-name shapes across files. It explicitly ignores classes that have no methods (`if methods:`). Dataclasses used as data containers—e.g. `@dataclass(frozen=True)` with only annotated fields—have no `FunctionDef` nodes and are therefore never reported. The gaps document (pattern-detection-gaps.md) identifies this as Gap 2: "Classes with identical field shapes (names, types), especially dataclasses." The project's own `models.py` contains multiple such dataclasses (AstInstance, AstPattern, AstStructureResult, etc.) that share the same structural pattern but are currently invisible to detectors.

## This Task

Extend the AST structure detector to include dataclass field shapes:

1. **Detect field-only classes** – Identify `ClassDef` nodes decorated with `@dataclass` whose body contains only `AnnAssign` (annotated assignment) nodes, no methods.
2. **Extract field shape** – For each such class, derive a canonical shape: `(field_name_1, field_name_2, ...)` sorted by name (matching the existing method-shape approach).
3. **Cluster and report** – Group classes by identical field shape; report patterns with more than one occurrence, analogous to method-shape patterns.
4. **Integrate with existing output** – Either extend `AstStructureResult` to include field-shape patterns (with a distinct label) or add a parallel section in the report so users can distinguish method-shape vs. field-shape findings.

## Testing Needed

- Unit tests: dataclass with only fields is detected; dataclass with methods is excluded (or handled per chosen design).
- Unit tests: two dataclasses in different files with identical field names produce a reported pattern.
- Unit tests: dataclass with different field order but same names produces same shape (sorting).
- Black-box: validate detector output structure; no new dependencies (stdlib `ast` only).

## Approach Taken

- Added `FieldPattern(shape, instances)` and extended `AstStructureResult` with `field_patterns`
- Implemented `_is_dataclass`, `_is_field_only`, `_field_shape` helpers in `ast_structure.py`
- Single traversal collects both method and field shapes; field-only dataclasses with >1 occurrence reported
- Report template: new "Dataclass Field Shapes" section with same instance format as method shapes
- Tests: two_files, order, with_methods, single fixtures; all detector and reporter tests pass
