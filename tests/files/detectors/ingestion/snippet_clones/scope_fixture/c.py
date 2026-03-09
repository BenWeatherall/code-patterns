"""Fixture for scope resolution integration test."""


class C:
    def m(self, path, root):
        rel_path = path.relative_to(root)
        file_name = str(rel_path).replace("\\", "/")
        return file_name
