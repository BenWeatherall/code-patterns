# New Systems

## Detectors (Four Tools)

| Module | Purpose | Key Dependencies |
|--------|---------|------------------|
| **AST structure** | Hash class method-name shapes; find shared structural symmetry | `ast` (stdlib) |
| **Signature clustering** | Extract function signatures; find duck-typed plugins | `ast` (stdlib) |
| **Inheritance graph** | Map class inheritance; find "hub" base classes | `ast`, `networkx` |
| **Boilerplate (Jaccard)** | Line-set similarity; find template-like files | stdlib only |

## Reporter

| Component | Purpose |
|-----------|---------|
| **Report generator** | Invoke each detector, combine results into markdown |
| **CLI entry point** | Accept target directory; output report to stdout or file |

## Data Models

- **AST pattern**: `(method_names_tuple) -> list[(file, class_name)]`
- **Signature pattern**: `(name, args_tuple) -> list[file]`
- **Inheritance hub**: `(base_class, out_degree) -> list`
- **Boilerplate pair**: `(file_a, file_b, similarity)`

## Package Layout

```
src/code_patterns/
├── __init__.py          # Public API
├── detectors/           # One module per detector (or single module if small)
│   ├── ast_structure.py
│   ├── signature_clustering.py
│   ├── inheritance_graph.py
│   └── boilerplate.py
├── models/              # Shared result types (if needed)
└── reporter.py          # Combines detectors, emits markdown
```

## Tests

```
tests/
├── test_smoke.py        # Existing
├── test_ast_structure.py
├── test_signature_clustering.py
├── test_inheritance_graph.py
├── test_boilerplate.py
└── test_reporter.py     # Integration
```
