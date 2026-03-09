"""AST-based scope resolution: map line numbers to enclosing class/function."""

import ast


def resolve_line_to_scope(tree: ast.Module, line: int) -> tuple[str | None, str | None]:
    """
    Return (class_name, function_name) for the given line.
    None means module level. Nested: return innermost scope.
    """
    result: tuple[str | None, str | None] = (None, None)

    def visit(node: ast.AST, class_name: str | None, function_name: str | None) -> None:
        nonlocal result
        if not hasattr(node, "lineno") or not hasattr(node, "end_lineno"):
            return
        start = node.lineno
        end = getattr(node, "end_lineno", None) or start
        if not (start <= line <= end):
            return
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            result = (class_name, node.name)
            for child in ast.iter_child_nodes(node):
                visit(child, class_name, node.name)
        elif isinstance(node, ast.ClassDef):
            result = (node.name, function_name)
            for child in ast.iter_child_nodes(node):
                visit(child, node.name, function_name)

    for node in ast.iter_child_nodes(tree):
        visit(node, None, None)

    return result


def build_scope_map(source: str) -> dict[int, tuple[str | None, str | None]]:
    """
    Return line -> (class_name, function_name) for all lines. Optional cache.
    """
    tree = ast.parse(source)
    lines = source.splitlines()
    result: dict[int, tuple[str | None, str | None]] = {}
    for i in range(1, len(lines) + 1):
        result[i] = resolve_line_to_scope(tree, i)
    return result
