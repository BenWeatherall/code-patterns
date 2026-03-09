# Project Goals

## Purpose

**Code Patterns** exists to detect structural and repetitive patterns in a target project's source code and surface them in markdown reports. The goal is to make patterns **obvious** so that:

1. **Developers** extending a codebase can see existing conventions and avoid reinventing them.
2. **AI agents** working on a codebase can discover patterns without reading the entire codebase.

Without such a tool, adding a new element to an existing group (e.g. a new detector, a new formatter, a new plugin) requires manual discovery of how similar elements are structured. The report should answer: *"How do the existing X work? What pattern should I follow?"*

## Target Use Cases

- **Adding a new detector** — The report should show that detectors share a shape (`Path` in, typed result out, recursive walk, similar body structure). An agent can follow that pattern.
- **Adding a new report section** — The report should show the reporter → formatter → Jinja2 template flow. An agent can add a new formatter and template in the same way.
- **Surfacing repeated patterns** — Snippet clone detection should highlight shared idioms (e.g. path normalization, file traversal) so developers and agents are informed of existing conventions.
- **Understanding plugin/registry patterns** — The report should surface lists of callables, name–handler mappings, and similar registry structures.

## This Project as Example

Code Patterns itself exhibits patterns we aim to detect automatically:

| Pattern | Location | What We Want to Surface |
|---------|----------|--------------------------|
| **Reporter → detectors** | `reporter.py` | A single reporter invokes multiple detectors; each returns a typed result. |
| **Detector shape** | All detector modules | `analyze_X(directory: Path) -> XResult`; docstring; rglob → parse → walk → return. |
| **Formatter shape** | `reporter.py` | `_format_X(result: XResult) -> str`; single `render(result=result)` call. |
| **Registry lists** | `reporter.py` | `DEFAULT_DETECTORS`, `FORMATTERS` — parallel lists of (name, callable). |
| **Template loading** | `templates/__init__.py` | Repeated `get_template("report_*.jinja2")` assignments. |
| **Report generation** | `reporter.py` | Results → formatters → Jinja2 → concatenated markdown. |

These patterns are not yet fully detected by our automated detectors. Improving detection so that similar patterns become obvious in the report is an ongoing goal.

## Relationship to Detectors

Each detector targets a different kind of pattern:

- **AST structure** — Classes with identical method shapes.
- **Signature clustering** — Functions with identical `(name, args)` across files.
- **Inheritance graph** — Base classes by out-degree.
- **Boilerplate** — File pairs with high Jaccard similarity.
- **Snippet clones** — Repeated token sequences (Winnowing).

See [Pattern Detection Gaps](research-topics/pattern-detection-gaps.md) for patterns we observe manually but do not yet detect, and [Snippet Clone Improvements](research/snippet-clone-improvements.md) for research on improving clone detection and reporting.

## For Agents

When extending this project (e.g. adding a detector, formatter, or report section):

1. Read `docs/AI_CONTEXT/AI_CONTEXT_PATTERNS.md` for conventions and patterns.
2. Read `docs/AI_CONTEXT/AI_CONTEXT_REPOSITORY.md` for architecture.
3. Follow the existing detector/formatter/template pattern; do not invent a new structure.
