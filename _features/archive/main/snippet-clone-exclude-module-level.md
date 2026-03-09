# Snippet Clone: Exclude Module-Level Matches

## Background

The snippet clone report resolved occurrences to function/class scope and aggregated behavioural groups, but still included clones occurring only at module level (outside any function or class). These matches (imports, constants, top-level assignments) add no behavioural value.

## Approach Taken

- **Detector:** Added `exclude_module_level: bool = True` to `analyze_snippet_clones`. After building occurrences, skip clones where all occurrences have `(class_name, function_name) == (None, None)`.
- **Reporter:** Added `exclude_module_level` to `generate_report` and `_default_detectors`; pass-through to detector.
- **CLI:** Added `--no-exclude-module-level` to opt out of the filter (default remains exclude on).

## Tests Covered

- Detector: module-level-only clones excluded when `exclude_module_level=True`; included when `exclude_module_level=False`; mixed-scope clones included
- CLI: help shows `--no-exclude-module-level`; report with flag exits 0
- Regression: scope_fixture and behavioural groups unchanged
