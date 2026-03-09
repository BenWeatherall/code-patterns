"""Code archeology reporter: combine detector results into markdown."""

from collections.abc import Callable, Sequence
from pathlib import Path

from code_patterns.detectors import (
    analyze_ast_structure,
    analyze_boilerplate,
    analyze_inheritance,
    analyze_signatures,
    analyze_snippet_clones,
)
from code_patterns.models import (
    AstStructureResult,
    BoilerplateResult,
    InheritanceResult,
    SignatureResult,
    SnippetCloneResult,
)
from code_patterns.templates import (
    REPORT_AST,
    REPORT_BOILERPLATE,
    REPORT_INHERITANCE,
    REPORT_MAIN,
    REPORT_SIGNATURES,
    REPORT_SNIPPET_CLONES,
)


def _default_detectors(
    exclude_imports: bool = False,
    exclude_strings: bool = False,
    exclude_module_level: bool = True,
) -> list[Callable[[Path], object]]:
    """Build default detector list with optional exclude flags for snippet clones."""
    return [
        analyze_ast_structure,
        analyze_signatures,
        analyze_inheritance,
        lambda d: analyze_boilerplate(d, threshold=0.7),
        lambda d: analyze_snippet_clones(
            d,
            k=5,
            w=4,
            min_overlap=1,
            exclude_imports=exclude_imports,
            exclude_strings=exclude_strings,
            exclude_module_level=exclude_module_level,
        ),
    ]


def _format_ast(result: AstStructureResult) -> str:
    return REPORT_AST.render(result=result)


def _format_signatures(result: SignatureResult) -> str:
    return REPORT_SIGNATURES.render(result=result)


def _format_inheritance(result: InheritanceResult) -> str:
    return REPORT_INHERITANCE.render(result=result)


def _format_boilerplate(result: BoilerplateResult) -> str:
    return REPORT_BOILERPLATE.render(result=result)


def _format_snippet_clones(result: SnippetCloneResult) -> str:
    return REPORT_SNIPPET_CLONES.render(result=result)


FORMATTERS: list[tuple[str, Callable[[object], str]]] = [
    ("ast", _format_ast),
    ("signatures", _format_signatures),
    ("inheritance", _format_inheritance),
    ("boilerplate", _format_boilerplate),
    ("snippet_clones", _format_snippet_clones),
]


def generate_report(
    target: Path,
    detectors: Sequence[Callable[[Path], object]] | None = None,
    exclude_imports: bool = False,
    exclude_strings: bool = False,
    exclude_module_level: bool = True,
) -> str:
    """
    Run detectors on target directory and return markdown report.

    Target directory is traversed recursively.

    If detectors is None, use default set: AST, signatures, inheritance, boilerplate.
    exclude_imports and exclude_strings filter snippet clone categories
    when using defaults. exclude_module_level filters clones at module level only.
    """
    dets = (
        list(detectors)
        if detectors is not None
        else _default_detectors(
            exclude_imports, exclude_strings, exclude_module_level
        )
    )
    results = [det(target) for det in dets]
    formatter_list = [f for _, f in FORMATTERS]
    sections = [
        formatter(result)
        for formatter, result in zip(formatter_list[: len(dets)], results, strict=False)
    ]
    return REPORT_MAIN.render(target=str(target), sections=sections)
