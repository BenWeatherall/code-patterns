"""Code archeology detectors for pattern discovery."""

from code_patterns.detectors.ast_structure import analyze_ast_structure
from code_patterns.detectors.boilerplate import analyze_boilerplate
from code_patterns.detectors.inheritance_graph import analyze_inheritance
from code_patterns.detectors.signature_clustering import analyze_signatures
from code_patterns.detectors.snippet_clones import analyze_snippet_clones

__all__ = [
    "analyze_ast_structure",
    "analyze_boilerplate",
    "analyze_inheritance",
    "analyze_signatures",
    "analyze_snippet_clones",
]
