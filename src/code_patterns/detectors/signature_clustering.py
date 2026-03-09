"""Signature clustering detector: find duck-typed plugin functions."""

import ast
from collections import defaultdict
from pathlib import Path


def analyze_signatures(
    directory: Path,
) -> dict[tuple[str, tuple[str, ...]], list[str]]:
    """
    Find functions with identical (name, args) across .py files.

    Returns mapping: (func_name, args_tuple) -> [file, ...]
    Only includes signatures appearing in more than one file.
    """
    signatures: dict[tuple[str, tuple[str, ...]], list[str]] = defaultdict(list)

    for path in directory.rglob("*.py"):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue
        rel_path = path.relative_to(directory)
        file_name = str(rel_path).replace("\\", "/")

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                args = tuple(a.arg for a in node.args.args)
                key = (node.name, args)
                signatures[key].append(file_name)

    return {
        k: list(dict.fromkeys(v))  # dedupe same file
        for k, v in signatures.items()
        if len(set(v)) > 1
    }
