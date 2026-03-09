"""Tests for AST structure detector."""

from pathlib import Path

from code_patterns.detectors.ast_structure import analyze_ast_structure


def test_two_classes_same_methods_grouped(detector_ingestion: Path) -> None:
    """Classes with identical method shapes are grouped together."""
    base = detector_ingestion / "ast_structure" / "two_classes"
    result = analyze_ast_structure(base)
    pattern = next(
        (p for p in result.patterns if p.methods == ("run", "undo")), None
    )
    assert pattern is not None
    assert len(pattern.instances) == 2
    files = {inst.file for inst in pattern.instances}
    assert "a.py" in files
    assert "b.py" in files


def test_class_with_no_methods_excluded(detector_ingestion: Path) -> None:
    """Classes with no methods do not create singleton patterns."""
    base = detector_ingestion / "ast_structure" / "empty"
    result = analyze_ast_structure(base)
    assert len(result.patterns) == 0


def test_single_class_not_reported(detector_ingestion: Path) -> None:
    """Single occurrence of a method shape is not reported (no pattern)."""
    base = detector_ingestion / "ast_structure" / "single"
    result = analyze_ast_structure(base)
    assert len(result.patterns) == 0


def test_nested_directory_included(detector_ingestion: Path) -> None:
    """Files in subdirectories are included (recursive traversal)."""
    base = detector_ingestion / "ast_structure" / "nested"
    result = analyze_ast_structure(base)
    pattern = next(
        (p for p in result.patterns if p.methods == ("run", "undo")), None
    )
    assert pattern is not None
    assert len(pattern.instances) == 2
    files = {inst.file for inst in pattern.instances}
    assert "a.py" in files
    assert "subdir/nested/shape.py" in files


def test_two_dataclasses_identical_fields_grouped(detector_ingestion: Path) -> None:
    """Two dataclasses in different files with identical field names produce a pattern."""
    base = detector_ingestion / "ast_structure" / "dataclass_fields" / "two_files"
    result = analyze_ast_structure(base)
    fp = next(
        (p for p in result.field_patterns if p.shape == ("x", "y")), None
    )
    assert fp is not None
    assert len(fp.instances) == 2
    files = {inst.file for inst in fp.instances}
    assert "a.py" in files
    assert "b.py" in files


def test_dataclass_field_order_normalized(detector_ingestion: Path) -> None:
    """Same fields in different order produce same shape (sorting)."""
    base = detector_ingestion / "ast_structure" / "dataclass_fields" / "order"
    result = analyze_ast_structure(base)
    fp = next(
        (p for p in result.field_patterns if p.shape == ("a", "b", "c")), None
    )
    assert fp is not None
    assert len(fp.instances) == 2


def test_dataclass_with_methods_excluded(detector_ingestion: Path) -> None:
    """Dataclass with methods is excluded from field-shape detection."""
    base = detector_ingestion / "ast_structure" / "dataclass_fields" / "with_methods"
    result = analyze_ast_structure(base)
    assert len(result.field_patterns) == 0


def test_dataclass_singleton_not_reported(detector_ingestion: Path) -> None:
    """Single dataclass with unique field shape is not reported."""
    base = detector_ingestion / "ast_structure" / "dataclass_fields" / "single"
    result = analyze_ast_structure(base)
    assert len(result.field_patterns) == 0
