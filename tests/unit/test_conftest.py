"""Tests for conftest helpers."""


def test_load_expected_returns_file_content(load_expected) -> None:
    """load_expected loads UTF-8 file content from tests/files/."""
    content = load_expected("report_full_mock.txt")
    assert content.startswith("# Code Archeology Report")
    assert "test_target" in content
    assert "→" in content
    assert "↔" in content
