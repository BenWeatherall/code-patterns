# Interfaces

## Detector Protocol

All detectors accept `directory: Path` and return a result type. Use dependency injection in reporter for testability.

### AST Structure

```python
def analyze_ast_structure(directory: Path) -> dict[tuple[str, ...], list[tuple[str, str]]]:
    """Returns mapping: (method_names) -> [(file, class_name), ...]"""
```

### Signature Clustering

```python
def analyze_signatures(directory: Path) -> dict[tuple[str, tuple[str, ...]], list[str]]:
    """Returns mapping: (func_name, args) -> [file, ...]"""
```

### Inheritance Graph

```python
def analyze_inheritance(directory: Path) -> list[tuple[str, int]]:
    """Returns [(base_class, out_degree), ...] sorted by out_degree desc"""
```

### Boilerplate

```python
def analyze_boilerplate(directory: Path, threshold: float = 0.7) -> list[tuple[str, str, float]]:
    """Returns [(file_a, file_b, similarity), ...] where similarity >= threshold"""
```

## Reporter

```python
def generate_report(
    target: Path,
    detectors: Sequence[Callable[[Path], Any]] | None = None,
) -> str:
    """Returns markdown string. If detectors is None, use defaults."""
```

## CLI

- Entry point: `code-patterns report <path>` or `python -m code_patterns report <path>`
- Optional: `--output FILE` to write to file instead of stdout
