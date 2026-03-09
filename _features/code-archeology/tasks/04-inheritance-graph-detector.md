# Task 04: Inheritance Graph Detector

## Background

Find the "hub" base class: parent with highest out-degree. Depends on task 01 (networkx).

## This Task

1. **TDD:** Create `tests/test_inheritance_graph.py` first:
   - Test: Base→A, Base→B → Base has out_degree 2, appears first in result
   - Test: no inheritance → empty or single-node handling
   - Use fixtures with minimal class definitions

2. Implement `src/code_patterns/detectors/inheritance_graph.py`:
   - `analyze_inheritance(directory: Path) -> list[tuple[str, int]]`
   - Build `nx.DiGraph`; for each `ClassDef` with `ast.Name` bases, add edge `(base.id, node.name)`
   - Return `sorted(G.out_degree(), key=lambda x: x[1], reverse=True)` (top hubs first)

## Testing Needed

- Unit tests pass
- Ruff clean
