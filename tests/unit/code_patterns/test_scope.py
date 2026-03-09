"""Tests for scope resolver."""

import ast

import pytest

from code_patterns.scope import resolve_line_to_scope


def test_resolve_module_level() -> None:
    """Line outside any function/class -> (None, None)."""
    source = "x = 1\ny = 2\nz = 3"
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 1) == (None, None)
    assert resolve_line_to_scope(tree, 2) == (None, None)
    assert resolve_line_to_scope(tree, 3) == (None, None)


def test_resolve_function() -> None:
    """Line inside def foo() -> (None, 'foo')."""
    source = "def foo():\n    x = 1\n    return x"
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 1) == (None, "foo")
    assert resolve_line_to_scope(tree, 2) == (None, "foo")
    assert resolve_line_to_scope(tree, 3) == (None, "foo")


def test_resolve_class_method() -> None:
    """Line inside class C: def m(self) -> ('C', 'm')."""
    source = "class C:\n    def m(self):\n        pass"
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 1) == ("C", None)
    assert resolve_line_to_scope(tree, 2) == ("C", "m")
    assert resolve_line_to_scope(tree, 3) == ("C", "m")


def test_resolve_nested_innermost() -> None:
    """Line inside nested function -> return innermost scope."""
    source = """
def outer():
    def inner():
        x = 1
        return x
    return inner()
"""
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 4) == (None, "inner")
    assert resolve_line_to_scope(tree, 6) == (None, "outer")


def test_resolve_async_function() -> None:
    """Line inside async def bar() -> (None, 'bar')."""
    source = "async def bar():\n    await x"
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 1) == (None, "bar")
    assert resolve_line_to_scope(tree, 2) == (None, "bar")


def test_resolve_class_body_only() -> None:
    """Line in class body but not in method -> ('C', None)."""
    source = "class C:\n    x = 1\n    def m(self): pass"
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 1) == ("C", None)
    assert resolve_line_to_scope(tree, 2) == ("C", None)
    assert resolve_line_to_scope(tree, 3) == ("C", "m")


def test_resolve_multiple_classes() -> None:
    """Line in second class -> correct class name."""
    source = """
class A:
    pass

class B:
    def foo(self):
        pass
"""
    tree = ast.parse(source)
    assert resolve_line_to_scope(tree, 5) == ("B", None)  # class B: line
    assert resolve_line_to_scope(tree, 6) == ("B", "foo")  # def foo line
    assert resolve_line_to_scope(tree, 7) == ("B", "foo")  # pass inside foo
    assert resolve_line_to_scope(tree, 2) == ("A", None)


def test_parse_error_caller_catches() -> None:
    """Caller catches SyntaxError when parsing fails; resolve_line_to_scope not called."""
    with pytest.raises(SyntaxError):
        ast.parse("def foo(  # unclosed")
    # Contract: invalid tree raises. Caller parses and catches SyntaxError before calling.
