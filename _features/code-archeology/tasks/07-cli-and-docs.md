# Task 07: CLI, Package API, and Documentation

## Background

Expose the reporter via CLI and package API. Update user-facing docs. Depends on task 06.

## This Task

1. Add `[project.scripts]` to `pyproject.toml`:
   - `code-patterns = "code_patterns.cli:main"` (create `cli.py` with `main()`)
   - Or use `[project.entry-points.console_scripts]` if preferred

2. Create `src/code_patterns/cli.py`:
   - `main()`: parse `report <path>` (and optional `--output FILE`); call `generate_report(path)`; print or write to file

3. Update `src/code_patterns/__init__.py`:
   - Export `analyze_ast_structure`, `analyze_signatures`, `analyze_inheritance`, `analyze_boilerplate`, `generate_report`

4. Update `README.md`:
   - Usage: `uv run code-patterns report <path>`

5. Update `CHANGELOG.md`:
   - Add entry for code archeology feature

## Testing Needed

- `uv run code-patterns report src/` produces valid markdown
- `uv run code-patterns report . --output report.md` writes to file
- `install.bat` / `install.sh` still pass
