# Snippet Clone Detection — Developer Guide

Token-based Winnowing fingerprinting for detecting repeated code snippets across `.py` files. Complements the boilerplate (Jaccard) detector, which operates at file level.

## Algorithm

**Winnowing** (Schleimer et al., SIGMOD 2003): tokenize code, build k-grams, hash each k-gram with a polynomial hash, and select a subset of hashes (fingerprints) via a sliding window. In each window of `w` consecutive hashes, select the **minimum hash**; on ties, select the **rightmost** occurrence. Two documents sharing fingerprints share logic, even if surrounding code differs.

**Guarantee:** Any shared substring of length ≥ `w + k − 1` tokens is detected.

## Tokenization

- **Library:** `pygments.lex()` with `PythonLexer()`
- **Output:** Normalized token sequence (keywords, names, operators preserved)
- **Normalization:** Strip leading/trailing whitespace; collapse runs of whitespace to a single space

## Parameters

| Parameter   | Default | Effect |
|------------|---------|--------|
| `k`        | 5       | K-gram size. Larger k → fewer, longer matches; smaller k → more, shorter matches. Typical: 5–10 for code. |
| `w`        | 4       | Window size. Affects fingerprint density (asymptotically 2/(w+1)). Typical: 4–5. |
| `min_overlap` | 1    | Minimum number of occurrences (across files) to report. Higher values filter out rare clones. |

## Interfaces

```python
def tokenize_python(source: str) -> list[str]: ...

def winnow(tokens: list[str], k: int, w: int) -> list[tuple[int, int, int]]:
    """Returns (hash, start_idx, end_idx) per fingerprint."""

def analyze_snippet_clones(
    directory: Path,
    k: int = 5,
    w: int = 4,
    min_overlap: int = 1,
    exclude_imports: bool = False,
    exclude_strings: bool = False,
) -> SnippetCloneResult: ...
```

## Models

- `SnippetClone`: `fingerprint_hash`, `files` (tuple of `(file, start_line, end_line)`), `snippet_preview`, `category` (IMPORT | STRING_LITERAL | TYPE_ANNOTATION | BEHAVIORAL)
- `SnippetCloneResult`: `clones` (tuple of `SnippetClone`)

## Classification and Filtering

Clones are classified by token-type distribution. Use `--exclude-imports` and `--exclude-strings` to filter low-value clones from the report.

## Extending

**Type-2 tolerance:** To detect clones that differ only in identifier names (e.g. `x = foo()` vs `y = bar()`), collapse identifier tokens to a placeholder during tokenization. Defer to a future iteration.

## References

- Schleimer, Wilkerson, Aiken: "Winnowing: Local Algorithms for Document Fingerprinting" (SIGMOD 2003)
