"""Jinja2 templates for report generation.

Templates are loaded at import and exposed as constants. Use template.render()
with the appropriate context (e.g. result=result for section templates).
"""

from pathlib import Path

from jinja2 import Environment, FileSystemLoader

_templates_dir = Path(__file__).parent
_env = Environment(
    loader=FileSystemLoader(_templates_dir),
    trim_blocks=True,
    lstrip_blocks=True,
)

REPORT_MAIN = _env.get_template("report_main.jinja2")
REPORT_AST = _env.get_template("report_ast.jinja2")
REPORT_SIGNATURES = _env.get_template("report_signatures.jinja2")
REPORT_INHERITANCE = _env.get_template("report_inheritance.jinja2")
REPORT_BOILERPLATE = _env.get_template("report_boilerplate.jinja2")
REPORT_SNIPPET_CLONES = _env.get_template("report_snippet_clones.jinja2")
