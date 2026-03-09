"""Tests for dataclass models."""

from code_patterns.models import (
    BehaviouralGroup,
    SnippetClone,
    SnippetCloneOccurrence,
    SnippetCloneResult,
)


def test_snippet_clone_occurrence_roundtrip() -> None:
    """SnippetCloneOccurrence create instance, assert fields; frozen/hashable."""
    occ = SnippetCloneOccurrence(
        file="a.py",
        start_line=1,
        end_line=5,
        class_name="C",
        function_name="m",
    )
    assert occ.file == "a.py"
    assert occ.start_line == 1
    assert occ.end_line == 5
    assert occ.class_name == "C"
    assert occ.function_name == "m"
    assert hash(occ) is not None


def test_snippet_clone_occurrence_module_level() -> None:
    """SnippetCloneOccurrence with None scope."""
    occ = SnippetCloneOccurrence(
        file="b.py",
        start_line=10,
        end_line=12,
        class_name=None,
        function_name=None,
    )
    assert occ.class_name is None
    assert occ.function_name is None


def test_behavioural_group_roundtrip() -> None:
    """BehaviouralGroup create instance, assert fields."""
    group = BehaviouralGroup(
        scopes=(("a.py", "C", "m"), ("b.py", None, "foo")),
        fingerprints=(123, 456),
        preview="x = 1",
        category="BEHAVIORAL",
    )
    assert group.scopes == (("a.py", "C", "m"), ("b.py", None, "foo"))
    assert group.fingerprints == (123, 456)
    assert group.preview == "x = 1"
    assert group.category == "BEHAVIORAL"


def test_snippet_clone_with_occurrences_files_derivable() -> None:
    """SnippetClone with occurrences; files derivable from occurrences."""
    occ1 = SnippetCloneOccurrence("a.py", 1, 5, None, "foo")
    occ2 = SnippetCloneOccurrence("b.py", 10, 15, "C", "m")
    occurrences = (occ1, occ2)
    files = tuple((occ.file, occ.start_line, occ.end_line) for occ in occurrences)
    clone = SnippetClone(
        fingerprint_hash=42,
        files=files,
        occurrences=occurrences,
        snippet_preview="x = 1",
        category="BEHAVIORAL",
    )
    assert clone.files == (("a.py", 1, 5), ("b.py", 10, 15))
    assert clone.occurrences == occurrences
    assert tuple((o.file, o.start_line, o.end_line) for o in clone.occurrences) == clone.files


def test_snippet_clone_result_with_behavioural_groups() -> None:
    """SnippetCloneResult with behavioural_groups."""
    group = BehaviouralGroup(
        scopes=(("a.py", None, "foo"),),
        fingerprints=(1,),
        preview="x",
        category="BEHAVIORAL",
    )
    result = SnippetCloneResult(clones=(), behavioural_groups=(group,))
    assert len(result.behavioural_groups) == 1
    assert result.behavioural_groups[0].preview == "x"


def test_snippet_clone_result_empty_behavioural_groups_default() -> None:
    """SnippetCloneResult defaults to empty behavioural_groups."""
    result = SnippetCloneResult(clones=())
    assert result.behavioural_groups == ()
