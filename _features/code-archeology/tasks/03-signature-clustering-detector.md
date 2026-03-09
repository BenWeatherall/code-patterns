# Task 03: Signature Clustering Detector

## Background

Find duck-typed plugins: functions with identical (name, args) across files. Depends on task 01.

## This Task

1. **TDD:** Create `tests/test_signature_clustering.py` first:
   - Test: two files with `def handle(request, response)` → grouped under same signature
   - Test: single file with unique signature → excluded from "multi-file" report (or include with count)
   - Use fixtures with minimal `.py` content

2. Implement `src/code_patterns/detectors/signature_clustering.py`:
   - `analyze_signatures(directory: Path) -> dict[tuple[str, tuple[str, ...]], list[str]]`
   - Walk `.py`; for each `FunctionDef`, extract `(name, tuple(a.arg for a in node.args.args))`; group across files
   - Return signatures appearing in more than one file (configurable if needed)

## Testing Needed

- Unit tests pass
- Ruff clean
