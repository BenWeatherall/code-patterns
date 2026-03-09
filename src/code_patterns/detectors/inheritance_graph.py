"""Inheritance graph detector: find hub base classes."""

import ast
from pathlib import Path

import networkx as nx

from code_patterns.models import InheritanceEntry, InheritanceResult


def _base_name(node: ast.expr) -> str | None:
    """Resolve base class expression to string, or None if unsupported.

    Supports ast.Name and ast.Attribute (qualified names). Returns None
    for ast.Call, ast.Subscript, and other unsupported node types.
    """
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _base_name(node.value)
        if prefix is None:
            return None
        return f"{prefix}.{node.attr}"
    return None


def analyze_inheritance(directory: Path) -> InheritanceResult:
    """
    Build inheritance graph and return base classes by out-degree (hub first).

    Walks target directory recursively (all subdirectories). Includes both
    simple names (ast.Name) and qualified names (ast.Attribute, e.g. mod.Base).

    Returns InheritanceResult sorted descending by out_degree.
    """
    graph: nx.DiGraph = nx.DiGraph()

    for path in directory.rglob("*.py"):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for base in node.bases:
                    base_name = _base_name(base)
                    if base_name is not None:
                        graph.add_edge(base_name, node.name)

    degrees = sorted(graph.out_degree(), key=lambda x: x[1], reverse=True)
    entries = tuple(InheritanceEntry(base=b, out_degree=d) for b, d in degrees)
    return InheritanceResult(entries=entries)
