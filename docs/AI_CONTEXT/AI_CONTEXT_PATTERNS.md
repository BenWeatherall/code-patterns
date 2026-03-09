# AI Context — Patterns and Conventions

## Project Goal (Critical for Agents)

**Code Patterns** exists to detect patterns in target codebases so developers and agents can avoid "recreating the wheel" when extending. The report should make patterns obvious without manual codebase reading.

When adding a new detector, formatter, or report section to this project, **follow the existing patterns**. Do not invent new structures. The project itself exhibits the patterns we aim to detect in other codebases.

## Patterns This Project Exhibits

### 1. Reporter → Detectors → Formatters → Report

- **Reporter** (`reporter.py`): Invokes a list of detectors, collects results, passes each to a formatter, concatenates output.
- **Detectors**: `analyze_X(directory: Path) -> XResult`. Each returns a typed dataclass.
- **Formatters**: `_format_X(result: XResult) -> str`. Each calls `REPORT_X.render(result=result)`.
- **Templates**: One Jinja2 template per detector section.

### 2. Detector Shape

All detectors follow:

```python
def analyze_X(directory: Path) -> XResult:
    """
    Find X across .py files. Walks directory recursively.
    Returns XResult.
    """
    paths = list(directory.rglob("*.py"))
    # ... parse, walk, collect ...
    return XResult(...)
```

- `Path` in, typed result out.
- Docstring mentions recursive walk.
- Similar body: rglob → parse → walk/collect → return.

### 3. Formatter Shape

All formatters follow:

```python
def _format_X(result: XResult) -> str:
    return REPORT_X.render(result=result)
```

- Single typed argument.
- Single `render` call.

### 4. Registry Lists

`DEFAULT_DETECTORS` and `FORMATTERS` are parallel lists. Order must match. Adding a detector requires updating both.

### 5. Template Loading

`templates/__init__.py` loads each template with `_env.get_template("report_X.jinja2")`.

## Conventions for Extending

### Adding a Detector

1. **Signature**: `def analyze_<name>(directory: Path, ...) -> <Name>Result`
2. **Model**: Add frozen dataclass to `models.py`
3. **Registration**: Add to `detectors/__init__.py`, `DEFAULT_DETECTORS`, `FORMATTERS`
4. **Template**: Create `report_<name>.jinja2` with same structure as others
5. **Tests**: TDD; test detector and reporter integration

### Adding a Formatter

1. Add `_format_<name>(result: <Name>Result) -> str` in `reporter.py`
2. Add `("<name>", _format_<name>)` to `FORMATTERS`
3. Ensure detector is in `DEFAULT_DETECTORS` at matching index

### Code Style

- Type hints on all public functions
- Frozen dataclasses for results
- Ruff for linting; mypy for type checking
- TDD: failing test first, then implementation

## Development Practices

- See `.cursor/rules/development_practices.mdc` for TDD, models-first, dependency injection
- See `.cursor/rules/content_length.mdc` for 500-line file limit
- Feature pipeline: research → plan → task list → feature tasks → implement
