"""AST structure detector: find classes with identical method-name shapes."""

import ast
from collections import defaultdict
from pathlib import Path


def analyze_ast_structure(
    directory: Path,
) -> dict[tuple[str, ...], list[tuple[str, str]]]:
    """
    Find classes sharing the same method-name shape across .py files.

    Returns mapping: (method_names) -> [(file, class_name), ...]
    Only includes patterns with more than one occurrence.
    """
    structures: dict[tuple[str, ...], list[tuple[str, str]]] = defaultdict(list)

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

    return {
        k: v for k, v in structures.items() if len(v) > 1
    }
