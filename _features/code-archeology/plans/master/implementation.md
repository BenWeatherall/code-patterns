# Implementation

## Order (TDD: test first, then implement)

1. **Models** – Result types for each detector (if shared)
2. **AST structure** – Test, then `detectors/ast_structure.py`
3. **Signature clustering** – Test, then `detectors/signature_clustering.py`
4. **Inheritance graph** – Test, then `detectors/inheritance_graph.py`
5. **Boilerplate** – Test, then `detectors/boilerplate.py`
6. **Reporter** – Test, then `reporter.py`
7. **CLI** – Entry point in pyproject.toml
8. **Package API** – Expose in `__init__.py`

## Files to Create/Modify

### pyproject.toml

- Add `networkx` to `dependencies`
- Add `[project.scripts]` or `[project.entry-points.console_scripts]` for `code-patterns` CLI

### detectors/ast_structure.py

- `analyze_ast_structure(directory: Path) -> dict`
- Walk `.py` files; parse with `ast.parse`; for each `ClassDef`, collect method names; group by `tuple(sorted(method_names))`

### detectors/signature_clustering.py

- `analyze_signatures(directory: Path) -> dict`
- Walk `.py`; for each `FunctionDef`, extract `(name, tuple(args))`; group across files

### detectors/inheritance_graph.py

- `analyze_inheritance(directory: Path) -> list`
- Build `nx.DiGraph`; add edge `(base.id, node.name)` for `ast.Name` bases; return `sorted(G.out_degree(), key=..., reverse=True)`

### detectors/boilerplate.py

- `analyze_boilerplate(directory: Path, threshold: float = 0.7) -> list`
- For each `.py` pair, load lines as set; compute Jaccard; filter by threshold

### reporter.py

- `generate_report(target, detectors=None)` – call each detector, format markdown
