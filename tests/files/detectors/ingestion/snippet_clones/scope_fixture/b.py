"""Fixture for scope resolution integration test."""


def analyze_y(base, directory):
    rel_path = base.relative_to(directory)
    file_name = str(rel_path).replace("\\", "/")
    return file_name
