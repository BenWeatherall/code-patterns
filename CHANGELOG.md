# Changelog

## [Unreleased]

### Added

- Snippet clone module-level exclusion: clones occurring only at module level (outside functions/classes) are excluded by default; `--no-exclude-module-level` CLI flag to include them. Feature: [snippet-clone-exclude-module-level](_features/archive/main/snippet-clone-exclude-module-level.md)
- Snippet clone classification and filtering: clones now have `category` (IMPORT, STRING_LITERAL, TYPE_ANNOTATION, BEHAVIORAL); report groups by category; `--exclude-imports` and `--exclude-strings` CLI flags reduce noise. Feature: [snippet-clone-improvements](_features/archive/main/snippet-clone-improvements.md)
- Snippet clone detection: token-based Winnowing fingerprinting finds repeated code snippets across `.py` files. Uses Pygments for tokenization; configurable `k`, `w`, `min_overlap`. Report includes "Snippet Clones" section with fingerprint, preview, and file/line ranges. Feature: [snippet-clone-detection](_features/archive/main/snippet-clone-detection.md)
- Inheritance detector now includes qualified base names (e.g. `mod.Base`) in addition to simple names. Feature: [inheritance-graph-attribute-bases](_features/archive/main/inheritance-graph-attribute-bases.md)
- Dataclass field-shape detection: AST structure detector now reports classes with identical field names (field-only dataclasses). Extends `AstStructureResult` with `field_patterns`; report includes "Dataclass Field Shapes" section. Feature: [dataclass-field-shapes](_features/archive/main/dataclass-field-shapes.md)

### Changed

- Test layout: unit tests moved to `tests/unit/` with structure mirroring `src/code_patterns/` (e.g. `tests/unit/code_patterns/detectors/test_ast_structure.py`); `load_expected` converted to pytest fixture; `project_root` fixture in conftest for path joins (avoids deep `parent.parent` chains)

### Added

- Jinja2 templating for report generation: templates in `src/code_patterns/templates/`; one-to-one test comparisons with expected files in `tests/files/`; `load_expected()` in conftest for multiline expected outputs
- Dataclass return types: detectors and reporter use dataclasses instead of dicts/tuples; improves type safety and IDE support
- Recursive traversal: report includes all `.py` files in subdirectories; documented and tested
- Code archeology tools: AST structure, signature clustering, inheritance graph, boilerplate (Jaccard) detection
- `code-patterns report <path>` CLI for markdown report generation
- Feature: [code-archeology](_features/archive/main/code-archeology.md)
- Python project structure with pyproject.toml
- Ruff for linting, uv for installation
- install.sh (Linux/Mac) and install.bat (Windows) for environment setup
- Basic smoke test in tests/test_smoke.py
- Feature: [create-python-project-structure](_features/create-python-project-structure.md)
