# Testing

## Strategy

- TDD: write failing test first, then implement
- Black-box: validate detector output, not internal calls
- Use fixtures: small `.py` files in `tests/fixtures/` or inline strings

## Test Cases

| Component | Test | Purpose |
|-----------|------|---------|
| AST | Class with methods A,B → same shape as another | Structural symmetry |
| AST | Empty class → excluded or handled | Edge case |
| Signatures | Two files with `handle(req, res)` | Duck-typed plugin |
| Inheritance | A→B, A→C → A has out_degree 2 | Hub detection |
| Boilerplate | Two nearly identical files → similarity > 0.7 | Template detection |
| Boilerplate | Two different files → similarity < 0.7 | No false positive |
| Reporter | Mock detectors → correct markdown sections | Integration |
| Reporter | Real detectors on tests/ → no crash | Smoke |

## Validation

1. `uv run pytest tests/ -v` – all pass
2. `uv run code-patterns report src/` – valid markdown output
3. `install.bat` / `install.sh` – exit 0
