# Inheritance Graph: Attribute Base Support

## Background

The inheritance detector only handled `ast.Name` bases (e.g. `class Foo(Base)`). It ignored `ast.Attribute` (e.g. `class Foo(mymodule.Base)`) and `ast.Call` (e.g. `class Foo(Generic[T])`). Many real codebases use qualified base names.

## This Task

Extend the inheritance detector to resolve and include `ast.Attribute` bases. Use full qualified strings for representation. Defer `ast.Call` handling.

## Testing Needed

- Unit test: Class with `ast.Attribute` base is included; base appears in graph with correct out-degree.
- Unit test: Mix of `ast.Name` and `ast.Attribute` bases; both contribute to graph.
- Unit test: `ast.Subscript` base (e.g. `Generic[T]`) does not crash detector.
- Regression: Existing tests (`hub_base`, `no_inheritance`, `nested`) pass.

## Approach Taken

- Added `_base_name(node: ast.expr) -> str | None` helper in `inheritance_graph.py`; resolves `ast.Name` and `ast.Attribute` to full dotted string; returns `None` for unsupported nodes
- Replaced inline `isinstance(base, ast.Name)` check with `_base_name(base)`; add edge when non-`None`
- Test fixtures: `attribute_bases/` with `mod.py`, `child.py`, `qualified.py`, `generic_base.py`
- Tests: `test_attribute_base_included`, `test_mixed_name_and_attribute`, `test_call_or_subscript_base_skipped`; all detector and reporter tests pass
