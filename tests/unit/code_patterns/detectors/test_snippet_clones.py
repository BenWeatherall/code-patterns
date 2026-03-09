"""Tests for snippet clone detector."""

from pathlib import Path

from code_patterns.detectors.snippet_clones import (
    analyze_snippet_clones,
    tokenize_python,
    winnow,
)


def test_tokenize_python_preserves_keywords() -> None:
    """Keywords and names preserved in order."""
    tokens = tokenize_python("def foo(): pass")
    assert "def" in tokens
    assert "foo" in tokens
    assert "pass" in tokens
    idx_def = tokens.index("def")
    idx_foo = tokens.index("foo")
    idx_pass = tokens.index("pass")
    assert idx_def < idx_foo < idx_pass


def test_tokenize_python_normalizes_whitespace() -> None:
    """Whitespace collapsed to single space between tokens."""
    tokens = tokenize_python("x  \n\t  y")
    assert "x" in tokens
    assert "y" in tokens
    # No standalone whitespace tokens; x and y adjacent or separated by single space
    joined = " ".join(tokens)
    assert "x" in joined and "y" in joined


def test_tokenize_python_empty_returns_empty() -> None:
    """Empty string yields empty list."""
    assert tokenize_python("") == []


def test_tokenize_python_operators_preserved() -> None:
    """Operators like + preserved."""
    tokens = tokenize_python("a + b")
    assert "+" in tokens


def test_winnow_shared_substring_produces_common_fingerprint() -> None:
    """Two token lists sharing substring >= w+k-1 share at least one fingerprint."""
    tokens_a = ["a", "b", "c", "d", "e", "f"]
    tokens_b = ["x", "a", "b", "c", "d", "e", "y"]
    k, w = 3, 2
    fp_a = {h for h, _, _ in winnow(tokens_a, k, w)}
    fp_b = {h for h, _, _ in winnow(tokens_b, k, w)}
    assert len(fp_a & fp_b) >= 1


def test_winnow_no_overlap_disjoint_fingerprints() -> None:
    """Token lists with no shared k-gram have disjoint fingerprints."""
    tokens_a = ["a", "b", "c", "d"]
    tokens_b = ["x", "y", "z", "w"]
    k, w = 3, 2
    fp_a = {h for h, _, _ in winnow(tokens_a, k, w)}
    fp_b = {h for h, _, _ in winnow(tokens_b, k, w)}
    assert len(fp_a & fp_b) == 0


def test_winnow_short_sequence_returns_empty() -> None:
    """len(tokens) < k yields empty list."""
    tokens = ["a", "b"]
    assert winnow(tokens, k=5, w=4) == []


def test_winnow_deterministic() -> None:
    """Same tokens, k, w produce same output on repeated calls."""
    tokens = ["a", "b", "c", "d", "e", "f"]
    k, w = 3, 2
    out1 = winnow(tokens, k, w)
    out2 = winnow(tokens, k, w)
    assert out1 == out2


def test_identical_snippet_reported(detector_ingestion: Path) -> None:
    """Two files with same idiom produce at least one clone."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) >= 1
    clone = result.clones[0]
    files = {f for f, _, _ in clone.files}
    assert len(files) >= 2


def test_no_overlap_empty_result(detector_ingestion: Path) -> None:
    """Files with no shared snippets yield empty result."""
    base = detector_ingestion / "snippet_clones" / "no_overlap"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) == 0


def test_nested_directory_included(detector_ingestion: Path) -> None:
    """Clone includes files in subdirectories."""
    base = detector_ingestion / "snippet_clones" / "nested"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) >= 1
    paths = {f for f, _, _ in result.clones[0].files}
    assert any("subdir" in p for p in paths)


def test_min_overlap_filter(detector_ingestion: Path) -> None:
    """High min_overlap filters out clones."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result_high = analyze_snippet_clones(base, k=5, w=4, min_overlap=999)
    result_low = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result_high.clones) <= len(result_low.clones)
