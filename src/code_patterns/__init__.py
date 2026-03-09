"""Code patterns package."""

from code_patterns.detectors import (
    analyze_ast_structure,
    analyze_boilerplate,
    analyze_inheritance,
    analyze_signatures,
)
from code_patterns.reporter import generate_report

__all__ = [
    "analyze_ast_structure",
    "analyze_boilerplate",
    "analyze_inheritance",
    "analyze_signatures",
    "generate_report",
]
