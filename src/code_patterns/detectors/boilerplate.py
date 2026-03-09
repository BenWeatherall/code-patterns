"""Boilerplate detector: find template-like files via Jaccard similarity."""

from pathlib import Path

from code_patterns.models import BoilerplatePair, BoilerplateResult


def _jaccard(lines_a: set[str], lines_b: set[str]) -> float:
    """Jaccard similarity: |A∩B| / |A∪B|."""
    intersection = len(lines_a & lines_b)
    union = len(lines_a | lines_b)
    return intersection / union if union else 0.0


def _file_lines(path: Path) -> set[str]:
    """Non-empty stripped lines as set."""
    return {
        line.strip()
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
        if line.strip()
    }


def analyze_boilerplate(
    directory: Path,
    threshold: float = 0.7,
) -> BoilerplateResult:
    """
    Find .py file pairs with Jaccard similarity >= threshold.

    Walks target directory recursively (all subdirectories).

    Returns BoilerplateResult.
    """
    paths = list(directory.rglob("*.py"))
    pairs: list[BoilerplatePair] = []

    for i, pa in enumerate(paths):
        try:
            lines_a = _file_lines(pa)
        except (OSError, UnicodeDecodeError):
            continue
        rel_a = str(pa.relative_to(directory)).replace("\\", "/")

        for pb in paths[i + 1 :]:
            try:
                lines_b = _file_lines(pb)
            except (OSError, UnicodeDecodeError):
                continue
            rel_b = str(pb.relative_to(directory)).replace("\\", "/")

            sim = _jaccard(lines_a, lines_b)
            if sim >= threshold:
                pairs.append(
                    BoilerplatePair(file_a=rel_a, file_b=rel_b, similarity=sim)
                )

    return BoilerplateResult(pairs=tuple(pairs))
