"""AST structure detector: find classes with identical method-name shapes.

Also finds dataclass field shapes (field-only classes with identical field names).
"""

import ast
from collections import defaultdict
from pathlib import Path

from code_patterns.models import (
    AstInstance,
    AstPattern,
    AstStructureResult,
    FieldPattern,
)


def _is_dataclass(node: ast.ClassDef) -> bool:
    """True if class is decorated with @dataclass or @dataclass(...)."""
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "dataclass":
            return True
        if (
            isinstance(dec, ast.Call)
            and isinstance(dec.func, ast.Name)
            and dec.func.id == "dataclass"
        ):
            return True
    return False


def _is_field_only(node: ast.ClassDef) -> bool:
    """True if body contains only AnnAssign and docstrings."""
    for n in node.body:
        if isinstance(n, ast.FunctionDef):
            return False
        if isinstance(n, ast.AnnAssign):
            continue
        if (
            isinstance(n, ast.Expr)
            and isinstance(n.value, ast.Constant)
            and isinstance(n.value.value, str)
        ):
            continue  # docstring
        return False
    return True


def _field_shape(node: ast.ClassDef) -> tuple[str, ...]:
    """Sorted tuple of field names from AnnAssign nodes."""
    names = []
    for n in node.body:
        if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
            names.append(n.target.id)
    return tuple(sorted(names))


def analyze_ast_structure(directory: Path) -> AstStructureResult:
    """
    Find classes sharing the same method-name shape across .py files.

    Walks target directory recursively (all subdirectories).

    Returns AstStructureResult. Only includes patterns with more than one occurrence.
    """
    structures: dict[tuple[str, ...], list[tuple[str, str]]] = defaultdict(list)
    field_structures: dict[tuple[str, ...], list[tuple[str, str]]] = defaultdict(list)

    for path in directory.rglob("*.py"):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue
        rel_path = path.relative_to(directory)
        file_name = str(rel_path).replace("\\", "/")

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                methods = tuple(
                    sorted(
                        n.name
                        for n in node.body
                        if isinstance(n, ast.FunctionDef)
                    )
                )
                if methods:
                    structures[methods].append((file_name, node.name))
                if _is_dataclass(node) and _is_field_only(node):
                    shape = _field_shape(node)
                    if shape:
                        field_structures[shape].append((file_name, node.name))

    patterns = tuple(
        AstPattern(methods=k, instances=tuple(AstInstance(f, c) for f, c in v))
        for k, v in structures.items()
        if len(v) > 1
    )
    field_patterns = tuple(
        FieldPattern(shape=k, instances=tuple(AstInstance(f, c) for f, c in v))
        for k, v in field_structures.items()
        if len(v) > 1
    )
    return AstStructureResult(patterns=patterns, field_patterns=field_patterns)
