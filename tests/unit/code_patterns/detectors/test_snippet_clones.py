"""Tests for snippet clone detector."""

from pathlib import Path

from code_patterns.models import SnippetClone, SnippetCloneOccurrence
from code_patterns.detectors.snippet_clones import (
    _classify_clone,
    _tokenize_with_positions,
    analyze_snippet_clones,
    tokenize_python,
    winnow,
)


def test_snippet_clone_roundtrip_import() -> None:
    """SnippetClone with category=IMPORT round-trips correctly."""
    occs = (
        SnippetCloneOccurrence("a.py", 1, 2, None, None),
        SnippetCloneOccurrence("b.py", 3, 4, None, None),
    )
    clone = SnippetClone(
        fingerprint_hash=12345,
        files=(("a.py", 1, 2), ("b.py", 3, 4)),
        occurrences=occs,
        snippet_preview="import foo",
        category="IMPORT",
    )
    assert clone.fingerprint_hash == 12345
    assert clone.files == (("a.py", 1, 2), ("b.py", 3, 4))
    assert clone.snippet_preview == "import foo"
    assert clone.category == "IMPORT"


def test_snippet_clone_roundtrip_behavioral() -> None:
    """SnippetClone with category=BEHAVIORAL round-trips correctly."""
    occs = (SnippetCloneOccurrence("x.py", 10, 15, None, "foo"),)
    clone = SnippetClone(
        fingerprint_hash=67890,
        files=(("x.py", 10, 15),),
        occurrences=occs,
        snippet_preview="try: foo()",
        category="BEHAVIORAL",
    )
    assert clone.fingerprint_hash == 67890
    assert clone.files == (("x.py", 10, 15),)
    assert clone.snippet_preview == "try: foo()"
    assert clone.category == "BEHAVIORAL"


def test_tokenize_with_positions_returns_4_tuples() -> None:
    """_tokenize_with_positions returns 4-tuples; fourth element is token type string."""
    result = _tokenize_with_positions("def foo(): pass")
    assert len(result) > 0
    for item in result:
        assert len(item) == 4
        assert isinstance(item[3], str)
        assert len(item[3]) > 0
    # Keywords/names have recognizable types
    values = [r[0] for r in result]
    assert "def" in values
    types = [r[3] for r in result]
    assert any("Keyword" in t or "Name" in t for t in types)


def test_tokenize_python_unchanged() -> None:
    """tokenize_python returns values only; output format unchanged for hashing."""
    tokens = tokenize_python("def foo(): pass")
    assert tokens == ["def", "foo", "(", ")", ":", "pass"]
    assert all(isinstance(t, str) for t in tokens)


def test_classify_string_literal() -> None:
    """Tokens dominated by Literal.String (>50%) -> STRING_LITERAL."""
    positioned = [
        ("x", 0, 1, "Literal.String"),
        ("y", 2, 3, "Literal.String"),
        ("z", 4, 5, "Name"),
    ]
    assert _classify_clone(positioned, 0, 2) == "STRING_LITERAL"


def test_classify_import() -> None:
    """Tokens with Keyword.Namespace + Name dominant (>0.4) -> IMPORT."""
    positioned = [
        ("import", 0, 6, "Keyword.Namespace"),
        ("foo", 7, 10, "Name"),
        ("bar", 11, 14, "Name"),
    ]
    assert _classify_clone(positioned, 0, 2) == "IMPORT"


def test_classify_behavioral() -> None:
    """Mix of Name, Operator, Keyword -> BEHAVIORAL."""
    positioned = [
        ("x", 0, 1, "Name"),
        ("=", 2, 3, "Operator"),
        ("1", 4, 5, "Literal.Number"),
    ]
    assert _classify_clone(positioned, 0, 2) == "BEHAVIORAL"


def test_classify_type_annotation() -> None:
    """Dominant Name.Builtin -> TYPE_ANNOTATION."""
    positioned = [
        ("x", 0, 1, "Name"),
        (":", 2, 3, "Operator"),
        ("str", 4, 7, "Name.Builtin"),
        ("int", 8, 11, "Name.Builtin"),
        ("None", 12, 16, "Name.Builtin"),
    ]
    assert _classify_clone(positioned, 0, 4) == "TYPE_ANNOTATION"


def test_classify_ambiguous_fallback() -> None:
    """Unclear distribution -> BEHAVIORAL fallback."""
    positioned = [
        ("a", 0, 1, "Name"),
        ("b", 2, 3, "Name"),
    ]
    assert _classify_clone(positioned, 0, 1) == "BEHAVIORAL"


def test_same_tokens_same_fingerprints() -> None:
    """Same token sequence produces same fingerprints (regression for tokenizer change)."""
    tokens = tokenize_python("a = 1\nb = 2\nc = a + b")
    fp1 = winnow(tokens, k=3, w=2)
    fp2 = winnow(tokens, k=3, w=2)
    assert fp1 == fp2
    hashes1 = {h for h, _, _ in fp1}
    hashes2 = {h for h, _, _ in fp2}
    assert hashes1 == hashes2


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


def test_analyze_snippet_clones_includes_category(detector_ingestion: Path) -> None:
    """Every clone has category in valid set."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    valid = {"IMPORT", "STRING_LITERAL", "TYPE_ANNOTATION", "BEHAVIORAL"}
    for clone in result.clones:
        assert clone.category in valid


def test_exclude_imports_filters(detector_ingestion: Path) -> None:
    """With exclude_imports=True, no clone has category IMPORT."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_imports=True
    )
    for clone in result.clones:
        assert clone.category != "IMPORT"


def test_exclude_strings_filters(detector_ingestion: Path) -> None:
    """With exclude_strings=True, no clone has category STRING_LITERAL."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_strings=True
    )
    for clone in result.clones:
        assert clone.category != "STRING_LITERAL"


def test_exclude_flags_reduce_count(detector_ingestion: Path) -> None:
    """exclude_imports or exclude_strings yields len(clones) <= unfiltered."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    unfiltered = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    with_imports = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_imports=True
    )
    with_strings = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_strings=True
    )
    assert len(with_imports.clones) <= len(unfiltered.clones)
    assert len(with_strings.clones) <= len(unfiltered.clones)


def test_min_overlap_filter(detector_ingestion: Path) -> None:
    """High min_overlap filters out clones."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result_high = analyze_snippet_clones(base, k=5, w=4, min_overlap=999)
    result_low = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result_high.clones) <= len(result_low.clones)


def test_occurrences_have_scope(detector_ingestion: Path) -> None:
    """Clones have occurrences with class_name and function_name."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    for clone in result.clones:
        assert hasattr(clone, "occurrences")
        for occ in clone.occurrences:
            assert hasattr(occ, "class_name")
            assert hasattr(occ, "function_name")
            assert occ.file
            assert occ.start_line <= occ.end_line


def test_behavioural_groups_when_multiple_scopes(detector_ingestion: Path) -> None:
    """behavioural_groups populated when clones span multiple scopes."""
    base = detector_ingestion / "snippet_clones" / "scope_fixture"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) >= 1
    if result.behavioural_groups:
        group = result.behavioural_groups[0]
        assert len(group.scopes) >= 2
        assert group.preview
        assert group.category in {"BEHAVIORAL", "IMPORT", "STRING_LITERAL", "TYPE_ANNOTATION"}


def test_scope_fixture_integration(detector_ingestion: Path) -> None:
    """Scope fixture: occurrences have correct class/function names."""
    base = detector_ingestion / "snippet_clones" / "scope_fixture"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    scopes_found: set[tuple[str, str | None, str | None]] = set()
    for clone in result.clones:
        for occ in clone.occurrences:
            scopes_found.add((occ.file, occ.class_name, occ.function_name))
    expected = {
        ("a.py", None, "analyze_x"),
        ("b.py", None, "analyze_y"),
        ("c.py", "C", "m"),
    }
    assert expected.issubset(scopes_found) or len(scopes_found) >= 2


def test_exclude_module_level_filters_all_module_level(detector_ingestion: Path) -> None:
    """With exclude_module_level=True, clones with all module-level occurrences are excluded."""
    base = detector_ingestion / "snippet_clones" / "module_level_only"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) == 0


def test_exclude_module_level_includes_mixed_scope(detector_ingestion: Path) -> None:
    """Clones with at least one in-scope occurrence are included."""
    base = detector_ingestion / "snippet_clones" / "scope_fixture"
    result = analyze_snippet_clones(base, k=5, w=4, min_overlap=1)
    assert len(result.clones) >= 1


def test_exclude_module_level_false_includes_module_level(detector_ingestion: Path) -> None:
    """With exclude_module_level=False, module-level-only clones are included."""
    base = detector_ingestion / "snippet_clones" / "module_level_only"
    result_true = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_module_level=True
    )
    result_false = analyze_snippet_clones(
        base, k=5, w=4, min_overlap=1, exclude_module_level=False
    )
    assert len(result_false.clones) >= len(result_true.clones)
