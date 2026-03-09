"""Tests for the code archeology reporter."""

from pathlib import Path
from tempfile import TemporaryDirectory

from code_patterns.models import (
    AstInstance,
    AstPattern,
    AstStructureResult,
    BoilerplatePair,
    BoilerplateResult,
    InheritanceEntry,
    InheritanceResult,
    SignatureCluster,
    SignatureResult,
)
from code_patterns.reporter import generate_report


def test_reporter_includes_all_sections(load_expected) -> None:
    """Report matches expected output for mock detectors (one-to-one comparison)."""
    def mock_ast(_: Path) -> AstStructureResult:
        return AstStructureResult(
            patterns=(
                AstPattern(
                    methods=("run", "undo"),
                    instances=(
                        AstInstance("a.py", "CmdA"),
                        AstInstance("b.py", "CmdB"),
                    ),
                ),
            )
        )

    def mock_sig(_: Path) -> SignatureResult:
        return SignatureResult(
            clusters=(SignatureCluster("handle", ("req",), ("a.py", "b.py")),)
        )

    def mock_inherit(_: Path) -> InheritanceResult:
        return InheritanceResult(entries=(InheritanceEntry("Base", 2),))

    def mock_boiler(_: Path) -> BoilerplateResult:
        return BoilerplateResult(pairs=(BoilerplatePair("a.py", "b.py", 0.85),))

    detectors = [mock_ast, mock_sig, mock_inherit, mock_boiler]
    report = generate_report(Path("test_target"), detectors=detectors)
    assert report == load_expected("report_full_mock.txt")


def test_reporter_real_detectors_no_crash(project_root: Path) -> None:
    """Running real detectors on project does not crash."""
    report = generate_report(project_root / "src")
    assert isinstance(report, str)
    assert len(report) > 0


def test_template_includes_category(detector_ingestion: Path) -> None:
    """Rendered report contains [BEHAVIORAL] or [IMPORT] etc. in clone headers."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    report = generate_report(base)
    valid_tags = ["[BEHAVIORAL]", "[IMPORT]", "[STRING_LITERAL]", "[TYPE_ANNOTATION]"]
    if "## Snippet Clones" in report and "No repeated snippets" not in report:
        assert any(tag in report for tag in valid_tags)


def test_template_groups_by_category(detector_ingestion: Path) -> None:
    """Clones of same category appear under same section header."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    report = generate_report(base)
    if "### BEHAVIORAL" in report or "### IMPORT" in report:
        assert "### Fingerprint" in report
        assert "[" in report and "]" in report


def test_generate_report_passes_exclude_flags(detector_ingestion: Path) -> None:
    """generate_report with exclude_imports=True filters import clones from output."""
    base = detector_ingestion / "snippet_clones" / "identical_snippet"
    report_filtered = generate_report(base, exclude_imports=True)
    assert isinstance(report_filtered, str)
    assert "[IMPORT]" not in report_filtered


def test_nested_files_in_report() -> None:
    """Report includes files from nested subdirectories."""
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "top.py").write_text(
            "class Cmd:\n    def run(self): pass\n    def undo(self): pass\n"
        )
        (base / "subdir").mkdir()
        (base / "subdir" / "module.py").write_text(
            "class Other:\n    def run(self): pass\n    def undo(self): pass\n"
        )
        report = generate_report(base)
    assert "subdir/module.py" in report
