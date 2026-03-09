"""Tests for signature clustering detector."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.detectors.signature_clustering import analyze_signatures


def test_two_files_same_signature_grouped() -> None:
    """Functions with identical (name, args) across files are grouped."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "handlers_a.py").write_text(
            "def handle(request, response):\n    pass\n"
        )
        (base / "handlers_b.py").write_text(
            "def handle(request, response):\n    pass\n"
        )
        result = analyze_signatures(base)
        key = ("handle", ("request", "response"))
        assert key in result
        files = result[key]
        assert len(files) == 2
        assert "handlers_a.py" in files
        assert "handlers_b.py" in files


def test_single_file_signature_excluded() -> None:
    """Signatures appearing in only one file are excluded."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "single.py").write_text(
            "def unique(x, y):\n    pass\n"
        )
        result = analyze_signatures(base)
    assert len(result) == 0


def test_different_signatures_not_grouped() -> None:
    """Different arg lists create different signature keys."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "a.py").write_text("def f(a): pass\n")
        (base / "b.py").write_text("def f(a, b): pass\n")
        result = analyze_signatures(base)
    assert len(result) == 0
