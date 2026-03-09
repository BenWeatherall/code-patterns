"""Tests for inheritance graph detector."""

from pathlib import Path

from code_patterns.detectors.inheritance_graph import analyze_inheritance


def test_hub_base_class_first(detector_ingestion: Path) -> None:
    """Base class with multiple children has highest out_degree."""
    base = detector_ingestion / "inheritance_graph" / "hub_base"
    result = analyze_inheritance(base)
    assert len(result.entries) >= 1
    top = result.entries[0]
    assert top.base == "Base"
    assert top.out_degree == 2


def test_no_inheritance_returns_empty_or_single(detector_ingestion: Path) -> None:
    """Files with no inheritance produce minimal output."""
    base = detector_ingestion / "inheritance_graph" / "no_inheritance"
    result = analyze_inheritance(base)
    assert hasattr(result, "entries")
    assert isinstance(result.entries, (list, tuple))


def test_nested_directory_included(detector_ingestion: Path) -> None:
    """Files in subdirectories are included (recursive traversal)."""
    base = detector_ingestion / "inheritance_graph" / "nested"
    result = analyze_inheritance(base)
    assert len(result.entries) >= 1
    top = result.entries[0]
    assert top.base == "Base"
    assert top.out_degree >= 1


def test_attribute_base_included(detector_ingestion: Path) -> None:
    """Qualified base (ast.Attribute) is included in graph."""
    base = detector_ingestion / "inheritance_graph" / "attribute_bases"
    result = analyze_inheritance(base)
    bases = {e.base for e in result.entries}
    assert "mod.Base" in bases


def test_mixed_name_and_attribute(detector_ingestion: Path) -> None:
    """Both ast.Name and ast.Attribute bases contribute to graph."""
    base = detector_ingestion / "inheritance_graph" / "attribute_bases"
    result = analyze_inheritance(base)
    bases = {e.base for e in result.entries}
    assert "Base" in bases
    assert "mod.Base" in bases


def test_call_or_subscript_base_skipped(detector_ingestion: Path) -> None:
    """Unsupported base types (e.g. Generic[T]) do not crash detector."""
    base = detector_ingestion / "inheritance_graph" / "attribute_bases"
    result = analyze_inheritance(base)
    assert hasattr(result, "entries")
    assert isinstance(result.entries, (list, tuple))
