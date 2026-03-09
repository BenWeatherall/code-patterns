# Architecture

## Layout

```
src/code_patterns/
├── __init__.py
├── models.py           # Shared result types (optional; keep small)
├── detectors/
│   ├── __init__.py
│   ├── ast_structure.py
│   ├── signature_clustering.py
│   ├── inheritance_graph.py
│   └── boilerplate.py
└── reporter.py

tests/
├── test_smoke.py
├── test_ast_structure.py
├── test_signature_clustering.py
├── test_inheritance_graph.py
├── test_boilerplate.py
└── test_reporter.py
```

## Components

| Component | Responsibility |
|-----------|----------------|
| ast_structure | Walk .py files; hash class method names; group by shape |
| signature_clustering | Extract function (name, args); group across files |
| inheritance_graph | Build DiGraph from class bases; find high out-degree nodes |
| boilerplate | Jaccard similarity on line sets; report pairs > threshold |
| reporter | Invoke detectors (injectable); format markdown |

## Data Flow

1. User invokes CLI with target directory
2. Reporter calls each detector with target path
3. Each detector returns structured result (dataclass/dict)
4. Reporter formats results into markdown sections
5. Output to stdout or file
