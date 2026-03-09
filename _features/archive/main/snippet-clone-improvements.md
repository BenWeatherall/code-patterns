# Snippet Clone Improvements: Classification and Actionable Reporting

## Background

The snippet clone detector reported ~50 fingerprint groups mixing low-value clones (import boilerplate, string literals, type annotations) with actionable behavioral clones. Project goals require surfacing *shared idioms* so developers answer "How do the existing X work?"—the report did not distinguish noise from patterns worth following.

## Approach Taken

- **Tokenizer:** Extended `_tokenize_with_positions` to return 4-tuples `(value, start_char, end_char, token_type)`; `tokenize_python` unchanged (hashing preserved).
- **Classifier:** `_classify_clone(positioned, start_idx, end_idx)` assigns `IMPORT`, `STRING_LITERAL`, `TYPE_ANNOTATION`, or `BEHAVIORAL` from token-type distribution.
- **Model:** Added `category: str` to `SnippetClone`.
- **Detector:** `analyze_snippet_clones` now accepts `exclude_imports` and `exclude_strings`; classifies each clone and filters before building result.
- **Reporter:** `generate_report` accepts `exclude_imports`, `exclude_strings`; passes to snippet clone detector via `_default_detectors()`.
- **CLI:** `--exclude-imports`, `--exclude-strings` flags on `report` subparser.
- **Template:** Groups clones by category; render order BEHAVIORAL, IMPORT, STRING_LITERAL, TYPE_ANNOTATION; per-clone header includes `[category]`.

## Tests Covered

- Models: SnippetClone round-trip with category IMPORT, BEHAVIORAL
- Tokenizer: 4-tuples with token type; tokenize_python unchanged; same fingerprints
- Classifier: STRING_LITERAL, IMPORT, BEHAVIORAL, TYPE_ANNOTATION, ambiguous fallback
- Detector: category in valid set; exclude_imports/exclude_strings filter; count reduction
- Reporter: exclude flags passed; template includes category; groups by category
- CLI: help shows flags; exclude_imports and exclude_strings filter output
