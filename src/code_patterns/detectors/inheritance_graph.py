"""Inheritance graph detector: find hub base classes."""

import ast
from pathlib import Path

import networkx as nx


def analyze_inheritance(directory: Path) -> list[tuple[str, int]]:
    """
    Build inheritance graph and return base classes by out-degree (hub first).

    Returns [(base_class, out_degree), ...] sorted descending by out_degree.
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
                    if isinstance(base, ast.Name):
                        graph.add_edge(base.id, node.name)

    degrees = list(graph.out_degree())
    return sorted(degrees, key=lambda x: x[1], reverse=True)
