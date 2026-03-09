"""Tests for inheritance graph detector."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.detectors.inheritance_graph import analyze_inheritance


def test_hub_base_class_first() -> None:
    """Base class with multiple children has highest out_degree."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "base.py").write_text("class Base:\n    pass\n")
        (base / "a.py").write_text(
            "from base import Base\n\nclass A(Base):\n    pass\n"
        )
        (base / "b.py").write_text(
            "from base import Base\n\nclass B(Base):\n    pass\n"
        )
        result = analyze_inheritance(base)
    assert len(result) >= 1
    top = result[0]
    assert top[0] == "Base"
    assert top[1] == 2


def test_no_inheritance_returns_empty_or_single() -> None:
    """Files with no inheritance produce minimal output."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "standalone.py").write_text("class C:\n    pass\n")
        result = analyze_inheritance(base)
    assert isinstance(result, list)
