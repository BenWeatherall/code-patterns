# Selected Solution

## Approach

Implement four detectors and a reporter internally using stdlib `ast` and `networkx`. No external AST/pattern libraries.

## Detectors

### 1. AST Structure

- Walk `.py` files in target directory
- For each `ast.ClassDef`, extract method names (excluding `__init__` if desired; spec uses all)
- Hash: `tuple(sorted(method_names))`
- Group: `structures[hash] -> list[(file, class_name)]`
- Report: patterns with `len(instances) > 1`

### 2. Signature Clustering

- Walk `.py` files
- For each `ast.FunctionDef`, extract `(name, tuple(arg.arg for arg in node.args.args))`
- Group by `(name, args)` across files
- Report: signatures appearing in multiple files (configurable threshold)

### 3. Inheritance Graph

- Build `networkx.DiGraph`: edge `(base, child)` for each `ast.ClassDef` with `ast.Name` bases
- Compute `out_degree`; sort descending
- Report: top N "hub" base classes

### 4. Boilerplate (Jaccard)

- For each `.py` file pair, compute `J(A,B) = |A∩B| / |A∪B|` on non-empty stripped lines
- Report: pairs with similarity > 0.7 (configurable)

## Reporter

- Accept `target_dir: Path`, optional `output_path`
- Run each detector (injectable for testing)
- Combine into single markdown: sections per detector, clear headings
- Format: tables or lists suitable for AI consumption

## Interfaces

- Each detector: `(directory: Path) -> DetectorResult` (typed dataclass or similar)
- Reporter: `generate_report(target: Path, detectors: list[Callable]) -> str`
- CLI: `code-patterns report <path>` or similar

## Dependencies

- **Runtime:** `networkx`
- **Stdlib:** `ast`, `pathlib`, `os`
