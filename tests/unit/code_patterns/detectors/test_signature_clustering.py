"""Tests for signature clustering detector."""

from pathlib import Path

from code_patterns.detectors.signature_clustering import analyze_signatures


def test_two_files_same_signature_grouped(detector_ingestion: Path) -> None:
    """Functions with identical (name, args) across files are grouped."""
    base = detector_ingestion / "signature_clustering" / "two_files_same"
    result = analyze_signatures(base)
    cluster = next(
        (
            c
            for c in result.clusters
            if c.name == "handle" and c.args == ("request", "response")
        ),
        None,
    )
    assert cluster is not None
    assert len(cluster.files) == 2
    assert "handlers_a.py" in cluster.files
    assert "handlers_b.py" in cluster.files


def test_single_file_signature_excluded(detector_ingestion: Path) -> None:
    """Signatures appearing in only one file are excluded."""
    base = detector_ingestion / "signature_clustering" / "single_file"
    result = analyze_signatures(base)
    assert len(result.clusters) == 0


def test_different_signatures_not_grouped(detector_ingestion: Path) -> None:
    """Different arg lists create different signature keys."""
    base = detector_ingestion / "signature_clustering" / "different_signatures"
    result = analyze_signatures(base)
    assert len(result.clusters) == 0


def test_nested_directory_included(detector_ingestion: Path) -> None:
    """Files in subdirectories are included (recursive traversal)."""
    base = detector_ingestion / "signature_clustering" / "nested"
    result = analyze_signatures(base)
    cluster = next(
        (
            c
            for c in result.clusters
            if c.name == "handle" and c.args == ("request", "response")
        ),
        None,
    )
    assert cluster is not None
    assert len(cluster.files) == 2
    assert "handlers_a.py" in cluster.files
    assert "subdir/handler.py" in cluster.files
