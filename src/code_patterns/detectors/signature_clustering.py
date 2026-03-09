"""Signature clustering detector: find duck-typed plugin functions."""

import ast
from collections import defaultdict
from pathlib import Path

from code_patterns.models import SignatureCluster, SignatureResult


def analyze_signatures(directory: Path) -> SignatureResult:
    """
    Find functions with identical (name, args) across .py files.

    Walks target directory recursively (all subdirectories).

    Returns SignatureResult. Only includes signatures appearing in more than one file.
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

    clusters = tuple(
        SignatureCluster(name=k[0], args=k[1], files=tuple(dict.fromkeys(v)))
        for k, v in signatures.items()
        if len(set(v)) > 1
    )
    return SignatureResult(clusters=clusters)
