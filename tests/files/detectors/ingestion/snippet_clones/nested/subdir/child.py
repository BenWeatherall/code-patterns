"""Subdir file with same idiom as root."""

from pathlib import Path


def in_subdir(path: Path, directory: Path) -> str:
    rel_path = path.relative_to(directory)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
