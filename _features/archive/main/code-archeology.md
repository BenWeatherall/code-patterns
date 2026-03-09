# Code Archeology Tools

## Background

Code-patterns needs tools to perform "code archeology" — discovering established software patterns and structures within a codebase. These findings help AI agents understand and formally document patterns for future work (e.g., via Cursor's `docs` command). Four distinct approaches detect different kinds of drop-in structures and symmetries.

## This Task

Implement four pattern-detection tools and an overarching reporting tool:

1. **AST Method** — Find structural symmetry: classes with identical method-name shapes (e.g., every command has `run()` and `undo()`).
2. **Signature Clustering** — Find duck-typed plugins: functions with identical argument signatures across files (e.g., `handle(request, response, metadata)`).
3. **Inheritance Graphing** — Find the "hub" base class: the parent that many classes inherit from (via networkx).
4. **Boilerplate Detection** — Find template-like files via Jaccard similarity on line sets (similarity > 0.7 indicates template pattern).

The reporting tool must:
- Run each detector on a target directory
- Combine findings into a single markdown report
- Present results in a format useful for AI agents

## Testing Needed

- Unit tests for each detector (AST, signatures, inheritance, Jaccard)
- Integration test for the reporting tool
- Verify report output format and content
- Run install script and full test suite
