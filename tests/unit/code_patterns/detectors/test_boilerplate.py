"""Tests for boilerplate (Jaccard) detector."""

from pathlib import Path

from code_patterns.detectors.boilerplate import analyze_boilerplate


def test_similar_files_above_threshold(detector_ingestion: Path) -> None:
    """Nearly identical files have similarity >= 0.7."""
    base = detector_ingestion / "boilerplate" / "similar"
    result = analyze_boilerplate(base, threshold=0.7)
    assert len(result.pairs) >= 1
    pair = result.pairs[0]
    assert pair.similarity >= 0.7


def test_different_files_below_threshold(detector_ingestion: Path) -> None:
    """Completely different files are excluded."""
    base = detector_ingestion / "boilerplate" / "different"
    result = analyze_boilerplate(base, threshold=0.7)
    assert len(result.pairs) == 0


def test_threshold_parameter(detector_ingestion: Path) -> None:
    """Lower threshold includes more pairs."""
    base = detector_ingestion / "boilerplate" / "threshold"
    low = analyze_boilerplate(base, threshold=0.3)
    high = analyze_boilerplate(base, threshold=0.9)
    assert len(low.pairs) >= len(high.pairs)


def test_nested_directory_included(detector_ingestion: Path) -> None:
    """Files in subdirectories are included (recursive traversal)."""
    base = detector_ingestion / "boilerplate" / "nested"
    result = analyze_boilerplate(base, threshold=0.7)
    assert len(result.pairs) >= 1
    paths = {result.pairs[0].file_a, result.pairs[0].file_b}
    assert "a.py" in paths
    assert "subdir/nested/copy.py" in paths
