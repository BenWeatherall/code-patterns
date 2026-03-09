"""Tests for the code-patterns CLI."""

import subprocess
import sys
from pathlib import Path

import pytest


def test_cli_help_shows_flags() -> None:
    """--help mentions --exclude-imports and --exclude-strings."""
    result = subprocess.run(
        [sys.executable, "-m", "code_patterns.cli", "report", "--help"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent.parent.parent,
    )
    assert result.returncode == 0
    assert "--exclude-imports" in result.stdout
    assert "--exclude-strings" in result.stdout


def test_cli_exclude_imports(detector_ingestion: Path) -> None:
    """report --exclude-imports exits 0 and output has no [IMPORT]."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "code_patterns.cli",
            "report",
            str(detector_ingestion / "snippet_clones" / "identical_snippet"),
            "--exclude-imports",
        ],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent.parent.parent,
    )
    assert result.returncode == 0
    assert "[IMPORT]" not in result.stdout


def test_cli_exclude_strings(detector_ingestion: Path) -> None:
    """report --exclude-strings exits 0 and output has no [STRING_LITERAL]."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "code_patterns.cli",
            "report",
            str(detector_ingestion / "snippet_clones" / "identical_snippet"),
            "--exclude-strings",
        ],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent.parent.parent,
    )
    assert result.returncode == 0
    assert "[STRING_LITERAL]" not in result.stdout
