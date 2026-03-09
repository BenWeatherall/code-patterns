# Task 06: Reporter

## Background

Combine all detector results into a single markdown report. Depends on tasks 02–05 (all detectors).

## This Task

1. **TDD:** Create `tests/test_reporter.py` first:
   - Test: mock detectors return known data → reporter output contains expected sections (AST, Signatures, Inheritance, Boilerplate)
   - Test: run real detectors on `tests/` or `src/` → no crash, valid markdown
   - Validate markdown structure (headings, lists/tables)

2. Implement `src/code_patterns/reporter.py`:
   - `generate_report(target: Path, detectors: Sequence[Callable] | None = None) -> str`
   - If `detectors` is None, use default list: [ast_structure, signature_clustering, inheritance_graph, boilerplate]
   - Format each detector's result into a markdown section
   - Return concatenated markdown string

## Testing Needed

- Integration test with mock detectors
- Smoke test with real detectors on project
- Ruff clean
