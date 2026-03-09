"""Tests for AST structure detector."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.detectors.ast_structure import analyze_ast_structure


def test_two_classes_same_methods_grouped() -> None:
    """Classes with identical method shapes are grouped together."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "a.py").write_text(
            "class CommandA:\n    def run(self): pass\n    def undo(self): pass\n"
        )
        (base / "b.py").write_text(
            "class CommandB:\n    def run(self): pass\n    def undo(self): pass\n"
        )
        result = analyze_ast_structure(base)
        methods_key = ("run", "undo")
        assert methods_key in result
        instances = result[methods_key]
        assert len(instances) == 2
        files = {f for f, _ in instances}
        assert "a.py" in files
        assert "b.py" in files


def test_class_with_no_methods_excluded() -> None:
    """Classes with no methods do not create singleton patterns."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "empty.py").write_text("class Empty:\n    pass\n")
        result = analyze_ast_structure(base)
    assert len(result) == 0


def test_single_class_not_reported() -> None:
    """Single occurrence of a method shape is not reported (no pattern)."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "single.py").write_text(
            "class OnlyOne:\n    def run(self): pass\n"
        )
        result = analyze_ast_structure(base)
    assert len(result) == 0
