"""Pytest configuration and shared fixtures."""

from pathlib import Path

import pytest

# Fixed base: project root (parent of tests/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Fixed base for test data files (ingestion inputs, comparison outputs)
TESTS_FILES = PROJECT_ROOT / "tests" / "files"

# Base for detector ingestion inputs: tests/files/detectors/ingestion/
DETECTOR_INGESTION = TESTS_FILES / "detectors" / "ingestion"


@pytest.fixture
def project_root() -> Path:
    """Project root directory for path joins (e.g. project_root / 'src')."""
    return PROJECT_ROOT


@pytest.fixture
def tests_files() -> Path:
    """Base path for tests/files (ingestion inputs, comparison outputs)."""
    return TESTS_FILES


@pytest.fixture
def detector_ingestion() -> Path:
    """Base path for detector ingestion files: tests/files/detectors/ingestion/."""
    return DETECTOR_INGESTION


@pytest.fixture
def load_expected():
    """Load expected string from tests/files/{name} for one-to-one test comparisons."""

    def _load(name: str) -> str:
        path = TESTS_FILES / name
        return path.read_text(encoding="utf-8")

    return _load
