# AI Context — Repository Architecture

## Project Overview

Code Patterns detects structural and repetitive patterns in Python source code and produces markdown reports. The goal is to make patterns obvious so developers and AI agents can extend codebases without manually discovering conventions.

## Directory Structure

```
src/code_patterns/
├── __init__.py          # Public API (detectors, generate_report)
├── cli.py               # CLI entry point
├── models.py            # Result dataclasses (AstStructureResult, etc.)
├── reporter.py          # Reporter, DEFAULT_DETECTORS, FORMATTERS
├── detectors/           # Detector modules
│   ├── __init__.py      # Exports analyze_*
│   ├── ast_structure.py
│   ├── boilerplate.py
│   ├── inheritance_graph.py
│   ├── signature_clustering.py
│   └── snippet_clones.py
└── templates/           # Jinja2 report templates
    ├── __init__.py      # Loads report_*.jinja2
    └── report_*.jinja2

tests/
├── conftest.py
├── files/               # Fixture source files
└── unit/                # Unit tests per detector

docs/
├── project-goals.md     # Project purpose and target patterns
├── AI_CONTEXT/          # Agent context (this folder)
├── research/            # Research documents
└── research-topics/     # Gap analysis, agent suggestions
```

## Data Flow

```
CLI (code-patterns report <path>)
    → reporter.generate_report(target)
        → For each detector in DEFAULT_DETECTORS:
            → detector(target) → result (typed)
        → For each (name, formatter) in FORMATTERS:
            → formatter(result) → str (Jinja2 render)
        → REPORT_MAIN.render(sections=...) → final markdown
```

## Component Relationships

- **Reporter** depends on detectors (imports `analyze_*`) and formatters (imports `_format_*`).
- **Formatters** depend on templates (`REPORT_*`) and models (`*Result`).
- **Detectors** are independent; each takes `Path`, returns a typed result.
- **Templates** are loaded once in `templates/__init__.py`.

## Adding a Detector

1. Implement `analyze_X(directory: Path) -> XResult` in `detectors/X.py`.
2. Add `XResult` to `models.py`.
3. Export from `detectors/__init__.py`.
4. Add to `DEFAULT_DETECTORS` and `FORMATTERS` in `reporter.py`.
5. Create `templates/report_X.jinja2`.
6. Add unit tests.

## Dependencies

- **pygments** — Tokenization (snippet clones)
- **jinja2** — Report templates
- **uv** — Package management
- **ruff** — Linting
- **pytest** — Testing
