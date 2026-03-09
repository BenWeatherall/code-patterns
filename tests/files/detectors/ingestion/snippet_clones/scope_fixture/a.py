"""Fixture for scope resolution integration test."""


def analyze_x(path, root):
    rel_path = path.relative_to(root)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
