# Snippet Clone Detection: Improving Logic and Reporting

Research on improving the snippet clone detector to distinguish meaningful patterns from noise (string literals, imports, boilerplate) and to produce actionable reports. Based on review of the current report, Winnowing literature, and code clone detection research.

**Alignment with project goals:** Code Patterns exists to make patterns obvious so developers and AI agents avoid "recreating the wheel." Project goals explicitly call out *surfacing repeated patterns*—snippet clone detection should highlight shared idioms (e.g. path normalization, file traversal) so developers and agents are informed of existing conventions. The current report mixes noise with actionable clones; this research addresses that gap so the report surfaces behavioral patterns directly.

**Intended outcome:** The report should answer the project's core question—*"How do the existing X work? What pattern should I follow?"*—by surfacing behavioral clones (shared idioms, control flow, error handling) while filtering or classifying low-value noise (imports, string literals). Developers and agents can then focus on actionable patterns when extending a codebase.

## 1. Current State Analysis

### 1.1 Report Review

The generated report (`report.md`) shows ~50 fingerprint groups. Many fall into categories that are hard to act on:

| Category | Example | Files | Actionability |
|----------|---------|-------|---------------|
| **Import boilerplate** | `from pathlib import Path from` | 8 files | Low: standard import; consider shared package |
| **String literal** | `encoding = " utf-8 "` | 6 files | Low: literal duplicate; trivial to fix |
| **Type annotation** | `str , . . .`, `[ tuple [ str ,` | 4–8 files | Medium: shared typing patterns |
| **Import structure** | `code_patterns . detectors import (` | 2 files | Low: structural duplication |
| **Behavioral similarity** | `try : tree = ast . parse ( path . read_text (` | 3–4 detectors | High: real logic duplication; pattern worth surfacing |

The report is **purely line-based**: each clone shows `(file, start_line, end_line)` and a short preview. There is no way to tell from the output whether a match is:

- A duplicate string literal
- Import boilerplate (suggesting a shared package)
- Actual behavioral similarity (pattern worth surfacing)

### 1.2 Implementation Summary

- **Algorithm:** Winnowing (Schleimer et al., SIGMOD 2003)
- **Tokenization:** Pygments `PythonLexer`; whitespace normalized
- **Parameters:** `k=5`, `w=4`, `min_overlap=1`
- **Output:** Fingerprint hash → list of `(file, start_line, end_line)` + preview

The tokenizer receives token types from Pygments but **discards them**; only normalized values are used for hashing. This is why string literals, imports, and structural code are indistinguishable in the report.

---

## 2. Winnowing and Pattern Detection

### 2.1 Winnowing Fundamentals

**Source:** Schleimer, Wilkerson, Aiken — "Winnowing: Local Algorithms for Document Fingerprinting" (SIGMOD 2003).

- **K-grams:** Contiguous substrings of length `k` (here: token sequences).
- **Hashing:** Polynomial hash over k-grams; collision probability negligible with good hash.
- **Selection:** In each window of `w` consecutive k-gram hashes, select the **minimum hash**; on ties, **rightmost**.
- **Guarantee:** Any shared substring of length ≥ `w + k − 1` tokens is detected.

**Density:** Asymptotically `2/(w+1)` fingerprints per k-gram; within 33% of theoretical lower bound for local algorithms.

**Low-entropy strings:** The paper notes that repetitive strings (e.g. `"0000..."`) produce few distinct k-grams and can inflate fingerprint density. A "robust winnowing" variant reduces this effect.

### 2.2 Limitations for Code

- **No semantic context:** Winnowing operates on token sequences. It cannot distinguish:
  - Identifiers vs keywords vs literals
  - Import blocks vs control flow
  - String literals vs code
- **Exact token match:** Type-2 clones (renamed variables) are not detected; only identical token sequences.
- **No structural grouping:** Consecutive fingerprints from the same logical block are reported separately.

---

## 3. Clone Type Classification

Standard taxonomy (e.g. Roy & Cordy, "A Survey on Software Clone Detection Research"):

| Type | Description | Current detector |
|------|-------------|------------------|
| **Type-1** | Identical code (whitespace/comments may differ) | ✓ Detected |
| **Type-2** | Same structure, different identifiers/literals | ✗ Not detected |
| **Type-3** | Similar structure, modified/added/deleted statements | ✗ Not detected |
| **Type-4** | Same semantics, different syntax | ✗ Not detected |

The current detector is **Type-1 only**. Even within Type-1, the report mixes:

- **Trivial:** String literals, imports, type annotations
- **Structural:** Shared control flow, file traversal, error handling

---

## 4. Filtering and Noise Reduction

### 4.1 Token Abstraction (copydetect)

**Source:** [copydetect API](https://copydetect.readthedocs.io/en/stable/api.html).

`filter_code()` tokenizes and **replaces**:

- Variable names → `V`
- Function names → `F`
- Object names → `O`
- Strings → `S`

Effect: structural similarity is preserved; literal and identifier noise is reduced. Matches become "same shape" rather than "same text."

**Trade-off:** Useful for plagiarism (finding copied structure). For pattern surfacing, we often want to know *what* is duplicated (e.g. `"utf-8"` vs `path.relative_to(directory)`).

### 4.2 Selective Filtering by Token Type

Instead of replacing all identifiers/strings, we can **classify** clones by the token makeup of the matched k-gram:

| Token makeup | Interpretation | Pattern type |
|--------------|----------------|---------------|
| Dominantly `Literal.String` | String literal duplicate | Shared string literal |
| Dominantly `Keyword.Namespace` + `Name` | Import boilerplate | Import structure |
| Dominantly `Name`, `Operator`, `Keyword` | Structural/behavioral | Pattern worth surfacing |
| Dominantly `Name.Builtin`, `Operator` | Type annotations | Shared typing pattern |

Pygments provides token types (e.g. `Token.Literal.String`, `Token.Keyword.Namespace`, `Token.Name`). The current implementation already receives `_tok_type` from `lex()` but discards it. **Retaining token types** during tokenization enables this classification.

### 4.3 Boilerplate Exclusion

copydetect supports a `boilerplate` list: hashes from known boilerplate files are excluded. We could:

- Maintain a set of "known boilerplate" fingerprints (e.g. stdlib imports, common idioms)
- Allow users to pass a boilerplate directory
- Optionally exclude clones that appear in >N% of files (likely project-wide convention)

---

## 5. Report Improvement Strategies

### 5.1 Clone Classification in Output

Add a **category** or **tag** per clone:

```
### Fingerprint 320421084086217391 [IMPORT]
Preview: `from pathlib import Path from`
...

### Fingerprint 31493247780701690 [STRING_LITERAL]
Preview: `encoding = " utf-8 "`
...

### Fingerprint 451583427617202367 [BEHAVIORAL]
Preview: `) : try : tree = ast . parse (`
```

Implementation: compute token-type distribution for the k-gram; assign category by majority or heuristics.

### 5.2 Grouping by Category

Group clones in the report by category (e.g. Imports, String Literals, Behavioral). Users can:

- Collapse or skip low-value categories
- Focus on behavioral clones first

### 5.3 Context and Snippets

Current preview is a truncated token sequence. Improvements:

- **Expand context:** Include 2–3 lines before/after the match
- **Source snippet:** Show actual source (with line numbers) for 1–2 representative occurrences
- **AST node type:** If the match spans a known AST node (e.g. `with` block, `try/except`), label it

### 5.4 Filtering Options

Expose configuration to reduce noise:

- `--exclude-imports` — skip clones classified as import boilerplate
- `--exclude-strings` — skip clones dominated by string literals
- `--min-behavioral` — report only clones with sufficient structural tokens
- `--min-files N` — require matches in ≥N distinct files (already partially supported via `min_overlap`)

### 5.5 Consecutive Fingerprint Merging

Many report entries are consecutive fingerprints from the same logical block (e.g. file traversal). Options:

- **Merge:** If fingerprints share file/line ranges and are adjacent, merge into a single "clone region"
- **Cluster:** Group fingerprints that appear in the same files and within a small line distance

---

## 6. Detection Logic Improvements

### 6.1 Token-Type-Aware Tokenization

Extend `_tokenize_with_positions` to return `(value, start, end, token_type)` and propagate types through hashing. Use types only for classification, not for hashing, to preserve current detection behavior.

### 6.2 Optional Normalization for Type-2

For future work: normalize identifiers to placeholders (e.g. `V`, `F`) before hashing to detect Type-2 clones. This would increase matches but requires careful design to avoid over-matching.

### 6.3 Hybrid Token + AST (Research)

Literature suggests **hybrid** approaches: token-based for fast candidate extraction, AST-based for verification. For our scope, token-type classification is a lighter-weight step before considering full AST analysis.

---

## 7. Recommendations

### 7.1 Short Term (Detection + Report)

1. **Retain Pygments token types** in the tokenizer output.
2. **Classify each clone** by token-type distribution (import, string, behavioral, type-annotation).
3. **Add category tags** to the report (e.g. `[IMPORT]`, `[STRING]`, `[BEHAVIORAL]`).
4. **Group report sections** by category.
5. **Add filter flags** (e.g. `--exclude-imports`, `--exclude-strings`).

### 7.2 Medium Term

1. **Merge consecutive fingerprints** from the same logical block into clone regions.
2. **Expand snippet context** (surrounding lines) in the report.
3. **Optional boilerplate exclusion** (user-provided or heuristic).

### 7.3 Longer Term

1. **Type-2 tolerance:** Identifier normalization for detecting renamed clones.
2. **AST-assisted verification** for high-value clones.

---

## 8. References

- Schleimer, Wilkerson, Aiken. "Winnowing: Local Algorithms for Document Fingerprinting." SIGMOD 2003.
- Roy & Cordy. "A Survey on Software Clone Detection Research." Queen's University, 2007.
- copydetect: <https://copydetect.readthedocs.io/en/stable/api.html>
- Pygments tokens: <https://pygments.org/docs/tokens/>
- Roy, Cordy, Koschke. "Comparison and Evaluation of Code Clone Detection Techniques and Tools: A Qualitative Approach." (clone type taxonomy, tool comparison)
