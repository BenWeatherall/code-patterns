"""Tests for boilerplate (Jaccard) detector."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.detectors.boilerplate import analyze_boilerplate


def test_similar_files_above_threshold() -> None:
    """Nearly identical files have similarity >= 0.7."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        content = "def foo():\n    x = 1\n    return x\n"
        (base / "a.py").write_text(content)
        (base / "b.py").write_text(content + "# comment\n")
        result = analyze_boilerplate(base, threshold=0.7)
    assert len(result) >= 1
    pair = result[0]
    assert pair[2] >= 0.7


def test_different_files_below_threshold() -> None:
    """Completely different files are excluded."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "a.py").write_text("x = 1\ny = 2\nz = 3\n")
        (base / "b.py").write_text("a = 10\nb = 20\nc = 30\n")
        result = analyze_boilerplate(base, threshold=0.7)
    assert len(result) == 0


def test_threshold_parameter() -> None:
    """Lower threshold includes more pairs."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "a.py").write_text("x = 1\ny = 2\n")
        (base / "b.py").write_text("x = 1\nz = 3\n")
        low = analyze_boilerplate(base, threshold=0.3)
        high = analyze_boilerplate(base, threshold=0.9)
    assert len(low) >= len(high)
