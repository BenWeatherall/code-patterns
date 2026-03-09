# Structural Clone / Same-Body Function Detection (Gap 3)

## Background

Signature clustering requires identical `(name, args)`. Functions like `_format_ast`, `_format_signatures`, etc. differ by name but share the same body shape (single typed arg, single `render` call). Gap 3: "Functions with different names but identical body structure."

## This Task

Detect functions with identical or near-identical body structure across modules. Likely requires AST canonicalization (replace names with placeholders, hash structure) and possibly LibCST for manipulation. Research scope: stdlib-only vs. LibCST, canonicalization strategy, integration with existing detectors.

## Testing Needed

- TBD during research.
