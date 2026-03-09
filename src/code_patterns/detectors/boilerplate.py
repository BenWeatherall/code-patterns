"""Boilerplate detector: find template-like files via Jaccard similarity."""

from pathlib import Path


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
) -> list[tuple[str, str, float]]:
    """
    Find .py file pairs with Jaccard similarity >= threshold.

    Returns [(file_a, file_b, similarity), ...].
    """
    paths = list(directory.rglob("*.py"))
    results: list[tuple[str, str, float]] = []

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
                results.append((rel_a, rel_b, sim))

    return results
