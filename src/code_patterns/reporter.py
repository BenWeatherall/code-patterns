"""Code archeology reporter: combine detector results into markdown."""

from collections.abc import Callable, Sequence
from pathlib import Path

from code_patterns.detectors import (
    analyze_ast_structure,
    analyze_boilerplate,
    analyze_inheritance,
    analyze_signatures,
)

DEFAULT_DETECTORS: list[Callable[[Path], object]] = [
    analyze_ast_structure,
    analyze_signatures,
    analyze_inheritance,
    lambda d: analyze_boilerplate(d, threshold=0.7),
]


def _format_ast(result: dict) -> str:
    lines = ["## AST Structure (Method Shapes)\n"]
    if not result:
        lines.append("No shared structural patterns found.\n")
        return "\n".join(lines)
    for methods, instances in result.items():
        lines.append(f"**Methods {methods}**")
        for file, cls in instances:
            lines.append(f"- `{file}` → `{cls}`")
        lines.append("")
    return "\n".join(lines)


def _format_signatures(result: dict) -> str:
    lines = ["## Signature Clustering (Duck-Typed Plugins)\n"]
    if not result:
        lines.append("No shared signatures across files.\n")
        return "\n".join(lines)
    for (name, args), files in result.items():
        lines.append(f"**{name}({', '.join(args)})**")
        for f in files:
            lines.append(f"- `{f}`")
        lines.append("")
    return "\n".join(lines)


def _format_inheritance(result: list) -> str:
    lines = ["## Inheritance Graph (Hub Base Classes)\n"]
    if not result:
        lines.append("No inheritance relationships found.\n")
        return "\n".join(lines)
    lines.append("| Base Class | Out-Degree |")
    lines.append("|------------|------------|")
    for base, deg in result[:10]:
        lines.append(f"| `{base}` | {deg} |")
    lines.append("")
    return "\n".join(lines)


def _format_boilerplate(result: list) -> str:
    lines = ["## Boilerplate (Jaccard Similarity)\n"]
    if not result:
        lines.append("No high-similarity file pairs found.\n")
        return "\n".join(lines)
    for fa, fb, sim in result:
        lines.append(f"- `{fa}` ↔ `{fb}` (similarity: {sim:.2f})")
    lines.append("")
    return "\n".join(lines)


FORMATTERS: list[tuple[str, Callable[[object], str]]] = [
    ("ast", _format_ast),
    ("signatures", _format_signatures),
    ("inheritance", _format_inheritance),
    ("boilerplate", _format_boilerplate),
]


def generate_report(
    target: Path,
    detectors: Sequence[Callable[[Path], object]] | None = None,
) -> str:
    """
    Run detectors on target directory and return markdown report.

    If detectors is None, use default set: AST, signatures, inheritance, boilerplate.
    """
    dets = list(detectors) if detectors is not None else DEFAULT_DETECTORS
    results = [det(target) for det in dets]
    sections: list[str] = ["# Code Archeology Report\n", f"**Target:** `{target}`\n"]
    formatter_list = [f for _, f in FORMATTERS]
    for formatter, result in zip(formatter_list[: len(dets)], results, strict=False):
        sections.append(formatter(result))
    return "\n".join(sections)
