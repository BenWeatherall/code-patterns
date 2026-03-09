"""Dataclass models for detector results."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AstInstance:
    """One (file, class_name) occurrence of an AST pattern."""

    file: str
    class_name: str


@dataclass(frozen=True)
class AstPattern:
    """Method shape and its occurrences across files."""

    methods: tuple[str, ...]
    instances: tuple[AstInstance, ...]


@dataclass(frozen=True)
class FieldPattern:
    """Field shape and its occurrences across files."""

    shape: tuple[str, ...]
    instances: tuple[AstInstance, ...]


@dataclass(frozen=True)
class AstStructureResult:
    """Result of AST structure analysis.

    Includes method shapes and dataclass field shapes with >1 occurrence.
    """

    patterns: tuple[AstPattern, ...]
    field_patterns: tuple[FieldPattern, ...] = ()


@dataclass(frozen=True)
class SignatureCluster:
    """One signature (name, args) with files defining it."""

    name: str
    args: tuple[str, ...]
    files: tuple[str, ...]


@dataclass(frozen=True)
class SignatureResult:
    """Result of signature clustering analysis."""

    clusters: tuple[SignatureCluster, ...]


@dataclass(frozen=True)
class InheritanceEntry:
    """One base class with its out-degree (number of subclasses)."""

    base: str
    out_degree: int


@dataclass(frozen=True)
class InheritanceResult:
    """Result of inheritance graph analysis."""

    entries: tuple[InheritanceEntry, ...]


@dataclass(frozen=True)
class BoilerplatePair:
    """One pair of similar files with Jaccard similarity."""

    file_a: str
    file_b: str
    similarity: float


@dataclass(frozen=True)
class BoilerplateResult:
    """Result of boilerplate (Jaccard) analysis."""

    pairs: tuple[BoilerplatePair, ...]


@dataclass(frozen=True)
class SnippetCloneOccurrence:
    """One clone occurrence with scope."""

    file: str
    start_line: int
    end_line: int
    class_name: str | None
    function_name: str | None


@dataclass(frozen=True)
class BehaviouralGroup:
    """Scopes sharing similar patterns; fingerprints as evidence."""

    scopes: tuple[tuple[str, str | None, str | None], ...]  # (file, class_name, function_name)
    fingerprints: tuple[int, ...]
    preview: str
    category: str


@dataclass(frozen=True)
class SnippetClone:
    """One clone set: fingerprint with file locations, preview, and category."""

    fingerprint_hash: int
    files: tuple[tuple[str, int, int], ...]  # (file, start_line, end_line) — kept for backwards compat
    occurrences: tuple[SnippetCloneOccurrence, ...]  # primary
    snippet_preview: str
    category: str  # IMPORT | STRING_LITERAL | TYPE_ANNOTATION | BEHAVIORAL


@dataclass(frozen=True)
class SnippetCloneResult:
    """Result of snippet clone analysis."""

    clones: tuple[SnippetClone, ...]
    behavioural_groups: tuple[BehaviouralGroup, ...] = ()  # scope-first aggregation
