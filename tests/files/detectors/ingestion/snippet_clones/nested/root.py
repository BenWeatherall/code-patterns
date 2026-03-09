"""Root file with shared idiom."""

from pathlib import Path


def at_root(p: Path, d: Path) -> str:
    rel_path = p.relative_to(d)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
