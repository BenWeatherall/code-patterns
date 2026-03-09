# Task List: Create Python Project Structure

## Dependencies

1. pyproject.toml → 2, 3, 4, 5, 6
2. .gitignore → (standalone)
3. src/__init__.py → (standalone)
4. tests/test_smoke.py → (standalone)
5. install.sh → (standalone)
6. install.bat → (standalone)

## Tasks

| # | Task | Depends |
|---|------|---------|
| 01 | Create pyproject.toml with metadata, ruff, pytest | - |
| 02 | Create .gitignore for venv and caches | - |
| 03 | Create src/__init__.py | - |
| 04 | Create tests/test_smoke.py with test_passes | - |
| 05 | Create install.sh | 01 |
| 06 | Create install.bat | 01 |

## Execution Order

01 → 02, 03, 04, 05, 06 (05 and 06 can run after 01)
