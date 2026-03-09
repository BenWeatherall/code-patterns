# Jinja2 Templating for Reports

## Background

The reporter uses inline f-strings and `str.join()` for all report and string generation. This makes output format changes require code edits and complicates testing. Jinja2 templating separates presentation from logic, allows templates to be versioned and tested independently, and aligns with common Python reporting patterns.

## This Task

1. **Add Jinja2** – Add `jinja2` as a project dependency
2. **Template folder** – Create `src/code_patterns/templates/` with `.jinja2` templates for each report section
3. **Template init** – `templates/__init__.py` establishes the Jinja2 environment, loads templates, and exposes them as constants
4. **Refactor reporter** – Replace inline string formatting with template rendering
5. **Test comparisons** – Template output tests use one-to-one string comparison (no partial matches)
6. **Expected output files** – Multiline expected strings live in `tests/files/`; add a loader in `conftest.py` for easy comparison

## Testing Needed

- One-to-one string comparisons for template output (no `in` or partial checks)
- Multiline expected outputs stored in `tests/files/` with loader in conftest
- Black-box tests: validate rendered output against expected files
- Existing reporter tests updated to use new comparison approach
