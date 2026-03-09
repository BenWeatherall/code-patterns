# Pattern Detection Gaps: Manual Analysis vs. Current Detectors

Manual review of `src/**/*.py` identified patterns the current automated detectors miss. This document summarizes findings and research directions for programmatic detection.

---

## Current Detectors (Baseline)

| Detector | What it finds | Threshold / constraint |
|----------|---------------|------------------------|
| AST structure | Classes with identical method-name shapes | >1 occurrence |
| Signature clustering | Functions with identical `(name, args)` | >1 file |
| Inheritance graph | Base classes by out-degree | `ast.Name` and `ast.Attribute` bases |
| Boilerplate | File pairs with high line similarity | Jaccard ≥ 0.7 |

---

## Patterns Observed (Current Approach Misses)

### 1. Recursive Traversal + AST Parsing

**Location:** `ast_structure.py`, `signature_clustering.py`, `inheritance_graph.py`

**Pattern:**
```python
for path in directory.rglob("*.py"):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError:
        continue
    rel_path = path.relative_to(directory)
    file_name = str(rel_path).replace("\\", "/")
```

Same control flow and error handling across three detectors. Current detectors only look at method names in classes or function signatures, not module-level structural patterns.

**Gap:** No structural analysis of module-level control flow (operation sequences, error-handling patterns).

---

### 2. Dataclass-with-Fields Pattern

**Location:** `models.py` — multiple `@dataclass(frozen=True)` with fields only, no methods.

**Pattern:**
```python
@dataclass(frozen=True)
class X:
    """Docstring."""
    field_a: TypeA
    field_b: TypeB
```

AST structure detector only considers classes with methods. Dataclasses with only fields are ignored.

**Gap:** Classes with identical field shapes (names, types), especially dataclasses.

---

### 3. Formatter / Single-Arg Render Pattern

**Location:** `reporter.py` — `_format_ast`, `_format_signatures`, `_format_inheritance`, `_format_boilerplate`

**Pattern:**
```python
def _format_X(result: XResult) -> str:
    return REPORT_X.render(result=result)
```

Same structure: single typed argument, single `render` call. Signature clustering requires identical `(name, args)`; these differ by name but share the same body shape.

**Gap:** Functions with different names but identical body structure (same call pattern, same control flow).

---

### 4. Registry / Plugin List Pattern

**Location:** `reporter.py` — `DEFAULT_DETECTORS`, `FORMATTERS`

**Pattern:**
```python
DEFAULT_DETECTORS: list[Callable[[Path], object]] = [
    analyze_ast_structure,
    analyze_signatures,
    ...
]
FORMATTERS: list[tuple[str, Callable[[object], str]]] = [
    ("ast", _format_ast),
    ("signatures", _format_signatures),
    ...
]
```

Parallel lists of (name, callable) or similar. Current detectors do not analyze module-level constants or their structure.

**Gap:** Registry-style configuration (lists of callables, name–handler mappings).

---

### 5. Detector Function Shape

**Location:** All four detector modules

**Pattern:**
```python
def analyze_X(directory: Path) -> XResult:
    """
    Find/Returns X. Walks target directory recursively.
    """
    # rglob → parse → walk/collect → return
```

Same function shape: `Path` in, typed result out, docstring mentioning recursive walk, similar body structure. Current detectors do not compare function shapes across modules.

**Gap:** Functions with the same "template" (signature shape, docstring pattern, body structure).

---

### 6. Path Normalization Idiom

**Location:** `ast_structure.py`, `signature_clustering.py`, `boilerplate.py`

**Pattern:**
```python
rel_path = path.relative_to(directory)
file_name = str(rel_path).replace("\\", "/")
```

Same two-line idiom in multiple files. Boilerplate detector uses file-level Jaccard; short snippets like this may not reach the 0.7 threshold.

**Gap:** Small repeated code snippets across files (below file-level similarity).

---

### 7. Template Loading Pattern

**Location:** `templates/__init__.py`

**Pattern:**
```python
REPORT_MAIN = _env.get_template("report_main.jinja2")
REPORT_AST = _env.get_template("report_ast.jinja2")
...
```

Repeated `get_template("report_*.jinja2")` assignments. Current detectors do not analyze assignment patterns or naming conventions.

**Gap:** Repetitive assignment patterns and naming schemes.

---

### 8. Module Re-Export Pattern

**Location:** `__init__.py`, `detectors/__init__.py`

**Pattern:**
```python
from code_patterns.X import a, b, c
__all__ = ["a", "b", "c"]
```

Same import + `__all__` structure. Current detectors do not analyze import/export structure.

**Gap:** Public API surface and re-export patterns.

---

### 9. Docstring Boilerplate

**Location:** All detector modules

**Pattern:**
```
"""
Find X across .py files.
Walks target directory recursively (all subdirectories).
Returns XResult. Only includes ...
"""
```

Similar docstring structure and phrasing. Current detectors ignore docstrings.

**Gap:** Docstring templates and conventions.

---

## Summary: Gaps vs. Current Detectors

| Pattern type | Current detector | Gap |
|--------------|------------------|-----|
| Module-level control flow (traversal, parse, error handling) | None | No structural analysis of module-level code |
| Dataclass field shapes | AST structure | Only considers classes with methods |
| Same-body, different-name functions | Signature clustering | Requires identical `(name, args)` |
| Registry / plugin lists | None | No analysis of module-level constants |
| Detector-style function templates | None | No cross-module function-shape comparison |
| Short repeated snippets | Boilerplate | File-level Jaccard misses small shared blocks |
| Repetitive assignments | None | No assignment/constant pattern analysis |
| Import/export structure | None | No import/`__all__` analysis |
| Docstring templates | None | Docstrings not analyzed |

---

## Research Directions

1. **Clone detection** — Tree-based (AST) or token-based clone detection for repeated snippets and similar control flow.
2. **Structural clones** — PDG/CFG or AST-based structural similarity to find same-body, different-name functions.
3. **Dataclass / schema detection** — AST analysis of class field shapes and decorators.
4. **N-gram / subsequence methods** — Token or AST n-grams for small repeated patterns.
5. **Code smell / pattern mining** — Mining frequent subgraphs or sub-trees in ASTs.
6. **Docstring analysis** — Template extraction or clustering for docstring patterns.
