"""Tests for the code archeology reporter."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.reporter import generate_report


def test_reporter_includes_all_sections() -> None:
    """Report contains sections for each detector."""
    def mock_ast(_: Path):
        return {("run", "undo"): [("a.py", "CmdA"), ("b.py", "CmdB")]}

    def mock_sig(_: Path):
        return {("handle", ("req",)): ["a.py", "b.py"]}

    def mock_inherit(_: Path):
        return [("Base", 2)]

    def mock_boiler(_: Path):
        return [("a.py", "b.py", 0.85)]

    detectors = [mock_ast, mock_sig, mock_inherit, mock_boiler]
    with TemporaryDirectory() as tmp:
        report = generate_report(Path(tmp), detectors=detectors)

    assert "AST" in report or "Structure" in report or "Structural" in report
    assert "Signature" in report or "Duck" in report
    assert "Inheritance" in report or "Hub" in report
    assert "Boilerplate" in report or "Jaccard" in report
    assert "run" in report or "undo" in report
    assert "Base" in report
    assert "0.85" in report


def test_reporter_real_detectors_no_crash() -> None:
    """Running real detectors on project does not crash."""
    project_root = Path(__file__).resolve().parent.parent
    report = generate_report(project_root / "src")
    assert isinstance(report, str)
    assert len(report) > 0
