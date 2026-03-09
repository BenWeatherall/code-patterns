# Snippet Clone Detection

## Background

The boilerplate detector uses file-level Jaccard similarity (≥0.7). Short repeated idioms—e.g. `rel_path = path.relative_to(directory)` and `file_name = str(rel_path).replace("\\", "/")`—appear in multiple detectors but do not trigger file-level similarity. **Gap 6:** Small repeated code snippets across files (below file-level similarity).

## Approach Taken

- **Tokenization:** Pygments `PythonLexer`; normalize whitespace (strip, collapse runs to single space)
- **Winnowing:** Custom implementation (Schleimer et al., SIGMOD 2003): k-grams, polynomial hash (base 31, mod 2^61-1), min-hash selection per window (rightmost on ties)
- **Models:** `SnippetClone` (fingerprint_hash, files, snippet_preview), `SnippetCloneResult` (clones)
- **Detector:** `analyze_snippet_clones(directory, k=5, w=4, min_overlap=1)`; index fingerprint → (file, start_line, end_line); report clones with ≥2 distinct files
- **Integration:** Added to `DEFAULT_DETECTORS` and `FORMATTERS`; `report_snippet_clones.jinja2` template
- **Dependencies:** `pygments>=2.19`

## Tests Covered

- Tokenizer: keywords preserved, whitespace normalized, empty returns empty, operators preserved
- Winnow: shared substring produces common fingerprint, no overlap yields disjoint sets, short sequence returns empty, deterministic
- Detector: identical_snippet fixture → ≥1 clone with 2 files; no_overlap → empty; nested → subdir path included; min_overlap filter
- Regression: all 39 tests pass including reporter with default detectors
