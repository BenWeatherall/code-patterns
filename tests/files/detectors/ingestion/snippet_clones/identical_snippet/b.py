"""Another file with same path normalization idiom."""

from pathlib import Path


def other_func(base: Path, root: Path) -> str:
    rel_path = base.relative_to(root)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
