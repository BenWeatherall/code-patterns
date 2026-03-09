"""File with path normalization idiom."""

from pathlib import Path


def get_name(path: Path, directory: Path) -> str:
    rel_path = path.relative_to(directory)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
