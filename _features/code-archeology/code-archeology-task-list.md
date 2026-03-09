# Task List: Code Archeology

## Dependencies

1. pyproject.toml (networkx, CLI) → 7
2. AST structure detector → 6
3. Signature clustering detector → 6
4. Inheritance graph detector → 6
5. Boilerplate detector → 6
6. Reporter → 7
7. Package API & docs → -

## Tasks

| # | Task | Depends |
|---|------|---------|
| 01 | Add networkx to pyproject.toml; create detectors package structure | - |
| 02 | TDD: AST structure detector (test first, then implement) | 01 |
| 03 | TDD: Signature clustering detector | 01 |
| 04 | TDD: Inheritance graph detector | 01 |
| 05 | TDD: Boilerplate (Jaccard) detector | 01 |
| 06 | TDD: Reporter (combine detectors, emit markdown) | 02, 03, 04, 05 |
| 07 | Add CLI entry point; expose package API; update README and CHANGELOG | 06 |

## Execution Order

01 → 02, 03, 04, 05 (parallel) → 06 → 07
